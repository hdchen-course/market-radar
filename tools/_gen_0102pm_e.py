import json,urllib.request,datetime,statistics
syms="BTCUSDT ETHUSDT XAUUSDT XAGUSDT CLUSDT BZUSDT NATGASUSDT SPYUSDT QQQUSDT SOXXUSDT SOXLUSDT NVDAUSDT MSTRUSDT EWYUSDT KORUUSDT COPPERUSDT XPTUSDT XPDUSDT SOLUSDT XRPUSDT".split()
print('%-12s %9s %9s %9s  %8s  %7s'%('sym','C@14:00','C@14:10','chg%','vol_x@14:05','rng%'))
rows=[]
for s in syms:
    try:
        u=f"https://fapi.binance.com/fapi/v1/klines?symbol={s}&interval=5m&limit=120"
        d=json.load(urllib.request.urlopen(u,timeout=20))
    except Exception as e:
        print(s,'ERR',e); continue
    vols=[float(r[5]) for r in d]
    idx={}
    for i,r in enumerate(d):
        t=datetime.datetime.fromtimestamp(r[0]/1000,datetime.UTC)
        idx[t.strftime('%m-%d %H:%M')]=i
    i0=idx.get('01-02 14:00'); i1=idx.get('01-02 14:05'); i2=idx.get('01-02 14:10')
    if None in (i0,i1,i2): print(s,'missing'); continue
    c0=float(d[i0][4]); c2=float(d[i2][4])
    med=statistics.median(vols[max(0,i1-12):i1]) or 1
    lo=float(d[i1][3]); hi=float(d[i1][2])
    rows.append((s,c0,c2,(c2/c0-1)*100,vols[i1]/med,(hi-lo)/c0*100))
for r in sorted(rows,key=lambda x:-x[4]):
    print('%-12s %9.4f %9.4f %+8.4f%%  x%7.2f  %6.3f%%'%r)
