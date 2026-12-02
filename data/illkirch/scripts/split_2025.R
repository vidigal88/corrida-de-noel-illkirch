Sys.setlocale("LC_CTYPE","en_US.UTF-8")
library(readxl)
args <- commandArgs(trailingOnly = TRUE)
stopifnot(length(args) == 2)
for(k in c(5,10)){
  x <- as.data.frame(read_excel(args[1],sheet=paste(k,"Km"),col_types="text",.name_repair="minimal"))
  names(x) <- c("rank","bib","nationality","name_as_published","team","sex","category","category_rank","time","gap","gun_time","mean_speed")
  for(col in c("time","gun_time")){
    t <- suppressWarnings(as.numeric(x[[col]]))
    sel <- !is.na(t)
    seconds <- as.integer(round(t[sel]*86400))
    stopifnot(all(abs(t[sel]*86400-seconds)<1e-6))
    x[[col]][sel] <- sprintf("%02d:%02d:%02d",seconds%/%3600,(seconds%/%60)%%60,seconds%%60)
  }
  write.csv(data.frame(race_date="2025-12-07",distance_km=k,x),file.path(args[2],sprintf("%dkm.csv",k)),row.names=FALSE,na="",fileEncoding="UTF-8")
}
