import json,urllib.request,datetime
# 5m klines around the 11Z oil spike + natgas 09-10Z
for sym in ['CLUSDT','NATGASUSDT']:
    u=f"https://fapi.binance.com/fapi/v1/klines?symbol={sym}&interval=5m&limit=180"
    d=json.load(urllib.request.urlopen(u,timeout=20))
    print('=====',sym)
    vols=[float(r[5]) for r in d]
    import statistics
    for i,r in enumerate(d):
        t=datetime.datetime.fromtimestamp(r[0]/1000,datetime.UTC)
        if not ('01-02' == t.strftime('%m-%d') and 7<=t.hour<=12): continue
        med=statistics.median(vols[max(0,i-12):i]) or 1
        mult=vols[i]/med
        flag='  <<<' if mult>=4 else ''
        print('  %s C=%s H=%s L=%s vol x%.1f%s'%(t.strftime('%H:%MZ'),r[4],r[2],r[3],mult,flag))
