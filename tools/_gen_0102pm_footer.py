# -*- coding: utf-8 -*-
import json
F=[]
F.append("<b style='color:#58c3ff'>■ 本期落地的新規則（㊺–㊽）</b>")
F.append("<b style='color:#ff6b6b'><br><b>㊺</b> 區分<b>端點差型</b>與<b>窗內加總型</b>指標：端點差（OI 變動、期間報酬）受窗起效應污染，必須附雙軸窗起分位與跨窗長符號檢驗；"
 "窗內加總（taker 淨買佔比、成交額）<b>不受窗起效應影響</b>，在端點差作廢時仍可單獨存活。</b>"
 "<b style='color:#aaa'>　（實證：ETH 的 OI 因窗起分位 0.0 ＋ 跨窗長 4 負 3 正 ＋ 跨度對齊後縮小 64% 三度作廢，而同窗 taker 淨 -2.6789%／|值|分位 97.0 完好。）</b>")
F.append("<b style='color:#ff6b6b'><br><b>㊻</b>（規則㊱ 的姊妹條）<b>分位數在有大量並列值的分布上不是分位數</b>。任何「第 N 分位」宣稱必須先印出該分布的<b>並列值比例</b>；"
 "若單一值（通常是 0）佔比 &gt;50%，該分位<b>不得作為擁擠度／極端度的證據</b>，必須改用絕對水位並印出樣本最大/最小值。</b>"
 "<b style='color:#aaa'>　（實證：CLUSDT 近 120 期 funding 有 117 期恰為 0（97.5%）⇒ 任何非零值都報 98 分位；NATGAS 120/120 為零。而 BTC/ETH 零值 0/500 ⇒ 其分位有效。"
 "正確表述：CL 01-02 12:00Z 結算 +0.143731% ＝ 500 期最大值。）</b>")
F.append("<b style='color:#ff6b6b'><br><b>㊼</b> 規則㊲（終端不得為未完成棒）<b>適用於所有跨資產橫斷面，不只籌碼指標</b>。橫斷面一律終止於最後一根<b>完成</b>棒；若必須用進行中棒，須標明其已開時間與量到的漂移。</b>"
 "<b style='color:#aaa'>　（實證：本期橫斷面終端 15Z 那根僅約 10 分鐘，reviewer 量到 CL 漂移 +0.30pp、NATGAS +0.79pp；我對 6-C/6-D 嚴格執行了㊲，卻沒對 Section 2/4 執行。）</b>")
F.append("<b style='color:#ff6b6b'><br><b>㊽</b> 跨假日的「變動了多少」<b>一律以最後一個交易日為基準</b>，假日樣本標為非同級觀測；"
 "且<b>全稱命題（「全部」「零檔」「無一例外」）必須用被宣稱的那個口徑逐筆列印</b>，不得以相鄰口徑代算。</b>"
 "<b style='color:#aaa'>　（實證一：我用 01-01 假日當 Kalshi 基準得「只動 1 美分」，以 12/31 為基準是 +4 美分。實證二：我寫「20 檔全部下跌」，而 XPD 那根的 O→C 是 +0.0732%。）</b>")
F.append("<b style='color:#f0b72f'><br>並把<b>規則㊷ 由「舉證標準」升級為「作業程序」</b>：每期開場就列印 <code>exchangeInfo</code> 的 <code>underlyingType</code> 分類全表（本期 <b>983 檔</b>：COIN 706／EQUITY 224／HK_EQUITY 18／COMMODITY 10／KR_EQUITY 8／PREMARKET 4／FX 4／TW_EQUITY 4／INDEX 3／CN_EQUITY 2），<b>再決定用哪些</b>，"
 "而不是先想要哪些再去找。</b><b style='color:#aaa'>　（它已經咬我三次：原油永續、SOXX 永續、本期的能源股＋公債永續。每次的型態都一樣——我用了一個子集就宣告了全貌。）</b>")
