import json,urllib.request,datetime
def get(u):
    return json.load(urllib.request.urlopen(u,timeout=25))
print('--- 規則㉘：顯式帶 limit 測上限（period=5m）')
for lim in [500]:
    d=get(f"https://fapi.binance.com/futures/data/openInterestHist?symbol=XPTUSDT&period=5m&limit={lim}")
    print('   XPTUSDT limit=%d -> 回傳 %d 筆，%s → %s'%(lim,len(d),
      datetime.datetime.fromtimestamp(d[0]['timestamp']/1000,datetime.UTC).strftime('%m-%d %H:%MZ'),
      datetime.datetime.fromtimestamp(d[-1]['timestamp']/1000,datetime.UTC).strftime('%m-%d %H:%MZ')))
for s in ['XPTUSDT','XAUUSDT','ETHUSDT','BTCUSDT','SOLUSDT']:
    d=get(f"https://fapi.binance.com/futures/data/openInterestHist?symbol={s}&period=5m&limit=500")
    idx={datetime.datetime.fromtimestamp(x['timestamp']/1000,datetime.UTC).strftime('%m-%d %H:%M'):x for x in d}
    a=idx.get('01-02 13:55'); b=idx.get('01-02 14:00'); c=idx.get('01-02 14:05'); e=idx.get('01-02 14:15')
    if a and c:
        oa=float(a['sumOpenInterest']); oc=float(c['sumOpenInterest']); oe=float(e['sumOpenInterest']) if e else None
        print('%-10s OI口 13:55=%.2f 14:05=%.2f (%+.4f%%) 14:15=%s (%+.4f%%)'%(s,oa,oc,(oc/oa-1)*100,
              ('%.2f'%oe) if oe else 'NA', ((oe/oa-1)*100) if oe else 0))
    else:
        print(s,'窗內缺值 a=%s c=%s'%(bool(a),bool(c)))
