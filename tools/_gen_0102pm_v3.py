import json,urllib.request,datetime
def get(u,h=None):
    req=urllib.request.Request(u,headers=h or {'User-Agent':'Mozilla/5.0'})
    return json.load(urllib.request.urlopen(req,timeout=25))
print('=== 驗證3：CL 最新 funding 結算時戳與水位')
d=get("https://fapi.binance.com/fapi/v1/fundingRate?symbol=CLUSDT&limit=10")
for x in d: print('  ',datetime.datetime.fromtimestamp(x['fundingTime']/1000,datetime.UTC).strftime('%m-%d %H:%MZ'),'%+.6f%%'%(float(x['fundingRate'])*100))
print('=== 驗證4：Deribit DVOL 12/31 20-23Z 基準（BTC vs ETH 各自）')
import time
for c in ['BTC','ETH']:
    r=get(f"https://www.deribit.com/api/v2/public/get_volatility_index_data?currency={c}&start_timestamp={int((time.time()-3*86400)*1000)}&end_timestamp={int(time.time()*1000)}&resolution=3600")['result']['data']
    print(' ',c)
    for x in r:
        t=datetime.datetime.fromtimestamp(x[0]/1000,datetime.UTC)
        if (t.strftime('%m-%d')=='12-31' and 20<=t.hour<=23) or (t.strftime('%m-%d')=='01-01' and t.hour==23) or (t.strftime('%m-%d')=='01-02' and t.hour in (0,14,15)):
            print('    ',t.strftime('%m-%d %HZ'),'O=%.2f H=%.2f L=%.2f C=%.2f'%(x[1],x[2],x[3],x[4]))
