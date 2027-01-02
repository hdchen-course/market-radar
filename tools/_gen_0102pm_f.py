import json,urllib.request,datetime,statistics
# 檢驗：14:00-14:10Z 是否為每日常態的量能尖峰（排程流量假說）vs 本日獨有（事件假說）
for s in ['XPTUSDT','XAUUSDT','BTCUSDT','SOXLUSDT','ETHUSDT']:
    u=f"https://fapi.binance.com/fapi/v1/klines?symbol={s}&interval=5m&limit=1500"
    d=json.load(urllib.request.urlopen(u,timeout=25))
    vols=[float(r[5]) for r in d]
    print('=====',s,'（視窗', datetime.datetime.fromtimestamp(d[0][0]/1000,datetime.UTC).strftime('%m-%d %HZ'),'→',datetime.datetime.fromtimestamp(d[-1][0]/1000,datetime.UTC).strftime('%m-%d %HZ'),'）')
    for i,r in enumerate(d):
        t=datetime.datetime.fromtimestamp(r[0]/1000,datetime.UTC)
        if t.hour==14 and t.minute==5:
            med=statistics.median(vols[max(0,i-12):i]) or 1
            # 同時算整個序列的 x 倍分位
            print('   %s 14:05Z vol x%.2f'%(t.strftime('%m-%d'),vols[i]/med))
    # 全序列 x 倍的分位，確認 x327 有多罕見
    mult=[]
    for i in range(12,len(d)):
        med=statistics.median(vols[i-12:i]) or 1
        mult.append(vols[i]/med)
    mult_s=sorted(mult)
    def pct(v):
        import bisect; return bisect.bisect_left(mult_s,v)/len(mult_s)*100
    print('   全序列 n=%d 倍數 中位=%.2f p90=%.2f p99=%.2f 最大=%.2f'%(len(mult),statistics.median(mult),mult_s[int(.9*len(mult_s))],mult_s[int(.99*len(mult_s))],mult_s[-1]))