F.append("<br><br><b style='color:#58c3ff'>■ 下期（1/4 政策生效後第一個交易日）必須結算的事前宣稱</b>")
cl=[
 ("①【承接】","資安腿：以 <b>1/4 收盤</b>計，跳空超額 ≥+0.50pp <b>且</b>盤中超額 ≥-0.30pp ＝ 溢價仍在；兩者皆為負 ＝ 確認消退。須同印 HACK、GOOGL 拆解，並<b>先扣除當日全市場 beta</b>。"),
 ("②【承接·門檻已校準】","保險 2×2：「升」＝ 單日 |Δ| ≥ 近 252 日 p90（VIX p90 ＝ 13.5224%、MOVE p90 ＝ 6.40 點）。須同印日內路徑與收盤在區間位置%。<b>★新增：須同報 UVXYUSDT 永續的週末路徑</b>（本期才發現這個活資料）。"),
 ("③④-c【承接·再收緊】","BTC／ETH 籌碼：40 根 1h（ETH 另報 60 根）、OPEN 對齊、完成棒、印隱含價校驗%、OI 以<b>口數</b>為主（名目僅對照）、雙軸窗起分位、規則㊱ 分母檢驗、taker 同報 |值|與帶號分位。"
   "<b>★新增必印項：OI 端點須與價格終端<b>同一時點</b>（本期 ETH 因跨度差 1 小時而虛增 64%）。</b>"),
 ("⑤【承接·判準已修正】","Kalshi：眾數 ≥$0.92／≤$0.80 門檻不下修，<b>且必須同報「日眾數」與「最後一筆」兩條腿並分別裁決</b>（本期兩腿分歧：眾數 $0.91 未達、最後一筆 $0.92 已達）。"
   "<b>★新增：基準日一律用最後一個交易日（規則㊽）；不得事後以 n 過小推翻事前宣稱。</b>"),
 ("⑥【承接】","銅兩條腿四格＋盤中高點與自高點回撤%＋FCX 個股事件成分；腿須先扣除全商品 beta。"),
 ("⑦【承接·本期不可裁決】","白銀三場子橫斷面（XAGUSDT／@SI.1／SLV）：離差 ≥1.5pp 且 COMEX 最強 ＝ 關稅溢價；&lt;0.75pp ＝ 無溢價。1/4 恢復。"),
 ("⑧【承接·對齊 1/11】","REMX 對 XME 超額的<b>期間變化</b> ≥+2.00pp ＝ 新定價（基線 +1.5670pp）；須同印對 SPY／XLB／XME／GDX 四基準（<b>★GDX 本期已確認有永續 GDXUSDT，可加一條 24/7 腿</b>）。"),
 ("⑨【承接·已強化】","半導體機制指紋以 SOXX 單一標的為仲裁者＋最小分離條款（≥+1.0pp 或 ≥2:1）；須同報 SOXXUSDT 永續隔夜路徑與 3x 對隱含籃（本期七組槓桿對在 0.25pp 內一致）。"),
 ("⑩【承接·已知是恆等式】","殖利率的通膨補償分解為必印；實質佔比 &gt;60% 不得寫「通膨被定價」；須註明 T10YIE ≡ DGS10 − DFII10 ⇒ 分解是恆等式不是獨立佐證。<b>★新增：「平行上移」須同時檢查 5s30s</b>（本期 2s10s 平行但 5s30s 趨平 5.2bp）。"),
 ("⑪【承接·清單再擴充】","「商品通膨脈衝」宣稱須附廣度否證量。清單擴充為：農產品（@C.1＋@W.1）＋@NG.1＋XLB＋XME＋<b>能源股（XLEUSDT／XOMUSDT／OXYUSDT）</b>。"
   "<b>★判準：若能源商品漲而能源股也漲 ⇒ 需求無彈性的供給衝擊；若能源商品漲而能源股跌 ⇒ 才是需求破壞。</b>"),
 ("⑫【承接·論證已換】","WTI 多頭擁擠度<b>改以絕對水位</b>（規則㊻）：以 1/4 收盤計，若 CL funding 仍有單期 ≥+0.05% <b>且</b> @CL.1 結算未驗證永續漲幅（差距 &gt;5%）⇒ 投機溢價；@CL.1 認帳（差距 &lt;2%）⇒ 實體供給溢價；之間 ＝ 無資訊。"),
 ("⑬【承接·量測已升級】","避險腿是否遲到：以 1/4 @GC.1／@SI.1 結算計，金自 12/31 結算（3,596.70）漲逾 +1.5% ⇒ 「遲到但出現」；仍為負 ⇒ 本期結論獲第三個獨立觀測支持。"
   "<b>★新增必印項：須同報黃金 OI 與成交額</b>（本期的關鍵是「OI +6.067%／成交 $472.91M 但價格零反應」，沒有這兩個量就只能寫「沒反應」）。"),
 ("⑭【新增】","能源股跳空驗證：XLE／OXY／XOM 永續隱含 1/4 跳空約 <b>+5.5%／+9.3%／+6.0%</b>。若 1/4 現貨實際跳空 &lt; 隱含值的一半 ⇒ 判為「永續在定價現貨不認帳的溢價」；若落在 ±1.5pp 內 ⇒ 鏡像有效性再得一個獨立觀測。"),
 ("⑮【新增】","長端利率週末腿：TMF -1.723%／TBT +1.107% ⇒ 隱含 TLT 約 -0.56%。以 1/4 TLT 實際變動結算：落在 -0.3%～-0.9% ⇒ 薄量槓桿 ETF 永續<b>可作為休市期間的利率方向代理</b>（新增一個常備資料源）；符號相反 ⇒ 判為不可用並退回盲區。"),
]
for a,b in cl: F.append("<b style='color:#ff6b6b'><br><b>%s</b> %s</b>"%(a,b))
F.append("<br><br><b style='color:#ff6b6b'>■ STEP 3.5 對抗式驗證裁決（閘門與結果）</b>")
F.append("<b style='color:#ff6b6b'><br><b>閘門 (a)</b> STEP 3 批次報價中追蹤庫任一 |24h%| ≥5.0 ⇒ <b>【是】</b></b>"
 "<b style='color:#aaa'>（CLUSDT <b>+13.427%</b>、BZUSDT +11.053%、SOXSUSDT +9.143%、KORUUSDT -9.345%、SOXLUSDT -9.153%、ADAUSDT -8.753%、MSTRUSDT -6.611%、ETHUSDT -6.331%、SOLUSDT -5.595%、NATGASUSDT +4.856% ⇒ 遠非邊際案例。"
 "★本期並依規則㊷ 先列印 <code>exchangeInfo</code> 分類全表（983 檔）再答，因而又多抓到 OXY +9.325%／UVXY +10.920%／XOM +6.026%／XLE +5.642% 四檔 ≥5%。）</b>")
