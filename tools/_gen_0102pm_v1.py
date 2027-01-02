import json,urllib.request,datetime,collections
def get(u): return json.load(urllib.request.urlopen(u,timeout=25))
print('=== 驗證1：CLUSDT funding 是否「大量為零」⇒ 分位無鑑別力')
for s in ['CLUSDT','COPPERUSDT','NATGASUSDT','SPYUSDT','XAUUSDT','BTCUSDT','ETHUSDT']:
    d=get(f"https://fapi.binance.com/fapi/v1/fundingRate?symbol={s}&limit=500")
    v=[float(x['fundingRate']) for x in d]
    z=sum(1 for x in v if x==0.0); last120=v[-120:]
    z120=sum(1 for x in last120 if x==0.0)
    neg=sum(1 for x in v if x<0); pos=sum(1 for x in v if x>0)
    print('  %-12s n=%d 零=%d(%.1f%%) 近120期零=%d(%.1f%%) 負=%d 正=%d max=%+.6f%% 最新=%+.6f%%'%(
      s,len(v),z,z/len(v)*100,z120,z120/120*100,neg,pos,max(v)*100,v[-1]*100))
