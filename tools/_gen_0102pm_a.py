import json,urllib.request,datetime,time
def k(sym,itv='1h',limit=72):
    u=f"https://fapi.binance.com/fapi/v1/klines?symbol={sym}&interval={itv}&limit={limit}"
    return json.load(urllib.request.urlopen(u,timeout=20))
syms="CLUSDT BZUSDT NATGASUSDT XAUUSDT XAGUSDT COPPERUSDT BTCUSDT ETHUSDT SPYUSDT QQQUSDT SOXXUSDT SOXLUSDT NVDAUSDT MSTRUSDT KORUUSDT EWYUSDT XPTUSDT XPDUSDT".split()
out={}
for s in syms:
    try:
        rows=k(s)
        out[s]=rows
        print(s,'rows',len(rows))
    except Exception as e:
        print(s,'ERR',e)
    time.sleep(0.05)
json.dump(out,open('/tmp/kl_0102.json','w'))
# print hourly path for CL and XAU
for s in ['CLUSDT','XAUUSDT','BTCUSDT']:
    print('====',s)
    for r in out[s][-30:]:
        t=datetime.datetime.fromtimestamp(r[0]/1000,datetime.UTC).strftime('%m-%d %HZ')
        print(t,'O=%s H=%s L=%s C=%s V=%.0f qv=%.1fM'%(r[1],r[2],r[3],r[4],float(r[5]),float(r[7])/1e6))
