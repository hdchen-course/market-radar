# -*- coding: utf-8 -*-
import json
D={}
D['s7_banks']={"rows":[
 {"src":"<b style='color:#ff6b6b'>★本期頭條的一手印次時序（多管道，帶秒優先；依規則㊸ 秒數 <code>:00</code> 者不作時序錨點）</b>",
  "view":"<b>01-01 23:08:21Z</b> Axios「Israeli officials believe Iran's supreme leader killed in strike」→ <b>01-02 03:5x–04:0xZ</b> KATV／KRCR／13WHAM「TIMELINE: Key moments in the Iran war as US and Israel resume strikes」→ <b>05:59:21Z</b> Axios「U.S. and Israel launch major strikes against Iran」→ <b>08:22:12Z</b> Reuters「US military suspends Hormuz transit support for shipping companies, <b>Bloomberg News reports</b>」→ <b>09:12:43Z</b> The New Arab「Iran bans oil tankers from Gulf ports, threatens strikes」→ <b>09:17:22Z</b> The Economic Times「QatarEnergy suspends all port operations（Ras Laffan &amp; Mesaieed）」→ <b>10:03:22Z</b> AFP「Middle East war reignites with major US, Israeli strikes, Iran retaliation」→ <b>11:57:57Z</b> Al Jazeera「Alerts issued as Iran attacks Gulf nations」→ <b>13:32:28Z</b> News18「Iran FM Araghchi: Strait Of Hormuz Now Closed」→ <b>14:09:02Z</b> Jerusalem Post「IRGC says it struck Saudi, UAE oil sites in 'initial response'」→ <b>14:44:54Z</b> Reuters「Trump restarts Iran war with massive strikes, says leader may have been killed」",
  "impact":"<b style='color:#f0b72f'>★<b>價格與新聞的相對位置（本期三次量測）</b>：①NATGAS 第一段 08:50–08:55Z <b>早於</b> Ras Laffan 最早印次 09:17:22Z 約 22–27 分鐘；②NATGAS 最大段 09:55–10:05Z <b>晚於</b>該印次 38–48 分鐘；③CL 最大段 11:30Z <b>早於</b> Al Jazeera 11:57:57Z 約 <b>28 分鐘</b>。</b><b style='color:#2ecc71'><br>⇒ <b>價格再次領先可取得的確認印次</b>（與上期「領先 77 分鐘」同型）。因此所有催化歸因本期一律降級為 <b>PLAUSIBLE</b>，除非我能取得更早的 wire。<b>我無法排除存在我抓不到的更早 wire push（Bloomberg terminal／Reuters wire 原始推送不在公開 RSS 上）。</b></b>"},
 {"src":"<b>Citi</b>（EnergyNow 07:36:08Z 轉述）","view":"「Citi Raises Brent Forecast for 2026; Sees <b>$150 Oil if Hormuz Disruption Persists</b>」","impact":"<b style='color:#f0b72f'>★<b>條件式，不是點預測</b>——條件是「中斷<b>持續</b>」。目前 Brent 永續 99.77 ⇒ 到 $150 需再 +50%。<b>依賣方偏誤鐵則：這是轉述、非一手研究報告，且為事件發生當日發布（不是事前），不可當共識引用。</b></b>"},
 {"src":"<b>Reuters</b>（12:22:35Z）／<b>CNBC</b>（10:28:23Z）／<b>The National</b>（12:36:46Z）","view":"「Oil price seen surging towards <b>$100</b> after US attacks on Iran」／「Oil prices could top $100 again, analysts say」／「Oil could see a 'shock rally' towards $100 per barrel」","impact":"<b style='color:#2ecc71'>★<b>這三則的預測已經被市場超前</b>：Brent 永續在最早那則（10:28:23Z）發布時已是 98.5x，到 14Z 已 99.83 ⇒ <b>媒體的「towards $100」是在描述已發生的事，不是預告</b>。<b>同一類錯誤的反面教材：若把它們寫成「分析師預期推升油價」就是把結果當原因。</b></b>"},
 {"src":"<b>Politico</b>（00:57:00Z，秒 :00 ⇒ 不作錨點）","view":"「Oil prices set to rise on renewed Iran strikes, analysts say」","impact":"<b style='color:#aaa'>時間上最早的一批「油要漲」評論，但 CLUSDT 在 01-01 17Z 就已先行 +1.3%（量能 x20）⇒ 評論落後價格約 8 小時。</b>"},
 {"src":"<b>ABC News</b>（11:39:51Z）／<b>조선일보</b>（08:02:24Z）","view":"「Philippines declares national energy emergency as Asia risks energy crisis amid Iran war」／韓國政府考慮重啟汽油價格上限","impact":"<b style='color:#f0b72f'>★<b>政策反應已經開始</b>（非市場評論而是政府行動）——亞洲是波灣原油／LNG 的最大買方，<b>菲律賓宣布國家能源緊急狀態、韓國研議油價上限</b> ⇒ 這是「實體衝擊已傳導到進口國財政」的第一個硬證據，比任何券商目標價都重要。</b>"},
 {"src":"<b>NYT</b>（05:00:05Z）","view":"「Iran Has Upended How Oil Is Shipped With Attacks on Tankers」","impact":"<b style='color:#aaa'>結構性背景（航運路徑被改變），非當日催化。與 12/31 起「攻擊個別油輪」的前史連續。</b>"},
 {"src":"<b>White House</b>（News18 14:00:51Z 轉述）","view":"「Iran Tried To Plant Mines In Strait Of Hormuz <b>Three Times In A Month</b>, Claims White House」","impact":"<b style='color:#f0b72f'>★時間上最接近 <b>14:05Z 全市場脈衝</b>的一則（早 4 分鐘），但①這是<b>轉述</b>不是一手②秒數可用但來源是二級媒體 ⇒ <b>我不把它指為 14:05Z 的催化</b>，該脈衝的催化<b>列為待查</b>（見 Section 2 短期列：確定的是它的「形狀」不是它的「原因」）。</b>"},
 {"src":"<b>期權結構（本期可得的部分）</b>","view":"<b>Deribit DVOL</b>：BTC 62.72（01-02 15Z；14Z 高 63.06）、ETH 67.55（14Z 高 68.02），相對 12/31 20–23Z 的 60.05–60.52 為<b>上升約 +2.2 點</b>｜<b>VIX 期限結構（12/31 凍結）</b>：VIX 17.69／VXN 23.60／MOVE <b>100.29</b>｜<b>MSTR PCR</b>：OI 0.71／Vol 0.56（跨 3 到期合算）、Gamma 近似<b>負 γ</b>（放大波動）、γ 牆 call 70.00／put 60.00","impact":"<b style='color:#f0b72f'>★<b>保險的定價分裂</b>：利率波動（MOVE +11.65 點、收在日內區間 <b>99.8%</b> 位置）是<b>系統性</b>的；股票波動（VIX +5.17% 但收在區間 <b>15.6%</b> 位置、日高 19.47 被賣掉）是<b>當天買當天被賣掉</b>；加密隱波（DVOL +2.2 點）本期<b>確實在加價</b>。三者不同調 ⇒ <b>市場在對「利率」買保險，不是對「股票」買保險</b>。</b><b style='color:#aaa'><br>★盲區：SPX GEX 無免費源；Deribit 完整選擇權鏈僅取到 DVOL 指數 ⇒ Call Skew 不報；CBOE 主源 403 <b>連二十五期</b> ⇒ MSTR 鏈改用 Yahoo v7、gamma/delta 為 BS 自算近似、γ 符號繫於做市商持倉假設，<b>只當量級參考</b>。</b>"},
]}