F.append("<b style='color:#ff6b6b'><br><b>閘門 (b)</b> 當日有 FOMC／CPI／非農／Fed 官員談話／關稅或地緣突發 ⇒ <b>【是】</b></b>"
 "<b style='color:#aaa'>（先查 Google News RSS 後回答：美以對伊朗大規模空襲（Axios 05:59:21Z）、美軍暫停荷姆茲護航（Reuters 08:22:12Z）、QatarEnergy 關閉 Ras Laffan／Mesaieed（Devdiscourse 08:59:05Z）、"
 "以色列關離岸氣田/停供埃及（Türkiye Today 11:24:38Z）、伊拉克南部全部終端停出口（Crypto Briefing 13:28:31Z 引 Reuters）、IRGC 宣稱打沙烏地 Ras Tanura（Greek City Times 13:30:52Z）。）</b>")
F.append("<b style='color:#2ecc71'><br><b>閘門 (c)</b> 本 session 出現任何進出場/加減碼/賭反彈等持倉動作詞 ⇒ <b>【否】</b></b>")
F.append("<b style='color:#ff6b6b'><br><b>(a)(b) 皆為【是】⇒ 已開獨立 general-purpose subagent 執行對抗式驗證</b></b>"
 "<b style='color:#aaa'>（非主線程三問；已<b>先跑 lenses.py</b> 取機械紅旗當彈藥，並已把本回合 <code>[realtime]</code> 的台北／美東時戳與「1/1 休市、最後交易日 ＝ 12/31、下一交易日 ＝ 1/4、Globex 1/3 18:00 ET 才重開」的盤別事實明寫進其 prompt。）</b>")
