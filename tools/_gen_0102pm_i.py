import json,urllib.request,time
def rma(v,n):
    r=[None]*len(v); s=sum(v[:n])/n; r[n-1]=s
    for i in range(n,len(v)): s=(s*(n-1)+v[i])/n; r[i]=s
    return r
def stcalc(H,L,C,n=300,m=3.0):
    tr=[H[0]-L[0]]
    for i in range(1,len(C)):
        tr.append(max(H[i]-L[i],abs(H[i]-C[i-1]),abs(L[i]-C[i-1])))
    a=rma(tr,n)
    if a[-1] is None: return None
    hl=(H[-1]+L[-1])/2
    up=hl+m*a[-1]; lo=hl-m*a[-1]
    d='LONG' if C[-1]>up else ('SHORT' if C[-1]<lo else '中性')
    return d,C[-1],up,lo,a[-1]
def yf(sym,days=900,itv='1d'):
    p2=int(time.time()); p1=p2-86400*days
    u=f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?period1={p1}&period2={p2}&interval={itv}"
    req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
    d=json.load(urllib.request.urlopen(req,timeout=25))['chart']['result'][0]
    q=d['indicators']['quote'][0]
    return [(q['high'][i],q['low'][i],q['close'][i]) for i in range(len(d['timestamp'])) if q['close'][i] is not None]
rows=yf('SOXX',1200)
H=[r[0] for r in rows];L=[r[1] for r in rows];C=[r[2] for r in rows]
print('SOXX Yahoo 日線 n=',len(rows))
for n in [300,200,150]:
    r=stcalc(H,L,C,n)
    print('  1d ST(%d,3): %s c=%.4f U=%.4f L=%.4f ATR=%.4f'%((n,)+r) if r else '  1d ST(%d,3): 資料不足'%n)
def bn(sym,itv,lim):
    u=f"https://fapi.binance.com/fapi/v1/klines?symbol={sym}&interval={itv}&limit={lim}"
    d=json.load(urllib.request.urlopen(u,timeout=25))
    return [float(r[2]) for r in d],[float(r[3]) for r in d],[float(r[4]) for r in d]
for sym,itv in [('SOXXUSDT','4h'),('CLUSDT','1d'),('CLUSDT','4h')]:
    H,L,C=bn(sym,itv,1000)
    print('%s %s n=%d'%(sym,itv,len(C)))
    for n in [300,200,150]:
        r=stcalc(H,L,C,n)
        print('   ST(%d,3): %s c=%.4f U=%.4f L=%.4f ATR=%.4f'%((n,)+r) if r else '   ST(%d,3): 資料不足'%n)