D['s8_calendar']={"events":[
 {"date":"1/2（六）今日–1/3（日）","event":"<b style='color:#ff6b6b'>週末。美股／美債／COMEX／CME Globex 全休市。<b>伊朗戰事在此期間持續演進而沒有任何實體場子出口</b>——唯一的價格出口是幣安永續（CL $915.85M／1,606,255 筆，是 SPY 永續的 11.6 倍）。</b><b style='color:#f0b72f'>　★<b>上期把「1/2 FRED 發布 12/31 OAS」列為關鍵是錯的</b>：FRED 週末不發布，12/31 的 HY／IG OAS 要等 <b>1/4</b>。</b>"},
 {"date":"1/3（日）18:00 美東 ＝ 1/4（一）07:00 台北","event":"<b style='color:#f0b72f'><b>CME Globex 重開</b>（EST ＝ UTC-5、台北 ＝ UTC+8 ⇒ 差 13 小時）。<b>本期它的重要性比上期更高</b>：要驗證的是 <code>@CL.1</code> 會不會認帳永續隱含的 <b>+12.922%</b> 跳空（對 12/31 結算 80.87），以及 <code>@BZ.1</code> 的 +10.450%。<b>基差已量化：perp mark 91.15 vs index 91.04 ＝ 溢價僅 0.12%；10 個資費期 × 0.013% ≈ 0.13pp ⇒ 基差只能解釋 12.922pp 的 1.0%。</b></b>"},
 {"date":"1/4（一）","event":"<b style='color:#ff6b6b'><b>★政策生效後第一個交易日，單日吸收四件事</b>：①伊朗升級的三個日曆日份消息 ②1/1 晶片出口管制法已成為法律 ③五角大廈中國磁鐵禁令 ④<b>FRED 發布 12/31 的 HY／IG OAS ＝ 第一個能對伊朗升級發言的信用觀測</b>（IG 由 0.96 走闊 ≥3bp ＝ Bear→Tail 分界）。<b>上期 13 條事前宣稱中的 12 條以本日收盤結算</b>（⑧對齊 1/11）。</b><b style='color:#aaa'><br>★亞洲先開：台北 08:00 韓股／09:00 台股 ⇒ EWY -2.481%／TSM -2.495% 的隱含跳空會先被亞洲盤驗證。</b>"},
 {"date":"1/5（二）","event":"ISM 製造業 PMI（美東 10:00 ＝ 台北 23:00，冬令）。<b style='color:#f0b72f'>★<b>同日日本市場新年後首度開市</b>——JGB 連四個交易日無印次（JP10Y 2.791／JP30Y 4.138 停在 12/31 03:25:58 JST）⇒ <b>carry 風向鏢本週前半失明，1/5 才恢復視力</b>（門檻：JP10Y 破 3.00%，距今 20.9bp）。</b>"},
 {"date":"1/6（三）","event":"ADP 民間就業（<b style='color:#aaa'>時間待一手確認</b>）。"},
 {"date":"1/8（五）","event":"<b>非農就業</b>（美東 08:30 ＝ 台北 21:30，冬令）＋ <b>MSTR 選擇權到期</b>（最近到期 Max Pain <b>65.00</b>，距現價 59.90 為 <b>-7.85%</b>；<b style='color:#aaa'>★工具以 Yahoo 延遲價 64.10 算出的「低於 1.4%」本期不採用</b>）。"},
 {"date":"1/10（日）","event":"中國稀土管制第一個實測日（反應落在 1/11 一）。事前宣稱⑧（REMX 對 XME 超額的期間變化 ≥+2.00pp，基線 +1.5670pp）對齊 1/11。"},
 {"date":"1/11（一）","event":"事前宣稱⑧結算日（REMX 四基準：SPY／XLB／XME／GDX）。"},
 {"date":"1/15（五）","event":"<b style='color:#aaa'>月中選擇權到期週（MSTR 1/15 到期亦在 options 工具的 3 個到期內）。</b>"},
 {"date":"1/27（三）","event":"<b>FOMC 利率決議</b>（美東 14:00 ＝ 台北 1/28 03:00，冬令）。Kalshi <code>KXFEDDECISION-27JAN-H25</code> 眾數 <b>$0.91</b>（依 $0.92 門檻仍判無資訊）。"},
],
"ranking":"<b style='color:#ff6b6b'>關鍵排名：①1/4（一）＝ 四件事疊加日＋12 條宣稱結算＋第一個能對伊朗發言的信用觀測 ②荷姆茲／Ras Laffan 是否復航（油 funding 98 分位 ⇒ 復航即殺多）③1/5 日本開市（carry 風向鏢復明）④1/8 非農 ⑤1/27 FOMC</b><b style='color:#aaa'>　★Calendar 星期已用 <code>date -j</code> 逐日核對：1/2 六・1/3 日・1/4 一・1/5 二・1/6 三・1/8 五・1/10 日・1/11 一・1/15 五・1/27 三 ＝ <b>10 個日期全部相符</b>。</b>"}