F.append("<b style='color:#ff6b6b'><br><b>裁決統計：CONFIRMED ×12／PLAUSIBLE ×2／REFUTED ×5</b>（共 19 條送審的 C1–C17 ＋ reviewer 另行提出的 4 條，逐條見「對抗式驗證」面板）</b>")
F.append("<b style='color:#ff6b6b'><br>★<b>被打掉的五條包含我的頭條後半句（C1「跨資產去槓桿」）、催化歸因（C3）、脈衝敘事（C4）、Kalshi 裁決（C8）、隱波結論（C12）</b>。被打掉的每一條我都<b>獨立重跑驗證過</b>才接受：</b>"
 "<b style='color:#2ecc71'>(1) OI 擴張——自行重跑 18 檔事件窗 1h OI 口數（11 升 7 降）；(2) 能源股——自行列印 exchangeInfo 分類全表 983 檔並實測 XLE/XOM/OXY/CVX/EQT；"
 "(3) funding 零值——自行拉 500 期 fundingRate 數零值（CL 117/120、NATGAS 120/120、BTC 0/500）；(4) DVOL——自行重抓 Deribit hourly 確認 ETH 12/31 真值 67.79–68.47；"
 "(5) Kalshi——自行 cursor 分頁重抓 8,617 筆，確認最新三筆 $0.92 與 12/31 眾數 $0.88；(6) XPD 方向——自行取該根 O/C 確認 +0.0732%；"
 "(7) 荷姆茲關閉的舊聞——自行查得 Middle East Eye 2026-10-17 與 EnergyNow 2026-12-31 14:40:23Z；(8) QatarEnergy 最早印次——自行以 pubDate 排序重抓確認 Devdiscourse 08:59:05Z；"
 "(9) 伊拉克／以色列兩條供給事實——自行多管道查證印次；(10) NG=F 轉倉——自行取 12/24→12/28 跳階與 chartPreviousClose 3.499。</b>")
F.append("<b style='color:#2ecc71'><br>★reviewer 誠實列出它<b>攻擊失敗</b>的條目（非橡皮圖章）：C5（三種攻擊全失敗，並自行算出事件前黃金只動 -0.01%）、C6/C7（逐位重現）、C4 的「非排程流量」部分（自行重算 1,477 根確認為視窗最大值，並自補第 6 日的 x34.62 caveat）、"
 "C17(i)（自行算出永續對自身指數僅 +0.228% ⇒ 基差只佔 0.23/12.92pp，並明言我沒重犯上期的白銀基差錯誤）、C13（主動補四組配對強化我的結論）、C9/C11/C14/C15(b)/C16 根數逐位重現。</b>")
F.append("<b style='color:#f0b72f'><br>★<b>我保留一條對 reviewer 的部分不同意</b>：它說 C16 的「SOXX 1d ST(300,3)」與我上期報過的「Yahoo SOXX 僅 252 根」矛盾、可能是標籤錯誤。"
 "<b>實測本期 Yahoo SOXX（period1/period2 取 1,200 天）回傳 824 根</b>，足以支撐 n=300 ⇒ <b>標籤無誤</b>，上期的 252 根只是取了較短的期間參數。"
 "它的引申建議（此類宣稱須同印根數）我接受並已照做。</b>")
