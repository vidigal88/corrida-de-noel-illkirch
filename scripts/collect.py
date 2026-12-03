"""Collect published 5 km, 10 km and Semi-Marathon rankings for the 2001–2025 Illkirch archive."""

import argparse
import csv
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import parse_qs, urljoin, urlparse

import requests
from build_manifest import write_manifest
from lxml import html
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from workbooks import split_2025

BASE = "https://www.le-sportif.com/ResultsDetail/ResultsHistory.aspx?EventResultsID=5"


def clean(e):
    return " ".join(e.text_content().split())


def doc(raw):
    return html.fromstring(raw.decode("utf-8-sig"))


def archive_session():
    session = requests.Session()
    session.headers["Accept-Language"] = "fr"
    retries = Retry(
        total=3,
        backoff_factor=0.5,
        status_forcelist=(429, 500, 502, 503, 504),
        allowed_methods={"GET", "POST"},
    )
    session.mount("https://", HTTPAdapter(max_retries=retries))
    return session


def fetch(url, session, params=None):
    if params is None:
        response = session.get(url, timeout=60)
    else:
        response = session.post(url, data=params, timeout=60)
    response.raise_for_status()
    return response.content


def discover(raw):
    inventory = []
    index = doc(raw)
    for a in index.xpath('//a[b and contains(@id,"EventResultsActivityName_With_")]'):
        anchor = a.xpath("preceding::a[@name][1]")[0]
        header = clean(anchor.xpath("following-sibling::div[1]/span")[0])
        day, month, year = header.split()[-3:]
        if not 2001 <= int(year) <= 2025:
            continue
        date = (
            f"{year}-" + {"décembre": "12", "février": "02"}[month] + f"-{int(day):02d}"
        )
        label = clean(a)
        key = re.sub(r"\s", "", label.lower())
        if key not in ["5km", "10km", "semi-marathon", "touslesrésultats"]:
            continue
        url = urljoin(BASE, a.get("href"))
        inventory.append(
            dict(
                date=date,
                km={
                    "5km": "5",
                    "10km": "10",
                    "semi-marathon": "21",
                    "touslesrésultats": "combined",
                }[key],
                url=url,
                kind="file" if "With_File_" in a.get("id") else "web",
            )
        )
    return inventory


def collect(event, root):
    date, km, url, kind = (event[key] for key in ("date", "km", "url", "kind"))
    folder = root / date
    folder.mkdir(exist_ok=True)
    name = folder / (km + "km")
    path = name.with_suffix(".csv")
    with archive_session() as session:
        if kind == "file":
            raw = fetch(url, session)
            ext = (
                ".pdf"
                if raw.startswith(b"%PDF")
                else (
                    ".xls"
                    if raw.startswith(b"\xd0\xcf")
                    else ".xlsx" if raw.startswith(b"PK") else ".unknown"
                )
            )
            if ext == ".unknown":
                raise ValueError(f"Unrecognized file at {url}")
            if km == "combined":
                if date != "2025-12-07":
                    raise ValueError(f"Unexpected combined event {date}")
                split_2025(raw, folder, date)
            else:
                name.with_suffix(ext).write_bytes(raw)
            return
        detail = doc(fetch(url, session))
        link = detail.xpath(
            '//a[contains(@href,"ResultsHistoryDetail_List.aspx") and not(contains(@href,"SRCH"))]'
        )[0]
        listurl = urljoin(url, link.get("href"))
        raw = fetch(listurl, session)
        records = []
        ids = set()
        while True:
            page = doc(raw)
            exp = int(
                re.search(r"<b>(\d+)</b>\s*arrivants?", raw.decode("utf-8"), re.I)[1]
            )
            trs = page.xpath('//tr[td/span[contains(@id,"_L_RK_")]]')
            assert trs, (date, km, "no rows")
            for tr in trs:

                def cell(key):
                    v = tr.xpath('.//span[contains(@id,"_L_' + key + '_")]')
                    return clean(v[0]) if v else ""

                part = urljoin(
                    listurl,
                    tr.xpath(
                        './td/a[contains(@href,"ResultsHistoryDetail_Participant.aspx")]'
                    )[0].get("href"),
                )
                uid = parse_qs(urlparse(part).query)["EventResultsActivityDetailID"][0]
                assert uid not in ids, ("duplicate", uid)
                ids.add(uid)
                records.append(
                    [
                        date,
                        km,
                        cell("RK"),
                        clean(tr.xpath("./td")[1]),
                        cell("N"),
                        cell("S"),
                        clean(tr.xpath("./td")[3]),
                        cell("B"),
                        cell("CT"),
                        cell("SX"),
                        part,
                    ]
                )
            nxt = page.xpath(
                '//span[contains(@id,"DataPager_Results_Event_List")]/a[@href and contains(.,"Suivant")]'
            )
            if not nxt:
                break
            params = {
                e.get("name"): e.get("value", "")
                for e in page.xpath('//form//input[@type="hidden" and @name]')
            }
            params.update(
                __EVENTTARGET=re.search(r"__doPostBack\('([^']+)'", nxt[0].get("href"))[
                    1
                ],
                __EVENTARGUMENT="",
            )
            raw = fetch(listurl, session, params)
        assert exp == len(records), (date, km, exp, len(records))
        with path.with_suffix(".part").open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(
                [
                    "race_date",
                    "distance_km",
                    "rank",
                    "time_as_published",
                    "surname",
                    "given_name",
                    "club_as_published",
                    "bib",
                    "category",
                    "sex",
                    "result_url",
                ]
            )
            writer.writerows(records)
        path.with_suffix(".part").replace(path)
        return date, km, len(records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New or empty destination directory")
    root = parser.parse_args().output.resolve()
    root.mkdir(exist_ok=True, parents=True)
    if any(root.iterdir()):
        parser.error("Choose an empty directory for a fresh download.")
    with archive_session() as session:
        inventory = discover(fetch(BASE, session))
    if not inventory:
        raise ValueError("No matching archive entries")

    def download(event):
        collect(event, root)
        print(event["date"], event["km"], flush=True)

    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(download, inventory))
    write_manifest(root, inventory, BASE)


if __name__ == "__main__":
    main()
