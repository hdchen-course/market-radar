# -*- coding: utf-8 -*-
import json,sys
sys.path.insert(0,'/Volumes/workplace/EnglishTraining/market-radar/tools')
P=lambda n: json.load(open('/tmp/part%d.json'%n,encoding='utf-8'))
D={}
for i in (1,2,3,4): D.update(P(i))
D.pop('_markers',None)
# --- s0 rows key 正規化
for r in D['s0_backtest']['rows']:
    if 'dir' in r: r['pred_dir']=r.pop('dir')
    r.setdefault('pred_dir','—')
    if 'range_res' in r or 'dir_res' in r:
        rr=r.pop('range_res','—'); dr=r.pop('dir_res','—')
        r['result']=('區間：%s ｜ 方向：%s'%(rr,dr))
    r.setdefault('result','—')
# --- s3 alert
D['s3_consensus']['alert']="<b style='color:#ff6b6b'>★最大 Mispricing：<b>「地緣升級 ⇒ 買黃金」這條反射已連續三個獨立觀測被否證，而且本期是在最極端的條件下被否證的。</b></b>今日這個窗裡同時發生：伊朗最高領袖可能已被擊斃、伊朗外長宣告荷姆茲海峽關閉、IRGC 禁止油輪停靠波灣港口、<b>美軍撤除商船護航</b>、QatarEnergy 關閉全球最大 LNG 出口港、IRGC 宣稱打擊沙烏地 Ras Tanura——而 <b>XAUUSDT 在 W2 窗是 -0.0014%</b>（幾乎正好是零）。<b style='color:#2ecc71'><br>★<b>這不是「沒有資料」，是「有陽性對照組的否證」</b>：同一場子、同一時鐘、WTI +13.43%、Brent +11.05%、天然氣 +4.86% ⇒ <b>工具有能力動，黃金沒有動。</b></b><b style='color:#ff6b6b'><br>★而 14:05Z 那根 5 分鐘 K 棒給了機制：20 檔互不相關的永續同時爆量全跌，<b>黃金 x10.04、白金 x327.75（視窗最大值）也在其中</b>，同時 BTC/ETH/XAU 的未平倉<b>口數</b>同步下降（-0.63%／-1.43%／-0.13%）⇒ <b>在這個 regime 裡，黃金被當成籌資資產（平倉換現金）而不是避險資產。</b></b><b style='color:#f0b72f'><br>交易意涵（非建議，是判準）：只要「去槓桿」還是主導力量，<b>地緣利多對黃金就不會線性傳導</b>；要看到避險腿，必須先看到去槓桿停止（OI 口數止跌）或實體場子（COMEX/LBMA）給出獨立於永續的溢價。事前宣稱⑬正是在量這件事。</b>"
# --- s6 scenarios_5d key
for k in ('xau','xag','btc','eth'):
    for s in D['s6'][k]['scenarios_5d']:
        if 'scenario' in s: s['name']=s.pop('scenario')
# --- s6 stocks quick key
for q in D['s6']['stocks']['quick']:
    q['dir']=q.pop('dir_tag','—'); q['levels']=q.pop('key','—')