F.append("<br><br><b style='color:#58c3ff'>■ 工具狀態（STEP 3.6／3.7／3.8，每個二擇一、不得留白）</b>")
F.append("<br><b>lenses.py</b>：<b style='color:#2ecc71'>✅ 已跑</b>（BTC-USD／claim-dir down／note 帶本期情境）。A 艙：<b>L1 不適用</b>（非白銀）、<b>L3 無紅旗</b>（close 46,673.15／上影 0.0%／下影 13.0%／vol_vs_20d 0.87）、<b>L4 無紅旗</b>（DXY +0.41%／10Y +0.144）。"
 "心理層示警已採納進 6-C：「已跌 -4.7% 才想追空 ＝ 可能空在半山腰下緣」。"
 "<b style='color:#f0b72f'>　★口徑揭露：L3 的 13.0% 與我自算「已完成 01-01 日 K 下影 13.4%」接近、但與「仍未完成的 01-02 日 K 下影 31.6%」不符 ⇒ 我無法確認它用的是哪一根，<b>由於本期 L3 無紅旗、無任何結論掛在它上面</b>，僅揭露不採用。</b>")
F.append("<br><b>silver_daily.py</b>：<b style='color:#2ecc71'>✅ 已跑</b>（asof 2026-12-31／COT 資料日 2026-12-28）。tilt <b>偏多（低信心）</b>／score <b>+2</b>／fired <b>無</b>（背景燈 GSR_CHEAP_GREEN）；"
 "COT 三尺度分位 <b>96.0（26週）・98.0（52週）・42.9（5年）</b>＋26 週全距 <b>13,423 口</b>＋空單 22,055 口＋空單佔 OI 19.0%＋淨多 11,237（52週分位 0.0）＋200 日均 $62.11＋20 日低 $40.27；金銀比 84.74（5日 -2.53／z250 +1.87）。"
 "<b style='color:#aaa'>　已標明 COT 落後約 10 天、只反映報告日結構、不得宣稱抓即時軋空頂底；工具實驗性、樣本外驗證未完成、不作進場依據。三方分歧已並陳（工具偏多／radar 偏空高信心／我判區間偏空）。</b>")
F.append("<br><b>radar.py</b>：<b style='color:#2ecc71'>✅ 已跑 BTC＋ETH 兩個 <code>--html</code></b>，另加 XAU／XAG／MSTR／SOXX／CL 共 <b>7 個</b>。"
 "<b style='color:#2ecc71'>　★<b>上期對它的「funding 分位一律報 0%」指控本期部分撤回</b>：本期它報 BTC 28%／ETH 50%／CL 98%／MSTR 6%／SOXX 5% ＝ 有鑑別、非地板；XAU/XAG 報 0% 是因為它們的 funding <b>實際就是 0</b>（premiumIndex 獨立確認）。</b>"
 "<b style='color:#ff6b6b'>　★但本期發現它更根本的問題（見規則㊻）：<b>CL 的「98 分位」本身無鑑別力</b>（近 120 期 117 期為零）⇒ <b>TradFi 永續的 funding 分位欄本期全部不採用</b>。"
 "另：它對 XAU／XAG 報的「Hikkake 陷阱(bull)」來自<b>未完成的 01-02 日 K</b>（已完成的 01-01 是 bear）⇒ 該型態訊號作廢。</b>")
F.append("<br><b>vpvr.py</b>：<b style='color:#2ecc71'>✅ 已跑 7 個標的</b>（BTC／ETH／XAU／XAG／MSTR／SOXX 永續／CL）並<b>依規則㉖ 固定 bin 寬並印出＋做 24/33/50/100 四組敏感度</b>。"
 "<b style='color:#f0b72f'>　★本期敏感度掃描改變了三個結論：(1) BTC 180d VAL 在 40,797 與 56,326 之間劇烈不穩 ⇒ <b>改以 90d 為主視窗</b>（其 VAL 四組全部 ＝ 40,797.10）；"
 "(2) MSTR 的 POC 在 60.93–64.38 擺盪 ⇒ <b>上期寫的「POC 60.66 與 1/8 Max Pain 65.00 重合」更是 bin 選擇的產物，本期完全不採用</b>；"
 "(3) SOXX 永續<b>只有 46 根日線</b> ⇒ 180d 與 90d 兩視窗回傳同一組值（四組 bins 逐位相同，已驗證）——<b>這不是 bug 是資料長度不足，波段層與週期層本期無法分離</b>。</b>")