D['s9_scenarios']={
 "prediction_market":[
  {"item":"Kalshi <code>KXFEDDECISION-27JAN-H25</code>（1/27 升息 25bp）","prob":"眾數 <b>$0.91</b>（1/2，n=192）／$0.90（1/1，n=750）","note":"<b style='color:#f0b72f'>連五個交易日上行 $0.87→0.88→0.90→0.91→0.91，<b>但仍 &lt; 事前寫死的 $0.92 門檻 ⇒ 依判準「無資訊」，門檻不下修</b>。</b><b style='color:#ff6b6b'><br>★<b>小時級路徑（上期新增的必印項）顯示：史上最大一次地緣升級，只把 1 月升息押注動了約 1 美分</b>——00Z $0.91 → 全日 $0.90–0.91（含 08:22Z 撤護航、09:17Z Ras Laffan、11:30Z 油衝 93.22、13:32Z 海峽關閉）→ 14Z 才出現 $0.92 且 <b>n 僅 13</b>。最後一筆 $0.91 @14:59:43.768253Z。</b><b style='color:#aaa'><br>規則㉗分頁檢驗通過：H25 共 <b>8,614 筆</b>（9 頁），最舊一筆 2026-11-21T01:39:45.431925Z（帶微秒、≥00:00Z）。1/2 的 n=192 ≥100 ⇒ 可用，但<b>不與 n=750 並列為同級觀測</b>。</b>"},
  {"item":"Kalshi <code>-27JAN-H0</code>（1/27 維持不變）","prob":"眾數 <b>$0.08</b>（1/2，n=651）；最後一筆 <b>$0.07</b> @15:02:14.965239Z","note":"<b style='color:#2ecc71'>三腿自洽：H25 $0.91 ＋ H0 $0.08 ＋ H26 $0.02 ＝ <b>$1.01</b>（溢價 1 美分 ＝ 正常買賣價差 overround）。H0 眾數同期 $0.14→$0.11→$0.09→$0.08</b><b style='color:#ff6b6b'><br>★<b>但這 651 筆裡有 555 筆（85.3%）集中在 11Z 單一小時、其中 554 筆同價 $0.08</b> ⇒ 那是<b>單一大戶的一筆分拆成交，不是廣泛重定價</b>。依我自己的規則，這種成交不得與分散在多小時的樣本等量齊觀。</b>"},
  {"item":"Kalshi <code>-27JAN-H26</code>（升息 &gt;25bp）","prob":"眾數 <b>$0.02</b>（1/2，n=83）","note":"<b style='color:#aaa'>尾部定價；14Z 與 15Z 各 30／29 筆、眾數皆 $0.02 ⇒ 事件後<b>略有買盤但仍在 1–2 美分</b>。市場沒有在定價「油價衝擊逼 Fed 加碼升息」。</b>"},
  {"item":"Polymarket","prob":"<b style='color:#aaa'>無源</b>","note":"<b style='color:#aaa'>http=<b>000</b>，<b>連十八期</b>（本期複測 <code>clob.polymarket.com/markets</code>、<code>gamma-api.polymarket.com/events</code> 皆 000）⇒ 機率市場只剩 Kalshi 一源。</b>"},
  {"item":"CME FedWatch","prob":"<b style='color:#aaa'>不可達</b>","note":"<b style='color:#aaa'>本期複測 <code>cmegroup.com/services/fedwatch-tool</code> http=000。<b>依鐵則：未實際抓到的機率數字不得自己編一個當事實引用。</b></b>"},
 ],
 "base":{"prob":"38%","desc":"<b>「油維持溢價、1/4 股市低開消化、金銀續不參與」</b>：@CL.1 1/4 認帳永續的大部分漲幅（扣掉 0.13pp 基差後約 +12.8%），美股依鏡像低開（SPY -1.30%／QQQ -1.91%／SOXX -2.95%／EWY -2.48%／MSTR -6.55%／NVDA -3.16%），黃金仍未出現避險溢價（事前宣稱⑬判「第二個獨立觀測支持」）。<b style='color:#aaa'>觸發條件：荷姆茲維持「宣告關閉但未全面軍事封鎖」的現狀，Ras Laffan 維持停擺但無新增設施被擊中。</b>"},
 "bull":{"prob":"17%","desc":"<b>「停火／復航 ⇒ 油殺多、股回補」</b>：出現停火、談判或 Ras Laffan／波灣港口復航的一手印次。<b style='color:#ff6b6b'><br>★<b>這個情境裡最危險的不是股票而是油</b>：CLUSDT funding +0.012981% ＝ 近 120 期 <b>98 分位</b>（上期 99 分位），OI 2,324,364 口 ⇒ <b>多頭極度擁擠，降溫時的殺多幅度會與上漲幅度相稱</b>。VPVR 下方第一個結構是 HVN 88.62，再下是 POC 83.83。</b><b style='color:#aaa'><br>股票側：SOXX 站回 POC 區間 134.60–138.91、BTC 站回 90d POC 47,094–47,724。</b>"},
 "bear":{"prob":"30%","desc":"<b>「1/4 四件事疊加 ＋ 伊朗續升級」</b>：晶片出口管制法＋磁鐵禁令＋地緣三日份消息＋12/31 OAS 發布壓在單一交易日。SOXX 跌破 VAL <b>127.91</b>（四組 bins 完全穩健）→ LVN 120.71；BTC 跌破 46,375.30 → 90d VAL 40,797.10；MSTR 跌破 VAL 51.74。油續漲但<b>股債雙殺</b>（成本推升而非需求拉動）。<b style='color:#f0b72f'><br>★<b>本情境的客觀觸發線</b>：HY OAS 自 3.56 續走闊 <b>且</b> IG 自 0.96 開始動（≥3bp）⇒ 升級為 Tail。而 <b>1/4 之前這條線完全無法觀測</b>。</b>"},
 "tail":{"prob":"15%","desc":"<b>「荷姆茲全面軍事封鎖／波灣出口設施遭持續打擊 ⇒ HY+IG 齊飆」</b>：<b style='color:#ff6b6b'>★<b>上期這一格是 12%、而它的前三步已在 12 小時內全部發生</b>（宣告關閉＋禁油輪＋撤護航＋Ras Laffan 關閉＋Ras Tanura 宣稱被打）⇒ 本期上調至 <b>15%</b>，且「再升級」的定義已必須更嚴格：<b>從「宣告」變成「實質軍事封鎖」或「出口設施持續無法運作逾一週」</b>。</b>觸發後：Brent 突破 $100→Citi 的 $150 條件式路徑；通膨補償（T5YIE 2.22／T10YIE 2.20）跳升；<b>IG OAS 由 0.96 開始走闊 ＝ 壓力由高收益外溢成系統性</b>；此時<b>金與加密會從「承接」變成「被拖下水」</b>——而 14:05Z 那根脈衝已經預演了一次（連黃金白金都被賣、BTC/ETH/XAU 口數同步下降）。<b style='color:#aaa'><br>反向風險：油多頭 98 分位擁擠 ⇒ 即使在 Tail 情境，油的路徑也會是高波動而非單邊。</b>"}
}

