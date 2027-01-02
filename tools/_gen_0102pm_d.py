import json,urllib.request,datetime,statistics
for sym in ['BTCUSDT','SOXLUSDT','SPYUSDT','XAUUSDT']:
    u=f"https://fapi.binance.com/fapi/v1/klines?symbol={sym}&interval=5m&limit=120"
    d=json.load(urllib.request.urlopen(u,timeout=20))
    vols=[float(r[5]) for r in d]
    print('=====',sym)
    for i,r in enumerate(d):
        t=datetime.datetime.fromtimestamp(r[0]/1000,datetime.UTC)
        if not (t.strftime('%m-%d')=='01-02' and 13<=t.hour<=15): continue
        med=statistics.median(vols[max(0,i-12):i]) or 1
        m=vols[i]/med
        print('  %s C=%s H=%s L=%s vol x%.1f%s'%(t.strftime('%H:%MZ'),r[4],r[2],r[3],m,'  <<<' if m>=3 else ''))
