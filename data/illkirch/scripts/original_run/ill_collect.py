import re,csv,json,tempfile,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin,urlparse,parse_qs,urlencode
from lxml import html
ROOT=Path.cwd()/'data'/'illkirch'
ROOT.mkdir(parents=True,exist_ok=True)
BASE='https://www.le-sportif.com/ResultsDetail/ResultsHistory.aspx?EventResultsID=5'
def clean(e): return ' '.join(e.text_content().split())
def doc(raw): return html.fromstring(raw.decode('utf-8-sig'))
def fetch(url,jar,params=None):
    cmd=['curl','-fsSL','--retry','3','--max-time','60','-b',str(jar),'-c',str(jar)]
    if params is not None: cmd+=['--data-binary','@-','-H','Content-Type: application/x-www-form-urlencoded']
    return subprocess.run(cmd+[url],input=urlencode(params).encode() if params else None,stdout=subprocess.PIPE,check=True).stdout
inventory=[]
index=doc(Path('/tmp/ill_archive_26.html').read_bytes())
for a in index.xpath('//a[b and contains(@id,"EventResultsActivityName_With_")]'):
    anchor=a.xpath('preceding::a[@name][1]')[0]
    header=clean(anchor.xpath('following-sibling::div[1]/span')[0])
    day,month,year=header.split()[-3:]
    date=f'{year}-'+{'décembre':'12','février':'02'}[month]+f'-{int(day):02d}'
    label=clean(a); key=re.sub(r'\s','',label.lower())
    if key not in ['5km','10km','touslesrésultats']: continue
    url=urljoin(BASE,a.get('href'))
    inventory.append(dict(date=date,km=key.replace('km','') if key!='touslesrésultats' else 'combined',url=url,kind='file' if 'With_File_' in a.get('id') else 'web'))
Path('/tmp/ill_inventory.json').write_text(json.dumps(inventory,indent=2))
def collect(event):
    date,km,url,kind=event.values()
    folder=ROOT/date; folder.mkdir(exist_ok=True)
    name=folder/(km+'km'); path=name.with_suffix('.csv')
    with tempfile.TemporaryDirectory() as tmp:
        jar=Path(tmp)/'cookies'
        if kind=='file':
            raw=fetch(url,jar)
            ext='.pdf' if raw.startswith(b'%PDF') else '.xls' if raw.startswith(b'\xd0\xcf') else '.xlsx' if raw.startswith(b'PK') else '.unknown'
            path=(Path('/tmp/ill_2025_combined') if km=='combined' else name).with_suffix(ext)
            path.write_bytes(raw)
            return (date,km,path.name,len(raw),raw[:50] if ext=='.unknown' else '')
        if path.exists(): return (date,km,'already complete')
        detail=doc(fetch(url,jar))
        link=detail.xpath('//a[contains(@href,"ResultsHistoryDetail_List.aspx") and not(contains(@href,"SRCH"))]')[0]
        listurl=urljoin(url,link.get('href'))
        raw=fetch(listurl,jar)
        records=[]; ids=set()
        while True:
            page=doc(raw)
            exp=int(re.search(r'<b>(\d+)</b>\s*arrivants?',raw.decode('utf-8'),re.I)[1])
            trs=page.xpath('//tr[td/span[contains(@id,"_L_RK_")]]')
            assert trs,(date,km,'no rows')
            for tr in trs:
                def cell(key):
                    v=tr.xpath('.//span[contains(@id,"_L_'+key+'_")]'); return clean(v[0]) if v else ''
                part=urljoin(listurl,tr.xpath('./td/a[contains(@href,"ResultsHistoryDetail_Participant.aspx")]')[0].get('href'))
                uid=parse_qs(urlparse(part).query)['EventResultsActivityDetailID'][0]
                assert uid not in ids,('duplicate',uid)
                ids.add(uid)
                records.append([date,km,cell('RK'),clean(tr.xpath('./td')[1]),cell('N'),cell('S'),clean(tr.xpath('./td')[3]),cell('B'),cell('CT'),cell('SX'),part])
            nxt=page.xpath('//span[contains(@id,"DataPager_Results_Event_List")]/a[@href and contains(.,"Suivant")]')
            if not nxt: break
            params={e.get('name'):e.get('value','') for e in page.xpath('//form//input[@type="hidden" and @name]')}
            params.update(__EVENTTARGET=re.search(r"__doPostBack\('([^']+)'",nxt[0].get('href'))[1],__EVENTARGUMENT='')
            raw=fetch(listurl,jar,params)
        assert exp==len(records),(date,km,exp,len(records))
        with path.with_suffix('.part').open('w',newline='',encoding='utf-8') as f:
            writer=csv.writer(f);writer.writerow(['race_date','distance_km','rank','time_as_published','surname','given_name','club_as_published','bib','category','sex','result_url']);writer.writerows(records)
        path.with_suffix('.part').replace(path)
        return date,km,len(records)
def run(e):
    try: print(collect(e),flush=True)
    except Exception as ex: print('ERROR',e['date'],e['km'],repr(ex),flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=3) as pool: list(pool.map(run,inventory))