F.append("<br><b>patterns.py</b>：<b style='color:#2ecc71'>✅ 已跑 5 標的</b>，並<b>依規則㊲ 把「已完成棒」與「進行中棒」分開報</b>。"
 "<b style='color:#aaa'>　SOXX（Yahoo 824 根）末根 <code>detect_last()=[]</code>／<code>scan()={}</code>＝<b>合法空集合非報錯</b>，已往前逐根取最近命中（12/30 CDLHIKKAKE +100 等）。</b>")
F.append("<br><b>urpd.py</b>：<b style='color:#2ecc71'>✅ 已跑</b>（BTC 200 週代理，視窗 2023-03-06→2026-12-28；POC <b>65,408.82</b>、VA 55,810.27–117,667.59、below 23%／above 77%）。"
 "<b style='color:#aaa'>　已標明非鏈上真 URPD、below%/above% 是視窗內成交量-時間加權、近 ATH 會機械趨近、不可當「供給在獲利%」。</b>")
F.append("<br><b>options_maxpain.py</b>：<b style='color:#2ecc71'>✅ 已跑</b>（MSTR 3 到期）。CBOE 403 <b>連二十五期</b> ⇒ 自動降級 Yahoo v7、gamma/delta 為 BS 近似。"
 "<b style='color:#ff6b6b'>　★工具以 Yahoo 延遲價 64.10 算「現價距 1/8 Max Pain 65.00 低於 1.4%」——<b>永續現價 59.90 ⇒ 實距 -7.85%，該句連二期不採用</b>。</b>")
F.append("<br><b>strategic_dashboard.py</b>：<b style='color:#2ecc71'>✅ 已跑</b>（Risk-Off <b>63/100</b>、覆蓋 6/6、股市壓力旗標 ON、日內大單邊 66%）。"
 "<b style='color:#ff6b6b'>　★(1) DXY 自報 +1.46% vs 直算 <b>+0.4112%</b> ＝ <b>連十五期同 bug</b>，不採用；(2) FRED 兩條 OAS 序列又 timeout ⇒ 信用燈 N/A（我自行直抓 csv）；(3) 期貨欄本期無可重現值（Globex 休市）⇒ 清空，改以永續隱含跳空替代。</b>"
 "<b style='color:#2ecc71'>　★<b>(4) movers 欄：我連五期的「不採用」是錯的，本期恢復。</b>欄頭明寫「5日%」，我逐筆驗證 SOXS 12/28 收 36.08 → 45.86 ＝ <b>+27.11%</b>（面板 +27.0%）、SQQQ 38.49 → 44.14 ＝ <b>+14.68%</b>（面板 +14.7%）⇒ 逐位相符。"
 "而它報的 <b>SOXL 5 日 -22.64%</b> 正是本期最重要的框架修正：<b>半導體去評價是一條五日趨勢，不是今日的地緣事件</b>。</b>")
