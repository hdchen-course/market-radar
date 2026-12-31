# -*- coding: utf-8 -*-
"""part F：dashboard / adversarial / footer"""
import json
D={}
dash=json.load(open('/tmp/dash.json'))
# 已知口徑 bug：movers 清單與自身 ETF 欄方向相反（SECZ -13.2% vs v7 當盤 +0.1972%）⇒ 清空不採用
dash['movers_up']=[]; dash['movers_dn']=[]
dash['summary']=(dash.get('summary','')+
  "　｜<b style='color:#ff6b6b'>★本期口徑揭露（三件）：(1) movers 清單再度與自身 ETF 欄方向相反"
  "（顯示 SECZ -13.2%，而 v7 當盤為 +0.1972%）⇒ 視窗非當盤，<b>已清空不採用</b>（連三期）；"
  "(2) 內建 FRED 抓取再度 timeout 顯示 N/A，我改用 20s＋簡單 UA 直打成功（HY 3.51／IG 0.96，皆 12/29 印次）⇒ 是工具 timeout 設定問題，非來源掛掉；"
  "(3) DXY 自報變動與直算（+0.1561%）連十二期不符，一律以直算為準。</b>")
D["dashboard"]=dash

D["adversarial"]={
 "gate_a":True,"gate_b":True,"gate_c":False,"subagent_opened":True,
 "verdicts":[
  {"claim":"<b>閘門判定</b>：(a) 追蹤庫任一 |24h%| ≥5.0 ⇒ <b>【是】</b>（銅 +9.58／鈀 +7.40／白金 +7.10／銀 +5.54／油 +5.28／MSTR +6.50，多檔遠超門檻）；(b) 當日有關稅/地緣突發 ⇒ <b>【是】</b>（Section 232 銅關稅公告＋荷姆茲油輪遇襲＋初領失業金）；(c) 本 session 無任何進出場/加減碼動作詞 ⇒ <b>【否】</b>。<b style='color:#2ecc71'>(a)(b) 皆為【是】⇒ 已開獨立 general-purpose subagent 執行對抗式驗證（非主線程三問）。</b>",
   "verdict":"CONFIRMED","note":"reviewer 回傳 12 條宣稱裁決＋7 項風險追查＋9 條它自己失敗的攻擊＋12 項我漏掉的事實。<b>我對其中 5 條關鍵更正逐一獨立複核後採納，並據此改寫報告。</b>"},

  {"claim":"<b>C1</b>：銅 +9.5812% 的催化＝川普簽署 Section 232 公告，自 2027/1/1 對精煉銅課 15% 關稅（2028 升至 30%）","verdict":"CONFIRMED",
   "note":"<b style='color:#2ecc71'>★由「新聞轉述」升級為「一手官方文件」</b>：reviewer 找到 whitehouse.gov 公告原文《Further Strengthening Actions Taken to Adjust Imports of Copper Into the United States》，<b>簽署日為 2026-12-30</b>，條文明定 15% 自 <b>2027/1/1 00:01 ET</b> 生效至 2027/12/31、30% 自 2028/1/1 起；含「Trade Agreement Partners」(UK/EU/日/韓/墨/加) 的 drawback 條款、第 11 條允許對 2028/1/1 前達成協議的國家暫停或修改。<b style='color:#f0b72f'>★關鍵：全文<b>只提 copper alloys，完全未提銀/白金/鈀金</b>（這直接影響 C5 的機制定性）。</b>　更正用字：<b>簽署日 12/30、上線時間 12/31 約 02:4xZ</b>（我原寫法易被讀成 12/31 簽署）。"},

  {"claim":"<b>C2</b>：這是美國進口關稅溢價重定價，<b>不是</b>全球銅需求","verdict":"REFUTED",
   "note":"<b style='color:#ff6b6b'>★本期最重要的一條更正，打掉的是我的頭條論證的後半句。</b>我只量了美國上市標的，<b>看不到全球腿，而全球腿真實存在且很大</b>："
     "<b>LME 三個月期一度 +9%、短暫突破 $13,000/t；上海 SHFE 直接<b>漲停</b>；印度 MCX 銅期貨 +9%；FTSE 100 由礦商領漲</b>"
     "（Disruption Banking 13:21:11Z、BigGo 08:36:00Z、SMM 06:49:00Z、Livemint 04:22:37Z、Proactive 08:57:00Z）。"
     "拆解：事件前 COMEX 對 LME 溢價約 1.3% → 峰值約 <b>10.2%</b>（$1,322/t ＝ 已定價 15% 關稅的約 68%）⇒ "
     "<b>COMEX 峰值 +18.4~18.6pp 之中，約 9pp 是全球重定價、約 9.6pp 是美國溢價，大致各半，而非「不是全球」。</b>"
     "　<b style='color:#f0b72f'>且我的梯度<b>並非單調</b>：ERO +6.5003%（100% 巴西、零美國產能）＞ SCCO +5.8309% ⇒ 梯度只能量「溢價腿」，不能量全貌。</b>"
     "　機制（CRU 經 Disruption Banking）：關稅<b>鎖住</b>了持續把金屬吸入美國的套利（美國精煉庫存約 170 萬噸≈一年消費量），"
     "反而讓<b>美國以外（尤其中國）面臨長期偏緊</b>——這正是全球腿的來源。<b>已照此改寫 Section 3 與 s4 驅動欄。</b>"},

  {"claim":"<b>R1</b>：銅 +9.58% 是否為期貨轉倉假象（1/1 為合約邊界，規則㉚）","verdict":"CONFIRMED","note":
     "<b style='color:#2ecc71'>攻擊失敗、原值成立。</b>HG=F 解析為 <b>HGH27（2027 年 3 月）</b>，該合約自身日收 12/29 5.4355→12/30 5.4795→12/31 6.0045 ⇒ <b>兩端同一合約</b>；"
     "HGZ26 早已停止（12/29 最後 5.378）。整條曲線平行上移（HGF27 +9.49%／HGH27 +9.58%／HGK27 +9.54%）＝水位重定價的指紋，非轉倉。"
     "<b style='color:#f0b72f'>★並由此銀行規則㉚的延伸陷阱：Yahoo 的 <code>chartPreviousClose</code> 對 HG=F 是<b>跨合約拼接</b>的——"
     "2d range 回 5.4325（HGF27 的 12/30 收）、period1/period2 回 5.378（HGZ26 的 12/29 收），只有 v7 <code>previousClose</code> 5.4795 才對。"
     "<b>同一個代號可以取到三個不同的「前收」，只有一個是對的。</b></b>"},

  {"claim":"<b>R2</b>：BigGo 稱「紐約銅盤中 +18%」與我實測 +9.58% 的矛盾","verdict":"CONFIRMED","note":
     "<b style='color:#2ecc71'>兩者都對、已和解——而這直接打掉我的 C7。</b>Disruption Banking 原文：COMEX「rose as much as <b>18.6% to $6.4965 a pound ($14,322/t)</b>」，"
     "對我自己的 prevClose 5.4795 驗算 ＝ +18.559%，內部一致（另 Mining.com 06:24:51Z、Forbes ME 06:05:04Z 皆「逾 18%」）。"
     "<b>我用幣安 COPPERUSDT 15m 獨立複核：窗內最高 6.4890 @04:30Z ＝ +18.4232%，現 +10.9225% ⇒ 已回撤全程的 40.7%、距高 -6.33%。</b>"},

  {"claim":"<b>C3</b>：油 +5.2776% 的催化＝荷姆茲 7 艘油輪遭水雷擊中＋傳川普評估對伊朗新一輪打擊","verdict":"PLAUSIBLE","note":
     "<b style='color:#ff6b6b'>驅動正確，但我把<b>順序寫反了</b>（違反我自己的規則⑦：須印出事件前一根水位）。</b>正確時序："
     "<b>NYT 12-31 00:13:19Z「Trump Weighs New Round of Major Strikes Against Iran」在先</b>（TradingKey 02:01:52Z 已報「油價漲逾 3%」），"
     "而油輪水雷消息是 <b>06:43:00Z 才出現</b>。<b style='color:#2ecc71'>我自己上期 banked 的數字就能證明：WTI 在約 02:00Z 已到 78.49（+2.7894%）"
     "⇒ 今日 +5.28% 之中有 <b>52.8% 在油輪消息存在之前就已完成</b>。</b>"
     "⇒ 改寫為「主腿＝打擊傳聞（00:13Z），次腿＝油輪水雷（06:43Z）」。"
     "另：油價 <b>峰值 +6%（CNBC 08:40:01Z）、現 +5.28% ⇒ 已回吐約 12%</b>；"
     "且 EIA 商業庫存 <b>+500 萬桶</b>（利空）被壓過，CEOWORLD 06:11:02Z 當時還在發「Oil Prices <b>Fall</b> as U.S. Crude Stocks Rise」⇒ 已列為反向證據。"},

  {"claim":"<b>C4</b>：債市是美國自身的通膨脈衝重定價，不是全球 bond rout（證據：德債逆跌）","verdict":"CONFIRMED","note":
     "<b style='color:#2ecc71'>機制成立，且 reviewer 給了我沒有的、更強的證據：損益兩平通膨率確實走闊。</b>"
     "<b>我已獨立複核（自行拉 TIP/IEF）：TIP -0.38953%（有效久期≈6.4 ⇒ 實質殖利率約 +6.09bp）vs IEF -0.72567%（久期≈7.3 ⇒ 名目約 +9.94bp）"
     "⇒ 10 年損益兩平走闊約 <b>+3.9bp</b>，TIP 跑贏 IEF 0.336pp。</b>"
     "曲線形狀同向：TLT -1.1481% ＜ IEF -0.72567% ＜ SHY -0.09243%；LQD -0.72562%≈IEF ⇒ <b>純久期、無信用壓力</b>。"
     "<b style='color:#f0b72f'>★但「不是全球」這句須<b>軟化</b>：G4 長端四個有三個在跌（美 +10.4bp／英 +6.5bp／日 30Y +5.6bp），只有德國 -0.67bp，"
     "而德債正是伊朗升級下的教科書避險腿 ⇒ 德國是<b>被同一個故事解釋</b>，不是反例。改寫為「美國主導、英國同向、德國為避險例外」。</b>"
     "<b style='color:#2ecc71'>附帶一個我漏掉的異常（支持 C4）：美德 10 年利差走闊約 11bp，DXY 卻只 +0.1561%（UUP +0.2333%／FXE -0.1738%）"
     "⇒ 利差大動而匯率反應極弱，正符合「通膨溢價重定價（不吸引資本）」而非「實質利率重定價」。</b>"},

  {"claim":"<b>C5</b>：白銀為工業腿主導（Ag +5.5362% vs Au +1.4150%，超額 +4.12pp）","verdict":"PLAUSIBLE","note":
     "<b style='color:#f0b72f'>結論成立，但約 19% 的超額是<b>交易所口徑假象</b>，須拆解。</b>Kitco 13:55:34Z 倫敦現貨：<b>金 $3,554.80 +0.84%、銀 $42.050 +4.17%</b>。"
     "⇒ 真正的<b>全球</b> Ag-over-Au 超額是 <b>+3.33pp</b>（非 +4.12pp）；<b>金銀比現貨為 84.54</b>（非 COMEX 的 83.70）。"
     "COMEX 溢價：銀 +1.366pp、金 +0.575pp。"
     "<b style='color:#2ecc71'>工業定性仍成立（倫敦端 +3.33pp 超額、PGM 配對：Pt +7.10／Pd +7.39／PLTM +7.5490／SPPP +6.92，對銅 +9.58，"
     "梯度 Cu ＞ Pd≈Pt ＞ Ag ＞ Au 連貫地工業）。</b>"
     "<b style='color:#f0b72f'>並補一個我漏掉的配對量：白銀礦商<b>落後</b>金屬（SIL +4.0102%、SILJ +4.3855%，我已自行複核）⇒ 這是<b>價格/溢價事件</b>而非量/需求事件。</b>"},

  {"claim":"<b>R3</b>：Ag/Pt/Pd 是全球重定價（因倫敦實體 ETF 漲幅≥COMEX 期貨）","verdict":"REFUTED","note":
     "<b style='color:#ff6b6b'>我的論證方式不成立（結論對、理由錯）。</b>倫敦現貨銀 +4.17% 其實<b>小於</b> COMEX +5.54%，"
     "而 SLV/SIVR +6.08~6.11% 比現貨<b>高約 1.9pp</b>——這正是 R3 所質疑的 ETF 溢價/切價時點錯位"
     "（SLV 前收＝16:00 ET、SI=F 前收＝13:30 ET 結算、Kitco 現貨報 08:53 ET，<b>三個不同切點</b>）⇒ <b>美國上市 ETF 無法承載這個推論。</b>"
     "<b style='color:#2ecc71'>★但機制可由我手上已有的更乾淨工具證實：<b>COMEX–倫敦基差本身</b>。"
     "SI=F 42.815 vs 現貨 42.050 ⇒ 基差約 <b>+1.8%</b>（約兩個月期 ≒ 年化 11%），遠高於持有成本；"
     "而且溢價梯度<b>對「關稅候選資格」單調</b>：銅（已課稅，峰值約 10pp）≫ 銀（+1.37pp）＞ 金（+0.58pp）"
     "＝ 這就是「下一個被 Section 232 點名」的指紋，且有前例背書（2026-01-15 白銀溢價因川普不課而當天崩跌）。"
     "<b>已改用基差梯度、刪去 ETF 論證。</b></b>"},

  {"claim":"<b>R4</b>：Ag/Pt/Pd 是否有<b>自身</b>的獨立催化（我原標「待查」）","verdict":"CONFIRMED","note":
     "<b style='color:#2ecc71'>攻擊失敗（四個管道皆無）⇒ 我的「待查」標註是正確的保守。</b>公告原文未提銅以外任何金屬、無新的俄鈀措施、無關鍵礦產 232 宣布。"
     "<b style='color:#f0b72f'>但 reviewer 補了一個我該寫的背景（非催化）：兩者都是從<b>數週低點反彈進入年末最後一盤</b>"
     "（Admirals 12:26:09Z 白銀「Rebound From a Five-Week Low and a 40% Annual Fall」；Forbes ME 12:00Z 黃金「worst year since 2013」、白銀自高點 -66%）"
     "⇒ 年末倉位調整是未經量化的另一個放大器。</b><b style='color:#aaa'>（依規則：四個管道查不到只能寫「暫未查到」，不等於沒發生。）</b>"},

  {"claim":"<b>C6</b>：航空股跳空重挫佐證市場把油價當真實成本衝擊","verdict":"CONFIRMED","note":
     "<b style='color:#2ecc71'>reviewer 攻擊兩次皆失敗。</b>(1) 量級檢查乾淨通過：隱含原油 beta ＝ UAL -0.734／LUV -0.580／DAL -0.574，"
     "全部落在航空/原油正常的 -0.5~-0.8 區間，無跳級；(2) 查無航空自身催化（唯一具名項是 AAL 的古巴航班，且 24/7 Wall St 在 13:26Z 還在發"
     "「Cheaper Oil Is a Gift to Airlines」的反向稿）。配對量同向：XLE 跳空 +1.0292 後盤中 -0.2764 褪色、XLI -0.8160%（輸 SPY 0.433pp）⇒ 連貫的投入成本盤面。"},

  {"claim":"<b>C7</b>：整個複合體是隔夜跳空事件、<b>守住但未延伸</b>（SIVR 100%、COPX 99.9% 在跳空）","verdict":"REFUTED","note":
     "<b style='color:#ff6b6b'>★這是我本期最誤導的一句話。</b>跳空佔比的算術沒錯，但它算在<b>隔夜不交易的美國現貨工具</b>上，"
     "只描述了 09:30→10:00 ET，<b>遮住了 02:41Z→14:30Z 之間發生的事</b>：<b>COMEX 銅在隔夜已見頂 +18.4~18.6%，到快照時僅 +9.58~10.92%"
     "⇒ 已回撤全程的 40.7%（我自行複核）、距高 -6.33%，而且全部發生在美股開盤之前。</b>"
     "油價峰值 +6% → 現 +5.28%（回吐約 12%）；BTC 距窗內高點 -2.42%、ETH -1.71%（我自行複核）。"
     "<b style='color:#f0b72f'>說「跳空守住了」，而真正跳空的那個標的在股市開盤前就已交回一半漲幅——這正是我剛 banked 的規則㉑/㉛要防的起訖點框架錯誤。</b>"
     "<b style='color:#2ecc71'>已改寫為「隔夜事件<b>且已見頂</b>」，並指出現貨盤內唯一真正延伸的是 FCX（盤中 +2.3285pp，接近當日高 57.50）。</b>"},

  {"claim":"<b>C8</b>：BTC 為新多頭加槓桿而非空單回補","verdict":"CONFIRMED","note":
     "<b style='color:#2ecc71'>機制成立，且 reviewer 獨立重拉幣安 klines、<b>把窗起收盤複現到分（48,170.20）</b>⇒ 上期沉掉籌碼讀數的同窗錯位，本期確實修好了。</b>"
     "<b style='color:#ff6b6b'>但須補兩項揭露：(1) <b>價格維度的起點效應</b>——我事前宣告的作廢閘門只檢查 <b>OI</b> 窗起分位（56.4 通過），"
     "但 <b>BTC 的窗起<b>收盤</b>分位是 7.7</b>（近窗內最低），+5.2686% 是從第 7 分位量起的。數字我印了、但沒加 caveat。"
     "⇒ <b>下期起把 30–70 的閘門同時套用到價格維度</b>，否則這個閘門會持續放行它當初就是為了擋的那個缺陷。"
     "(2) <b>活棒漂移</b>：50,708.10 是 15Z 進行中的 tick，到 15:2xZ 完整值為 50,334.80 ⇒ +4.4936% 而非 +5.2686%（ETH 同理 +5.5078%）。已標明為「量至活棒」。</b>"},

  {"claim":"<b>C9</b>：ETH 籌碼讀數依自訂規則機械作廢（窗起分位 0.0）","verdict":"CONFIRMED","note":
     "<b style='color:#2ecc71'>reviewer 複現窗起 OI 為窗內最小值、窗起收盤分位 5.0（我 5.1）⇒ 作廢正確，並認可「規則對自己的敘事開槍」。</b>"
     "<b style='color:#f0b72f'>但它指出一個我沒看到的<b>不對稱</b>：BTC 的價格起點分位（7.7）其實<b>比</b>協助作廢 ETH 的那個價格分位（5.1）更低，"
     "而作廢卻只由 OI 軸決定 ⇒ 這是<b>閘門設計的缺口</b>，不是判斷錯誤。與 C8 的修正合併處理（見下期宣稱④-c）。</b>"},

  {"claim":"<b>C10</b>：黃金只漲 1.42% 是因為實質利率<b>飆升</b>抵銷了通膨對沖買盤","verdict":"PLAUSIBLE","note":
     "<b style='color:#ff6b6b'>「飆升」是量級灌水（違反我自己的規則：量級/分級對得上嗎），且與 C4 互相矛盾。</b>"
     "由我複核的 TIP/IEF 拆解：10 年<b>實質</b>殖利率僅約 <b>+6.09bp</b>，而名目約 +9.94bp ⇒ <b>實質漲幅小於名目、損益兩平是走闊的</b>。"
     "我不能同時主張 C4（通膨脈衝、非實質利率）與 C10（實質利率飆升）。"
     "且 <b>DFII10 2.89 是 12/29 印次（快照時 T+2）</b>，根本說不了今天的事，我原本的論述建立在一個過期水位上。"
     "<b style='color:#2ecc71'>已改寫為：實質利率僅溫和上升約 6bp 構成逆風，但黃金落後更好的解釋是——今日催化是工業與地緣的，不是貨幣的；"
     "黃金在每一個交易所口徑上對工業複合體的超額都是負的。</b>"},

  {"claim":"<b>C11</b>：MSTR +6.5043% 為 BTC beta、無自身催化","verdict":"CONFIRMED","note":
     "<b style='color:#ff6b6b'>結論對，但我犯了自己的同窗鐵則</b>：我拿 MSTR 的<b>現貨盤</b>漲幅去比 BTC 的<b>滾動 24h 永續</b> +3.26%，得出誤導的 2.0 倍。"
     "<b style='color:#2ecc71'>盤別對齊後（自 12/30 16:00 ET 股市收盤＝21:00Z 起，我自行以 5m klines 複核）：BTC +4.6288%、ETH +4.7404%"
     "⇒ <b>MSTR/BTC ＝ 6.5043/4.6288 ＝ 1.405 倍</b>，落在 MSTR 正常的 1.5–2.0 倍帶緣，確認為 beta。"
     "且該視窗由 ETF 獨立驗證：IBIT +4.5604% vs BTC、ETHA +4.6152% vs ETH，追蹤誤差僅約 0.1–0.2pp ⇒ 盤別對齊值是對的、滾動 24h 是錯的工具。</b>"},

  {"claim":"<b>C12</b>：股市溫和普跌、媒體歸因「Fed 抗通膨」，三類資產是同一筆交易","verdict":"CONFIRMED","note":
     "<b style='color:#2ecc71'>每一項反向檢查都通過</b>：XLE +0.76／XLB +0.37／XME +1.76 漲；XLU -0.51／TLT -1.15（利率敏感）跌；"
     "久期重的科技最弱（^IXIC -0.58 ＞ QQQ -0.52 ＞ SPY -0.38）；XLI -0.82（投入成本）；信用無恙（HY 3.51 連四印次不動）。"
     "<b style='color:#f0b72f'>★並補一個我漏掉的指紋變化：今日半導體是<b>跳空下跌、盤中收復</b>（NVDA 跳空 -0.889／盤中 +0.591；MU -1.811／+0.942），"
     "正是 12/30 那個「全日型 AI 去評價」的<b>鏡像</b> ⇒ <b>今天不是 AI 去評價的延續，是不同機制、同方向</b>。</b>"},

  {"claim":"<b>R7</b>：Kalshi 1 月升息序列「無法重現」、-28JAN 對應 2028 年 1 月 ⇒ 列為盲區","verdict":"REFUTED","note":
     "<b style='color:#ff6b6b'>★本期對我最重的一記：我把自己最好的證據丟掉了。</b>我的<b>診斷</b>對（Kalshi 用 YY+MON，-28JAN 確為 2028-01-26；"
     "/markets 對全部 KXFEDDECISION 一律回 volume=None），但<b>結論錯</b>——正確票券存在、流動性充足，<b>而且就是上期那條序列</b>："
     "<b style='color:#2ecc71'>我已自行複核 <code>KXFEDDECISION-27JAN-H25</code>（事件「Fed decision in Jan 2027? — On Jan 27, 2027」）："
     "8 頁、<b>生命週期 7,706 筆</b>（上期 banked 7,696，差 10 筆＝同一市場同日稍晚）；"
     "<b>12/28 n=196、12/29 n=516（與我上期 banked 的數字逐位相符）、12/29 眾數 $0.88</b> ⇒ 指紋無可辯駁。</b>"
     "<b style='color:#f0b72f'>★而它今天剛剛向上突破：12/31 n=157、<b>眾數 $0.88、最後一筆 $0.90 @15:21:52Z</b>（區間 $0.87–0.90），"
     "<b>是約十個交易日以來第一次印出 $0.90、且是向上突破 $0.86–0.90 的帶</b>；"
     "配對的「不變動」市場 -27JAN-H0 眾數由 12/30 的 $0.14 降到 $0.11（n=619）、-H26 $0.01–0.02、-C25 $0.01，四者加總≈1.01 內部自洽。"
     "⇒ <b>這是對 C4／C12 的市場定價直接背書，而它一直就在一個代號之外。</b></b>"
     "<b>已據此改寫 Section 9 預測市場欄與事前宣稱⑤的結算（由「不可裁決」改為「可裁決」）。</b>"},

  {"claim":"<b>B1（我漏掉的事實）</b>：當日唯一排定的經濟數據——美國初領失業金","verdict":"CONFIRMED","note":
     "<b style='color:#ff6b6b'>我漏印了，而且上期是我自己把它列進行事曆的。</b>我已自行複核："
     "<b>初領 188,000 人（週結 12/26，+6,000；前值上修至 182,000；與市場預期一致；續領續降）</b>"
     "（TradingView 13:30:00Z、bloomingbit 13:30:46Z「Match Forecast」、ANI 13:54Z、Bloomberg 14:59:44Z「Muted at 188,000」）。"
     "<b style='color:#2ecc71'>裁決＝<b>非事件、無資訊</b>——但必須寫出來而不是省略，因為「符合預期」本身就是對通膨脈衝敘事的中性背書（勞動市場沒有惡化）。</b>"
     "<b style='color:#f0b72f'>附帶一條與我資安腿互相勾連的細節：Quartz 14:03:44Z「as <b>cyberattacks cloud the data</b>」⇒ 網攻正在污染該數據的採集。</b>"},

  {"claim":"<b>B2（我漏掉的事實）</b>：同一個隔夜窗，川普<b>還</b>簽了禁止中國汽車的法案","verdict":"CONFIRMED","note":
     "<b style='color:#ff6b6b'>我把隔夜當成「一件關稅事件」，其實是<b>兩件貿易政策的包裹</b>。</b>我已自行複核多源："
     "<b>CNBC 12:32:52Z「Trump signs Chinese car ban law」、Guardian 05:15:00Z「banning Chinese car sales in US until at least 2042」、"
     "AP 13:19:00Z「at least 15 years」、華盛頓郵報 15:01:55Z、Forbes 15:20:54Z</b>；範圍及於卡車、巴士與車載軟體。"
     "部分外電直接把兩件事打包（The National 06:13:30Z「Copper surges as Trump imposes 15% tariff <b>and signs Chinese car ban into law</b>」）。"
     "<b style='color:#2ecc71'>這直接抬高我一直在追蹤的 <b>1/4 中國反制風險</b>（今日 REMX 僅 +2.8260% ⇒ 尚未定價），已補進 Regime、行事曆與 Bear/Tail 情境。</b>"
     "<b style='color:#f0b72f'>另補一條同窗地緣：華盛頓郵報 14:59:18Z「Trump notifies Congress of Cuba strikes, says attack was limited and planned」。</b>"},

  {"claim":"<b>鏡頭層工具（lenses.py，已跑）</b>","verdict":"CONFIRMED","note":
     "A 艙紅旗（資料算出、可信）：<b>L4 總經反向兩面紅旗</b>——(1)「DXY 日變動 +0.17%（未明顯走弱）⇒『弱美元推漲』量級/方向對不上，勿當主因」"
     "(2)「10Y 殖利率 +0.119（未降反升）⇒『降息推漲』與現實矛盾，別跳級成降息啟動」。"
     "<b style='color:#2ecc71'>兩面紅旗我都遵守了：本期銅/銀/PGM 的解釋完全沒有掛在美元或降息上，而是關稅與地緣。</b>"
     "心理層：「已漲 +11.0% 才想追多＝可能買在情緒高點」——與我 C7 的更正（已見頂、回撤 40.7%）方向一致。"
     "<b style='color:#aaa'>L3 的「量能僅 20 日均 0%」為工具對 HG=F 取不到 COMEX 量能的產物（非真實訊號），已揭露不採用；L1 標「非白銀、COT 不適用」。</b>"},
 ],
}
json.dump(D, open('/tmp/part_f.json','w'), ensure_ascii=False)
print("part F ok; verdicts =", len(D["adversarial"]["verdicts"]))