# --- s7 options_structure
D['s7_banks']['options_structure']="<b>VIX 期限結構（12/31 凍結）</b>：VIX <b>17.69</b>（+5.1724%，O 17.62／H 19.47／L 17.36 ⇒ <b>收在日內區間 15.6% 位置</b>）｜VXN <b>23.60</b>（+2.3861%，H 25.13）｜<b style='color:#ff6b6b'>MOVE <b>100.29</b>（+13.1431%／+11.65 點，O 93.37／H 100.32／L 93.36 ⇒ <b>收在區間 99.8% 位置</b>、<b>破 100 整數關</b>）</b><br><b style='color:#f0b72f'>★<b>保險的定價是分裂的</b>：利率波動是系統性的（MOVE 收在日高附近）、股票避險是當天買當天被賣掉的（VIX 收在日低附近、日高 19.47 沒守住）、加密隱波只有 BTC 在加價（<b>BTC 60.38→63.14 ＝ +2.76 點</b>；<b>ETH 68.28→68.63 ＝ +0.35 點、幾乎持平</b>——<b style='color:#ff6b6b'>原稿把 BTC 的基準套到 ETH 上，ETH 12/31 20–23Z 真值是 67.79–68.47，已更正</b>；且兩條序列高點都在 01-01 23Z–01-02 00Z ＝ 領袖被擊斃傳聞，<b>今日三件升級沒有推升隱波</b>）⇒ <b>市場在對「利率」買保險，不是對「股票」買保險。</b></b><br><b>GEX / Call Skew</b>：<b style='color:#aaa'>SPX GEX 無免費源；Deribit 完整選擇權鏈僅取到 DVOL 指數 ⇒ Call Skew 不報（均為揭露的盲區，非省略）。</b><br><b>MSTR 選擇權結構</b>：最近到期 2027-01-08 Max Pain <b>65.00</b>；跨 3 到期（1/8・1/15・1/22）合算 Max Pain 70.00；Call 牆 110.00(OI 29,082)／145.00(24,421)／500.00(23,972)；Put 牆 40.00(39,624)／45.00(37,104)／5.00(30,402)；<b>PCR OI 0.71／Vol 0.56</b>；Gamma 近似 <b>負 γ</b>（放大波動、追漲殺跌），γ 牆 call 70.00／put 60.00。<b style='color:#ff6b6b'>　★工具以 Yahoo 延遲價 64.10 算「現價距 Max Pain 低於 1.4%」——<b>永續現價 59.90 ⇒ 實距 -7.85%，該句本期不採用</b>（同型問題連二期）。</b><b style='color:#aaa'><br>★CBOE 主源 403 <b>連二十五期</b> ⇒ 自動降級 Yahoo v7；OI 為 T+1 結算 ＝ <b>結構底稿非即時訊號</b>；Max Pain 是機械磁吸傾向非預測；γ 符號繫於做市商持倉假設、<b>只當量級參考、方向無法驗證</b>。</b>"
# --- dashboard 正規化
dd=D['dashboard']
dd['etf']=[{"grp":"TQQQ / SQQQ","long":"TQQQ","mult":"3x","long_chg":"—","short":"SQQQ","short_chg":"+14.7%（5日）","rvol":"—"},
 {"grp":"SOXL / SOXS","long":"SOXL","mult":"3x","long_chg":"-22.6%（5日）","short":"SOXS","short_chg":"+27.1%（5日）","rvol":"—"},
 {"grp":"NVDL / NVD","long":"NVDL","mult":"2x","long_chg":"—","short":"NVD","short_chg":"—","rvol":"—"},
 {"grp":"SKUU / SKDD","long":"SKUU","mult":"2x","long_chg":"—","short":"SKDD","short_chg":"+20.0%（5日）","rvol":"—"},
 {"grp":"MSTU / MSTZ","long":"MSTU","mult":"2x","long_chg":"—","short":"MSTZ","short_chg":"—","rvol":"🔴 風險極高，空手觀望"}]
dd['lights']=[
 {"name":"信用燈","signal":"N/A","tok":"grey","why":"dashboard 的 FRED 兩條 OAS 序列<b>又 timeout</b>；我自行直抓 csv 取得 HY <b>3.56</b>／IG <b>0.96</b>，<b>但 as-of 12/30 ＝ 事件之前，12/31 值要等 1/4</b>"},
 {"name":"股市壓力旗標","signal":"ON","tok":"bear","why":"Risk-Off 63/100、覆蓋 6/6、股票類永續零檔上漲"},
 {"name":"日內大單邊","signal":"66%","tok":"accent","why":"順勢但必掛保本、開盤後確認才進"},
 {"name":"能源腿","signal":"極強","tok":"bear","why":"WTI +13.43%／Brent +11.05%／天然氣 +4.86%，但 funding 98 分位 ⇒ 擁擠"},
 {"name":"避險腿","signal":"缺席（第三次）","tok":"bear","why":"XAU W2 -0.0014%、14:05Z 脈衝連黃金一起被賣且 OI 口數下降"}]
dd['binance']=[{"name":x['lbl'],"price":x['val'],"chg":x['chg']} for x in dd['binance']]
dd['movers_up']=[{"sym":m['sym'],"pct":m['chg'],"px":m['price']} for m in dd['movers_up']]
dd['movers_dn']=[]
dd.pop('movers24_up',None); dd.pop('movers24_dn',None); dd.pop('fed',None); dd.pop('credit',None)
dd['risk_rows']=[{"lbl":r['lbl'],"val":r['val'],"chg":r['chg']} for r in dd['risk_rows']]
dd['trend_rows']=[{"lbl":r['lbl'],"val":r['val'],"chg":r['chg']} for r in dd['trend_rows']]
# --- adversarial / footer 由 patch 腳本填
adv=json.load(open('/tmp/adv.json',encoding='utf-8')) if __import__('os').path.exists('/tmp/adv.json') else None
if adv:
    D['adversarial']=adv['adversarial']; D['footer']=adv['footer']
else:
    D['adversarial']={"gate_a":True,"gate_b":True,"gate_c":False,"subagent_opened":True,"verdicts":[{"claim":"PENDING","verdict":"PLAUSIBLE","note":"pending"}]}
    D['footer']="PENDING"
import report_schema
errs=report_schema.validate(D)
print('schema errors:',len(errs) if errs else 0)
for e in (errs or [])[:40]: print('  ',e)
json.dump(D,open('/tmp/merged.json','w'),ensure_ascii=False)
print('merged written, keys',list(D.keys()))
