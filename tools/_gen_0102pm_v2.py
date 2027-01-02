import json,urllib.request,datetime
def get(u): return json.load(urllib.request.urlopen(u,timeout=25))
print('=== 驗證2：事件窗 OI 口數變動（01-01 16Z → 01-02 14Z，1h period）')
syms="CLUSDT BZUSDT NATGASUSDT XAUUSDT XAGUSDT COPPERUSDT BTCUSDT ETHUSDT SPYUSDT QQQUSDT SOXXUSDT SOXLUSDT NVDAUSDT MSTRUSDT KORUUSDT EWYUSDT XPTUSDT XPDUSDT SOLUSDT".split()
up=dn=0; rows=[]
for s in syms:
    try:
        d=get(f"https://fapi.binance.com/futures/data/openInterestHist?symbol={s}&period=1h&limit=500")
    except Exception as e:
        print('  ',s,'ERR',repr(e)[:60]); continue
    idx={datetime.datetime.fromtimestamp(x['timestamp']/1000,datetime.UTC).strftime('%m-%d %HZ'):float(x['sumOpenInterest']) for x in d}
    a=idx.get('01-01 16Z'); b=idx.get('01-02 14Z')
    if a and b:
        ch=(b/a-1)*100; rows.append((s,a,b,ch))
for s,a,b,ch in sorted(rows,key=lambda x:-x[3]):
    print('  %-12s %14.2f → %14.2f  %+8.3f%%'%(s,a,b,ch))
print('  上升 %d / 下降 %d / 共 %d'%(sum(1 for r in rows if r[3]>0),sum(1 for r in rows if r[3]<0),len(rows)))