D['dashboard']={
 "summary":"Risk-Off <b>63/100</b>（🔴 Risk-Off（手收起來／偏防守））｜日內大單邊 <b>66%</b>（🚀 大單邊行情（順勢但必掛保本＋開盤後確認））｜覆蓋 <b>100%</b>｜股市壓力旗標 <b>ON</b>",
 "generated":"2027-01-02 23:21（台北）",
 "riskoff":{"score":"63","label":"🔴 Risk-Off（手收起來/偏防守）","stress":True,"data_bad":False},
 "intraday":{"single":"66","chop":"34","label":"🚀 大單邊行情（順勢但必掛保本+開盤後確認）"},
 "breadth":{"text":"📉 全面下殺（股票類永續零檔上漲，只有反向與能源漲）","up":0,"dn":24,"nn":0},
 "risk_rows":[
  {"lbl":"美元 DXY","val":"107.44","chg":"+0.4112%（直算）"},
  {"lbl":"10Y 殖利率","val":"5.20%","chg":"+14.4bp"},
  {"lbl":"2Y / 5Y / 30Y","val":"4.983% / 5.031% / 5.581%","chg":"+14.4 / +16.1 / +10.9bp"},
  {"lbl":"★MOVE 利率波動","val":"100.29","chg":"+13.14%（+11.65 點·破 100）"},
  {"lbl":"納指恐慌 VXN","val":"23.60","chg":"+2.39%（日高 25.13）"},
  {"lbl":"標普恐慌 VIX","val":"17.69","chg":"+5.17%（收在日內區間 15.6%）"},
  {"lbl":"BTC 隱波 DVOL","val":"62.72","chg":"+2.2 點（vs 12/31 20–23Z 的 60.05–60.52）"},
  {"lbl":"加密 F&amp;G","val":"12","chg":"Extreme Fear（印次 00:00Z ＝ 早於全部升級）"},
 ],
 "trend_rows":[
  {"lbl":"ES／NQ 期貨","val":"<b style='color:#aaa'>無源</b>","chg":"CME Globex 休市至 1/4 07:00 台北；dashboard 期貨欄本期未提供可重現值 ⇒ 清空"},
  {"lbl":"★SPY／QQQ／SOXX 隱含 1/4 跳空（永續 vs 12/31 收盤）","val":"-1.299% / -1.909% / -2.948%","chg":"三路互驗（SOXL/SOXS/SOXX 離差 ≤0.07pp）⇒ 應當真"},
  {"lbl":"★WTI／Brent／天然氣 隱含 1/4 跳空","val":"+12.922% / +10.450% / +4.388%","chg":"基差僅能解釋 0.13pp（perp 溢價 0.12% ＋ 10 期資費）"},
 ],
 "etf":[
  {"lbl":"TQQQ / SQQQ","val":"🟢 單邊動能（順勢·必掛保本·開盤後確認才進）"},
  {"lbl":"SOXL / SOXS","val":"🟢 單邊動能（順勢·必掛保本·開盤後確認才進）"},
  {"lbl":"NVDL / NVD","val":"🟢 單邊動能（順勢·必掛保本·開盤後確認才進）"},
  {"lbl":"SKUU / SKDD","val":"🟢 單邊動能（順勢·必掛保本·開盤後確認才進）"},
  {"lbl":"MSTU / MSTZ","val":"🔴 風險極高，空手觀望"},
 ],
 "lights":[
  {"lbl":"信用燈","val":"<b style='color:#aaa'>N/A</b>——dashboard 的 FRED 兩條 OAS 序列<b>又 timeout</b>；我已自行直抓 csv 取得 HY <b>3.56</b>／IG <b>0.96</b>，<b>但兩者 as-of 12/30 ＝ 事件之前，12/31 值要等 1/4</b>"},
  {"lbl":"股市壓力旗標","val":"<b>ON</b>"},
  {"lbl":"覆蓋率","val":"6/6（100%）"},
 ],
 "binance":[
  {"lbl":"CL (WTI)","val":"91.32","chg":"+13.427%"},
  {"lbl":"BZ (Brent)","val":"99.77","chg":"+11.053%"},
  {"lbl":"NATGAS","val":"2.807","chg":"+4.856%"},
  {"lbl":"BTC","val":"46,677.20","chg":"-4.605%"},
  {"lbl":"ETH","val":"1,504.99","chg":"-6.331%"},
  {"lbl":"XAU","val":"3,560.96","chg":"-0.636%"},
  {"lbl":"XAG","val":"41.96","chg":"-0.944%"},
  {"lbl":"COPPER","val":"5.974","chg":"-0.814%"},
 ],
 "movers_up":[
  {"sym":"SOXS","chg":"+27.0%","price":"45.83"},{"sym":"CYPH","chg":"+24.9%","price":"17.384"},
  {"sym":"ANDD","chg":"+20.8%","price":"4.309"},{"sym":"SKDD","chg":"+20.0%","price":"9.105"},
  {"sym":"UVXY","chg":"+18.4%","price":"18.54"},{"sym":"BWET","chg":"+17.0%","price":"892.77"},
  {"sym":"DAMD","chg":"+15.5%","price":"8.476"},{"sym":"SQQQ","chg":"+14.7%","price":"44.14"},
  {"sym":"TZA","chg":"+11.9%","price":"57.16"},
 ],
 "movers_dn":[],
 "movers24_up":[],
 "movers24_dn":[],
 "fed":[{"lbl":"Kalshi 1/27 升息 25bp","val":"眾數 $0.91（n=192）"},{"lbl":"Kalshi 1/27 不變","val":"眾數 $0.08（n=651）"},{"lbl":"CME FedWatch","val":"不可達（http=000）"}],
 "credit":[{"lbl":"HY OAS","val":"3.56%（as-of 12/30）"},{"lbl":"IG OAS","val":"0.96%（as-of 12/30，連六個觀測不動）"},{"lbl":"HYG / JNK（12/31）","val":"75.58（-0.6572%）／90.47（-0.6588%）"}],
 "signal_strip":"<b style='color:#ff6b6b'>★本期 dashboard 的三件事，兩件是我自己的錯、一件是工具的</b>：<b style='color:#ff6b6b'>(1)</b> DXY 自報 <b>+1.46%</b> vs 直算 <b>+0.4112%</b>（12/31 107.44 / 12/30 107.00）＝ <b>連十五期同 bug</b>，不採用。<b style='color:#2ecc71'>(2) <b>movers 欄我錯了五期</b></b>——欄頭明寫「<b>5日%</b>」，我逐筆驗證 SOXS 12/28 收 36.08 → 45.86 ＝ <b>+27.11%</b>（面板 +27.0%）、SQQQ 38.49 → 44.14 ＝ <b>+14.68%</b>（面板 +14.7%）⇒ <b>逐位相符、面板一直是對的，是我拿錯窗去比</b>。本期恢復採用，且它報的 <b>SOXL 5 日 -22.64%</b> 正是本期最重要的框架修正（半導體去評價是五日趨勢、不是今日地緣事件）。<b style='color:#f0b72f'>(3)</b> 期貨欄本期無可重現值（Globex 休市）⇒ 清空，改以永續隱含跳空替代並標明口徑。"
}
# 3.8 子工具標記（Gate D2）
D['_markers']="<!--3.8:MSTR:opt--><!--3.8:BTC:urpd-->"
json.dump(D,open('/tmp/part4.json','w'),ensure_ascii=False)
print('part4 ok',list(D.keys()))
