import json,urllib.request,datetime,statistics,bisect
def get(u): return json.load(urllib.request.urlopen(u,timeout=30))
def klines(sym,itv,limit,endTime=None):
    u=f"https://fapi.binance.com/fapi/v1/klines?symbol={sym}&interval={itv}&limit={limit}"
    if endTime: u+=f"&endTime={endTime}"
    return get(u)
def oihist(sym,period,limit):
    return get(f"https://fapi.binance.com/futures/data/openInterestHist?symbol={sym}&period={period}&limit={limit}")

def run(sym,N):
    print('######## %s  N=%d 根 1h（事前宣告；完成棒；OPEN 對齊）'%(sym,N))
    oi=oihist(sym,'1h',500)
    kl=klines(sym,'1h',500)
    # index klines by openTime
    kmap={r[0]:r for r in kl}
    # 末根未完成 → 去掉最後一筆 kline 的 openTime
    last_open=kl[-1][0]
    oi=[x for x in oi if x['timestamp']!=last_open]
    oi=oi[-N:]
    t0=oi[0]['timestamp']; t1=oi[-1]['timestamp']
    f=lambda ms: datetime.datetime.fromtimestamp(ms/1000,datetime.UTC).strftime('%m-%d %HZ')
    print('  窗 %s → %s（終端已排除未完成棒 %s）'%(f(t0),f(t1),f(last_open)))
    # 隱含價反算校驗（規則㊲）：名目/口數 vs 該根 OPEN
    devs=[]
    for x in oi:
        k=kmap.get(x['timestamp'])
        if not k: continue
        imp=float(x['sumOpenInterestValue'])/float(x['sumOpenInterest'])
        o=float(k[1]); c=float(k[4])
        devs.append((abs(imp/o-1)*100, abs(imp/c-1)*100))
    print('  隱含價校驗：對 OPEN 偏差 中位 %.4f%% 最大 %.4f%%｜對 CLOSE 偏差 中位 %.4f%% 最大 %.4f%%  ⇒ %s'%(
        statistics.median([d[0] for d in devs]),max(d[0] for d in devs),
        statistics.median([d[1] for d in devs]),max(d[1] for d in devs),
        'OPEN 對齊通過(≤0.05%)' if max(d[0] for d in devs)<=0.05 else 'OPEN 對齊未通過'))
    # OI 口數 / 名目
    o_c0=float(oi[0]['sumOpenInterest']); o_c1=float(oi[-1]['sumOpenInterest'])
    o_v0=float(oi[0]['sumOpenInterestValue']); o_v1=float(oi[-1]['sumOpenInterestValue'])
    # 價格（以 OPEN 對齊）
    p0=float(kmap[t0][1]); p1=float(kmap[t1][4])
    # taker：用 klines 第9欄 takerBuyBaseVolume 逐根加總（規則㉔）
    tb=0.0; tot=0.0
    for x in oi:
        k=kmap[x['timestamp']]
        tb+=float(k[9]); tot+=float(k[5])
    net=(2*tb-tot); netpct=net/tot*100
    print('  OI 口數 %.2f → %.2f  (%+.4f%%)   ★主軸'%(o_c0,o_c1,(o_c1/o_c0-1)*100))
    print('  OI 名目 $%.1fM → $%.1fM (%+.4f%%)  ※價格大跌時名目必然為負＝機械結果（規則㊶），僅供對照'%(o_v0/1e6,o_v1/1e6,(o_v1/o_v0-1)*100))
    print('  價格（窗起 OPEN → 窗末 CLOSE） %.4f → %.4f (%+.4f%%)'%(p0,p1,(p1/p0-1)*100))
    print('  taker 淨買佔雙邊 %+.4f%%（逐根 takerBuyBaseVolume 加總）'%netpct)
    # 窗起分位（雙軸）
    allc=[float(x['sumOpenInterest']) for x in oihist(sym,'1h',500)]
    win_c=[float(x['sumOpenInterest']) for x in oi]
    win_p=[float(kmap[x['timestamp']][4]) for x in oi]
    def pr(v,arr):
        s=sorted(arr); return bisect.bisect_left(s,v)/len(s)*100
    print('  窗起分位：OI 軸 %.1f｜價格軸 %.1f（30–70 為合格帶）'%(pr(win_c[0],win_c),pr(float(kmap[t0][4]),win_p)))
    # 規則㊱ 分母門檻：|taker 淨|% 的 p25
    hist=[]
    full_oi=oihist(sym,'1h',500); fmap={x['timestamp']:x for x in full_oi}
    ks=[r for r in kl if r[0] in fmap]
    for i in range(len(ks)-N):
        w=ks[i:i+N]; tb2=sum(float(r[9]) for r in w); tt=sum(float(r[5]) for r in w)
        hist.append(abs(2*tb2-tt)/tt*100)
    hs=sorted(hist)
    p25=hs[int(.25*len(hs))]
    print('  規則㊱ 分母檢驗：|taker 淨|%%=%.4f vs 近 %d 個滾動 %d 根窗的 p25=%.4f ⇒ %s'%(abs(netpct),len(hist),N,p25,'通過' if abs(netpct)>=p25 else '未通過，不得解讀'))
    print('  taker 分位：|值|分位 %.1f｜帶號分位 %.1f'%(pr(abs(netpct),hist),pr(netpct,[ (2*sum(float(r[9]) for r in ks[i:i+N])-sum(float(r[5]) for r in ks[i:i+N]))/sum(float(r[5]) for r in ks[i:i+N])*100 for i in range(len(ks)-N)])))
    # 跨窗長穩健性（規則㊶/㊹）
    print('  跨窗長 OI 口數符號穩健性：',end='')
    for n2 in [12,20,24,30,40,48,60]:
        o2=[x for x in full_oi if x['timestamp']!=last_open][-n2:]
        a=float(o2[0]['sumOpenInterest']); b=float(o2[-1]['sumOpenInterest'])
        print(' N=%d:%+.2f%%'%(n2,(b/a-1)*100),end='')
    print()
for s,N in [('BTCUSDT',40),('ETHUSDT',40),('ETHUSDT',60)]:
    try: run(s,N)
    except Exception as e: print(s,'ERR',repr(e)[:160])
    print()