F.append("<br><br><b style='color:#58c3ff'>■ 盲區（附試過的 endpoint 與代號）</b>")
F.append("<b style='color:#2ecc71'><br>★<b>本期清掉三個盲區，三個都是「我以為沒有、其實一直都在」</b>（規則㊷ 第三次）：</b>"
 "<br>・<b>能源股</b> ⇒ <code>XLEUSDT</code>（+5.642%／$1.84M）、<code>XOMUSDT</code>（+6.026%／$1.40M）、<code>OXYUSDT</code>（+9.325%／$2.39M）、<code>CVXUSDT</code>、<code>EQTUSDT</code>（皆 TRADING）"
 "<br>・<b>長天期公債</b> ⇒ <code>TMFUSDT</code>（3x，-1.723%／$1.10M）、<code>TBTUSDT</code>（-2x，+1.107%／$0.41M）⇒ 隱含 TLT -0.574%／-0.554%（兩腿差 0.02pp）"
 "<br>・<b>波動率</b> ⇒ <code>UVXYUSDT</code>（1.5x 短期 VIX 期貨，+10.920%／$7.93M）"
 "<b style='color:#aaa'>　（另已確認<b>不存在</b>的代號：TLTUSDT／SLVUSDT／GLDUSDT／SLBUSDT／HALUSDT／USOUSDT ⇒ 此為<b>枚舉後的否定</b>，不是關鍵字搜尋。）</b>")
F.append("<b style='color:#ff6b6b'><br>仍為盲區：</b>"
 "<br>・Polymarket：http=<b>000</b>，<b>連十八期</b>（本期複測 <code>clob.polymarket.com/markets</code>、<code>gamma-api.polymarket.com/events?limit=3</code>）⇒ 機率市場只剩 Kalshi 一源"
 "<br>・CME FedWatch：不可達（本期複測 <code>cmegroup.com/services/fedwatch-tool</code> http=000）"
 "<br>・CoinGlass：回 <b>410「This API endpoint has been retired」</b>（明確答覆、非推論）⇒ 清算熱力圖無源"
 "<br>・Binance 強平明細：<code>fapi/v1/allForceOrders</code> 與 <code>futures/data/liquidationOrders</code> 本期複測<b>皆回 http=404 ＋ HTML 錯誤頁</b>（非 JSON）⇒ 14:05Z 脈衝是否含強平，只能由 OI 口數<b>間接</b>推論"
 "<br>・Farside：403（本期複測 <code>farside.co.uk/bitcoin-etf-flow-all-data/</code>）⇒ ETF 流量兩端未取得（1/1–1/3 本就無申贖）"
 "<br>・LBMA 定盤價／EFP／租賃利率：無穩定免費源 ⇒ 白銀實體腿僅有週級 COT"
 "<br>・SPX GEX：無免費源；Deribit 完整選擇權鏈僅取到 DVOL 指數 ⇒ Call Skew 不報"
 "<br>・<b>DFII10／DFII5 的 12/31 值</b>：FRED 尚未發布（僅到 12/30 的 2.90／2.72）⇒ 實質利率佔比為恆等式推算值"
 "<br>・<b>HY／IG OAS 的 12/31 值</b>：尚未發布（FRED 週末不發布、1/1 假日 ⇒ 下一個發布日 <b>1/4</b>）⇒ 信用判讀全部是事件前資料"
 "<br>・日本／德國／英國／法國／義大利公債：全為假日停滯列（JP10Y 2.791／JP30Y 4.138 停在 12/31 03:25:58 JST）⇒ <b>carry 風向鏢本週前半失明，1/5 才恢復</b>（但利率<b>方向</b>已由 TMF/TBT 補上）"
 "<br>・SOXX 的 <b>4h 框</b>：永續僅 272 根 &lt; 300 ⇒ 已改用 ST(250,3) 並揭露；現貨 Yahoo intraday 未取得"
 "<br>・<b>原油 11:30Z 那根（x8.0、衝全日高 93.22）的催化</b>：<b>未能證實</b>（最接近的具名宣稱晚 116 分鐘）"
 "<br>・<b>14:05Z 全市場脈衝的催化</b>：待查（最接近的是 News18 14:00:51Z 轉述白宮「伊朗一個月內三度試圖在荷姆茲布雷」，但屬二級轉述 ⇒ 不指為催化）"
 "<br>・SPCX 的成分與主題定位：未取得一手發行人說明 ⇒ 驅動標「待查」、不安標籤"
 "<br>・TSLA 1/1–1/2 個股催化：未查到 ⇒ 驅動待查"
 "<br>・CRWV 12/31 -4.1806% 的催化：待查")
F.append("<br><br><b style='color:#58c3ff'>■ 資料健全性</b>")
F.append("<br>schema <b>VALID</b>（<code>tools/report_schema.py</code> 0 errors）＋Gate E 工件新鮮度<b>通過</b>（<code>signals/.last_run/</code> 的 radar／silver／urpd／options 四件皆為台北 2027-01-02）＋<b>零簡體</b>（全文掃描 0 命中）"
 "＋Calendar 星期已用 <code>date -j</code> 逐日核對（1/2 六・1/3 日・1/4 一・1/5 二・1/6 三・1/8 五・1/10 日・1/11 一・1/15 五・1/27 三 ＝ <b>10 個日期全部相符</b>）。"
 "<b style='color:#aaa'><br>★工具發現（沿用並再次驗證）：Yahoo 的 <code>range=</code> 形式與 <code>getcrumb</code> 本機全場 429，但 <code>period1=</code>／<code>period2=</code> 形式完全暢通且免 crumb。"
 "Kalshi 欄位名為 <code>yes_price_dollars</code>（字串美元）。<code>openInterestHist</code> 的 <code>period=5m</code> 帶 <code>limit=500</code> 實測回 500 筆（涵蓋約 41.7 小時），<b>預設只回 12 筆</b>（規則㉘ 再次實證）。"
 "<br>★本期口徑自我揭露：Section 2／4 的橫斷面終端為 <b>15Z 這根未完成棒</b>（快照時約 10 分鐘）⇒ 已寫成規則㊼，下期起橫斷面一律終止於完成棒。</b>")
F.append("<br><br><b style='color:#ff6b6b'>■ 關鍵</b>")
F.append("<br><b>1/3（日）18:00 ET ＝ 1/4（一）07:00 台北</b> CME Globex 重開 ＝ 驗證永續隱含跳空（<b>@CL.1 +12.922%／@BZ.1 +10.450%</b>，基差僅佔 0.23pp）"
 "<br>→ <b>1/4（一）＝ 四件事疊加日</b>：①伊朗升級三個日曆日份的消息壓縮到一天 ②1/1 晶片出口管制法已成為法律 ③五角大廈中國磁鐵禁令 ④<b>FRED 發布 12/31 的 HY／IG OAS ＝ 第一個能對伊朗升級發言的信用觀測</b>（IG 由 0.96 走闊 ≥3bp ＝ Bear→Tail 分界）；<b>15 條事前宣稱結算</b>"
 "<br>　<b style='color:#aaa'>★亞洲先開：台北 08:00 韓股／09:00 台股 ⇒ EWY -2.481%／TSM -2.495% 的隱含跳空會先被亞洲盤驗證或否證</b>"
 "<br>→ <b>1/5（二）</b>ISM ＋ <b>日本開市</b>（carry 風向鏢恢復視力；JP10Y 破 3.00% 距今 20.9bp）→ 1/6（三）ADP（待一手確認）→ <b>1/8（五）</b>非農 ＋ MSTR 到期（Max Pain 65.00，距現價 -7.85%）"
 "<br>→ <b>1/10（日）</b>中國稀土第一個實測日（反應落 1/11）→ <b>1/27（三）</b>FOMC（Kalshi 最後一筆 $0.92、門檻已達）"
 "<br>→ 持續監測：<b>Ras Laffan／伊拉克南部終端／以色列離岸氣田是否復產</b>（復航即殺多，而 CL 01-02 12Z 結算 funding ＝ 500 期最大值 +0.143731%）、"
 "<b>能源股是否跟著商品一起回吐</b>（若商品漲而能源股轉跌 ＝ 敘事由「供給衝擊」轉向「需求破壞」）、<b>HY 3.56 是否續走闊且 IG 0.96 是否開始動</b>")
json.dump({"footer":"".join(F)},open('/tmp/footer_part.json','w'),ensure_ascii=False)
print('footer len',len("".join(F)))
