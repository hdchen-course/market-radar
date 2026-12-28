# -*- coding: utf-8 -*-
import json
T=json.load(open('/tmp/tool_html.json'))
D={}
D["s7_banks"]={"rows":[
 {"src":"<b>Kalshi（機率市場，非投行）</b>｜KXFEDDECISION-27JAN-H25，取樣至 2026-12-28 15:00Z",
  "view":("<b>票面意義已驗證（不憑假設）</b>：API 的 title ＝「Will the Federal Reserve <b>Hike</b> rates by <b>25bps</b> at their <b>January 2027</b> meeting?」、yes_sub_title ＝「Hike 25bps」、close_time ＝ 2027-01-27T18:59:00Z ⇒ <b>H25 ＝ 升息 25bp</b>。"
   "<br><b>日線收盤序列</b>：12/24 <b>0.88</b>／12/25 <b>0.88</b>／12/26 <b>0.89</b>／12/27 <b>0.88</b>／12/28（進行中）<b>0.88、均價 0.8900</b>。"
   "<b style='color:#f0b72f'>對抗驗證以小時 K 獨立重現：12/27 16:00Z→12/28 15:00Z 每一根收盤都落在 0.88–0.90，無趨勢。</b>"),
  "impact":("<b style='color:#ff6b6b'>★本期最乾淨的一個事實：在一個全面 risk-off 的日子，唯一能直接讀 Fed 的市場「一格都沒動」——它穿過了古巴空襲、穿過了法案落地、穿過了創紀錄的貿易逆差。</b>"
   "<br><b>我端另取得 OI 與成交量：OI 12/27 1,228,349 → 12/28 <b>1,380,264（+12.4%）</b>、成交量 <b>176,611</b>（12/25 以來最大）。</b>"
   "<b style='color:#ff6b6b'>★但必須揭露：對抗驗證端在 markets／trades／candlesticks 三個端點上 open_interest 與 volume 全回 null，無法重現這兩個數字（同來源兩端結果不同，本系列第四次）⇒ 依鐵則記為「未能重現」而非「錯」。</b>"
   "<br><b style='color:#f0b72f'>對抗驗證替我跑了一個我沒跑的內部一致性檢查（它支持我）：ΔOI +151,915 對成交量 176,611 ＝ 86% 的成交量在創造新倉，正是「同一價位的新部位」會預測的指紋。</b>"
   "<b>※ 條件：這仍建立在我端那組無法被第二端重現的 OI 資料上。</b>"
   "<br><b>※ 另一個 caveat：12/28 的日線 K 尚未完成（美東才 10:30），其量能 176,611 是半日值對照 12/27 的全日 46,817 ⇒ 低估而非高估。</b>")},
 {"src":"<b>Reuters</b>｜12/28 13:06:53 GMT",
  "view":"「Stocks dip on <b>chip worries</b>; US attack on Cuba <b>boosts dollar</b>」；另 14:55:54「Wall St opens lower as <b>China chips bill, Cuba strikes</b> weigh」、11:26:48「Wall St set for lower open as <b>China AI chip bill, Cuba strikes</b> rattle investors」",
  "impact":"<b style='color:#f0b72f'>★Reuters 從第一則起就用「兩個驅動」描述今天，而我原稿把報告建在一個上面。它的框架與我修正後的資料一致：古巴走匯率、法案走股票。</b>"},
 {"src":"<b>Bloomberg</b>｜12/28 11:26:57／13:00:22／14:01:01 GMT",
  "view":"11:26:57「US Strike on Cuba Sends Dollar Higher, Equity Futures Lower」；13:00:22「Cuba Strike and AI Chip Curbs Send <b>Emerging-Market</b> Stocks Lower」；14:01:01「US Merchandise-Trade Deficit <b>Unexpectedly Widens to Record</b>」",
  "impact":"<b style='color:#ff6b6b'>三則裡有兩則點到我原稿漏掉的通道（EM）與我原稿漏掉的數據（貿易逆差）。</b>"},
 {"src":"<b>FXEmpire</b>｜12/28 12:06:00／14:11:04 GMT",
  "view":"14:11:04「Henry Hub Drops 8% as <b>Warm January Forecast</b> Hits Gas Outlook」；12:06:00「Natural Gas Forecast: $2.700 in Focus After <b>February Futures</b> Break Below $2.988」",
  "impact":"<b>同時解決了兩件事：天然氣的驅動（暖冬預報）與我的合約判定（現在被報價的是 Feb'27）。</b><b style='color:#f0b72f'>我原稿寫「驅動待查」是錯方向的保守。</b>"},
 {"src":"<b>Reuters／Admirals</b>（FOMC 紀要預告）｜12/28 01:28:50／12:38:32 GMT",
  "view":"Reuters「Wall St Week Ahead: Investors eye <b>Fed minutes</b> to close out volatile US stocks year」；Admirals「<b>FOMC Minutes 30 December 2026</b>: A January Fed Hike?」",
  "impact":"<b>這是 Kalshi 0.88 的直接裁決事件，也是 .MOVE +8.347% 的兩個候選來源之一（另一個是供給）。</b>"},
 {"src":"<b>設備腿的「自己的壞消息」</b>｜Reuters 12/24 19:17:24／AJOT 12/28 14:56／Admirals 12/23",
  "view":"「Major chip-gear makers facing <b>revenue risks</b> from tighter US curbs on China」；「Lam Research (LRCX): <b>35% of Revenue From China</b>」",
  "impact":"<b style='color:#ff6b6b'>ASML +2.394%／LRCX +2.136% 是在這些具名的、針對設備腿的壞消息上漲的 ⇒ 這比單純的橫斷面價差更難解釋掉。</b><b>但我仍不把它寫成「市場認為設備腿受益」。</b>"},
 {"src":"<b>賣方偏誤揭露</b>",
  "view":"<b>本期沒有取得任何投行（GS／MS／JPM／UBS…）對今日事件的正式研究或立場。</b>",
  "impact":"<b style='color:#f0b72f'>依鐵則：沒有就寫沒有，不拿媒體轉述當投行共識、不單挑一家當全體。上表七列中有六列是通訊社/機率市場/一手媒體，只有一列是「我沒有」。</b>"},
],
"options_structure":("<b>■ VIX 期限結構：未取得（連續多期盲區）。</b>但本期三個股債保險<b>都有新印次</b>（上期三個全停在 12/24，不可解讀）："
 "<b>VIX 16.90（+14.035%）／VXN 22.82（+13.307%）／.MOVE 89.6354（+8.347%）</b>；<b>BTC DVOL 64.19（48h 前 60.83 ＝ +5.52%）</b>。"
 "<b style='color:#f0b72f'>⇒ 四個波動率同向上升，而 10Y 僅 +0.2bp、HY/IG 無新印次、Kalshi 一格未動 ＝ 本期最大的不對稱（見 S3 alert）。</b>"
 "<br><b style='color:#ff6b6b'>★必須先列的更簡單解釋（對抗驗證指出、我接受）：.MOVE 有一個非古巴的直接驅動——今日 1,390 億美元（整週約 1,830 億）的 2Y/5Y/7Y 標售 ＋ 12/30 FOMC 紀要。「殖利率波動率在供給與紀要之前被買」比「古巴 risk-off」更直接。</b>"
 "<br><b>■ MSTR 選擇權（options_maxpain.py 本期已跑，rc=0）</b>：<b>CBOE 主源 HTTP 403 連續第十六期 → Yahoo v7 備援成功</b>（gamma/delta 為 BS 自算近似）。"
 "最近到期 <b>2026-12-31 Max Pain 61.00</b>（現價 62.75 之下 2.9%）；跨三個到期合算 Max Pain 64.00；"
 "<b>Call 牆（壓力）71.00(OI 34,257)／65.00(33,418)／115.00(30,091)</b>；<b>Put 牆（支撐）40.00(OI 61,126 ＝ 全場最大)／50.00(42,077)／45.00(41,336)</b>；PCR OI 0.69／Vol 0.77；"
 "Gamma 近似為<b>正 γ（壓波動/黏著）</b>、γ 牆 call 65.00／put 60.00。"
 "<b style='color:#f0b72f'>鐵則：CBOE 延遲、OI 為 T+1 結算 ＝ 結構底稿非即時訊號；Max Pain 是機械磁吸傾向非預測；GEX 符號繫於做市商持倉假設（假設 long call/short put），方向無法驗證、只當量級參考。</b>"
 "<br><b>■ BTC 選擇權（Deribit，連續第十期）</b>：最大到期 <b>26MAR27（OI 92,755／PCR 0.555／Max Pain 55,000）</b>、次大 <b>29JAN27（OI 84,424／PCR 0.826／Max Pain 52,000）</b>"
 "（<b>對抗驗證以獨立 solver 掃全 984 檔重算、三項逐位吻合</b>）。"
 "<b style='color:#ff6b6b'>★我漏掉、對抗驗證補上的一項：1JAN27（本週五，也正是 MATCH Act 生效日）OI 17,610、PCR <b>1.308</b> ＝ 近月唯一 put 偏斜的到期。</b>"
 "<br><b>■ SPX GEX／散戶 vs 機構：未取得（盲區，不臆測）。</b>"),
}
D["s8_calendar"]={"events":[
 {"date":"<b>12/28（一）</b>","event":("<b>今日（已發生，逐一帶時戳）</b>｜<b>13:30:00 GMT（台北 21:30）11 月商品貿易逆差初值 -1,627 億美元 vs 預期 -1,472~-1,500 億 ＝ 創紀錄</b>（m/m +8.7%、修正後前值 -1,497 億）＋ 批發/零售庫存（Seeking Alpha 13:33:28「Wholesale inventories rise less than expected; retail inventories dip」）"
  "｜<b>14:30 GMT（台北 22:30）美股現貨開盤</b>｜<b>約 1,390 億美元公債標售（當日口徑；整週約 1,830 億，2Y/5Y/7Y）</b>"
  "｜<b>07:13:00 GMT 起 美軍空襲古巴哈瓦那港</b>（後續：10:47:15 古巴官媒證實、12:22:41 FAA 禁美機入古巴領空、13:47:51 俄稱「無端侵略」、14:23 古巴中止與美外交關係、15:18 川普稱空襲「flawless」）"
  "｜<b>06:00:00 起 新加坡刑事起訴 Megaspeed（1.61 億美元 Nvidia AI 晶片轉移）</b>"
  "｜<b>11:39 中國外交部例行記者會</b>（譴責空襲）＋ <b>03:17:51 中國完成兩項對美貿易壁壘調查但不公布結論</b> ＋ <b>09:12:21 中國提出 AI／生物醫藥／光伏新出口管制</b>"
  "｜<b style='color:#f0b72f'>★星期已用 `TZ=Asia/Taipei date` 核對：12/28 一、12/29 二、12/30 三、12/31 四、2027/1/1 五、1/2 六</b>"
  "｜<b style='color:#ff6b6b'>★並誠實記一項：對抗驗證搜尋後確認 12/28「無任何 Fed 官員談話」——這是查證後的「沒有」，不是我沒查。</b>")},
 {"date":"<b>12/29（二）</b>","event":("<b>@NGF27（天然氣 Jan'27）合約到期</b>——今日已 -12.49%，<b>到期前擠壓/平倉為次要候選解釋（主因已查證為暖冬一月預報）</b>。"
  "<br><b>中國 MOFCOM 第 62/63 號令生效</b>（機器人與 AI 軟體出口許可；<b>但非對 MATCH Act 的反制</b>）。"
  "<br><b style='color:#f0b72f'>★本期順延至此日結算的事前宣稱（依規則⑨，規格寫「收盤」就等收盤）：①12/28 開盤二選一（以 21:00Z 收盤結算）②ETH/BTC 比值（以 12/28 完整日 K 結算，進行中 0.031714 vs 門檻 0.031722）</b>")},
 {"date":"<b>12/30（三）</b>","event":"<b>FOMC 會議紀要（美東 14:00 ＝ 台北隔日 03:00，冬令）</b>｜<b style='color:#ff6b6b'>唯一能動 Kalshi 0.88 的排定印次</b>（Reuters 01:28:50／Admirals 12:38:32 皆已預告，後者標題直接寫「A January Fed Hike?」）｜<b>也是 .MOVE +8.347% 的兩個候選來源之一</b>"},
 {"date":"<b>12/31（四）</b>","event":"<b>中國 12 月 PMI</b>｜<b>北京關稅豁免期限</b>｜<b>MSTR 選擇權到期（Max Pain 61.00，現價下方 2.9%）</b>｜年末最後一個交易日"},
 {"date":"<b style='color:#ff6b6b'>2027/1/1（五）</b>","event":"<b style='color:#ff6b6b'>MATCH Act 自動生效（硬日期，無簽名亦成法）</b>｜<b>約同日：五角大廈磁鐵禁令（已報導規劃豁免，雙向）</b>｜<b>Deribit 1JAN27 到期 OI 17,610／PCR 1.308 ＝ 近月唯一 put 偏斜的到期，而它就落在生效日</b>"},
 {"date":"<b>1/2（六）</b>","event":"<b>Tesla Q4 交車量</b>｜<b style='color:#f0b72f'>TSLA 今日 -3.113%（跳空 -1.172%／盤中 -1.964%，少數盤中續跌者）驅動待查，這是唯一能把它變成已知的排定事件</b>"},
 {"date":"<b>1/27–28（三、四）</b>","event":"<b>FOMC 決議</b>｜<b>Kalshi 升息 25bp ＝ 0.88（五日未動）</b>；維持不變約 0.09–0.12、降息約 0.00–0.01"},
 {"date":"<b>1/29（五）</b>","event":"<b>Deribit 29JAN27 到期 OI 84,424 口／PCR 0.826／Max Pain 52,000</b>（Max Pain 恰等於我獨立算出的 BTC 上方裁決線 ＝ <b>巧合不是驗證</b>）"},
 {"date":"<b>3/26（五）</b>","event":"<b>Deribit 26MAR27 已成最大到期：OI 92,755 口／PCR 0.555／Max Pain 55,000</b>"},
 {"date":"<b>2027/7/10（六）</b>","event":"<b>美中貿易休戰新到期日</b>｜<b style='color:#f0b72f'>Bloomberg 12/28 08:12:53 的標題即「Trump to Let China Chip Curbs Become Law, <b>Testing Trade Truce</b>」⇒ 法案與休戰的相容性是這半年的主軸</b>"},
 {"date":"<b>時點未定</b>","event":"<b style='color:#ff6b6b'>BIS 實施細則（量級最大、時點未定）</b>｜<b>中國對 MATCH Act 的正式反制公告（目前仍為 reportedly：Reuters 12/24 08:42:10 sources say）</b>"},
 {"date":"<b>盲區揭露</b>","event":"<b>12/29–12/31 當週的完整美國數據清單本期建立不起來</b>（只列已雙管道確認者）；<b>日本/德國公債殖利率連續第八/第五期無源</b>；<b>CME FedWatch 不可達、Polymarket http=000、CoinGlass 500/401（⇒ 清算熱力圖/鏈上真 URPD/CME Gap 皆未取得）</b>；<b style='color:#ff6b6b'>CNBC @XX.1 本期整條 Access Denied（新增盲區，已由規則⑦取代）</b>"},
],
"ranking":("<b>關鍵排名（依「能移動價格的量級 × 時點確定性」）</b>："
 "① <b style='color:#ff6b6b'>BIS 實施細則</b>（量級最大、時點未定；<b>本期的新資訊是：橫斷面已經不等細則就開始重排了——設備腿 +1.518% vs 邏輯/記憶 -1.919%，差 3.44pp</b>）"
 "→ ② <b>12/30 FOMC 紀要</b>（唯一能動 Kalshi 0.88 的排定印次，而今天那 0.88 穿過了三個頭條一格未動；也是 .MOVE +8.347% 的候選來源）"
 "→ ③ <b>2027/1/1 MATCH Act 硬生效</b>（而 Deribit 1JAN27 是近月唯一 put 偏斜的到期，PCR 1.308）"
 "→ ④ <b>中國的反制由 reportedly 轉為公告</b>（本期已往前走：兩項貿易壁壘調查完成但不公布、AI/生醫/光伏新管制提出）"
 "→ ⑤ <b>古巴是否升級到牽涉第三方</b>（俄已稱「無端侵略」；<b>本期已量測到傳導形狀：地緣溢價給了 1.4% 又收回，黃金全程不參與，持續反應的是 EM FX</b>）"
 "→ ⑥ <b>12/31 中國 PMI ＋ MSTR 選擇權到期</b>"
 "→ ⑦ <b>1/2 Tesla Q4 交車量</b>（TSLA 今日驅動待查的唯一解）"
 "→ ⑧ <b>1/27-28 FOMC</b> → ⑨ <b>1/29 Deribit 84,424 口到期</b> → ⑩ <b>美中休戰 2027/7/10</b>")}
D["s9_scenarios"]={
 "prediction_market":[
  {"item":"<b>Kalshi：2027/1/27 FOMC 升息 25bp（H25，票面意義已由 API title 驗證）</b>","prob":"<b>0.88</b>（12/24 0.88／12/25 0.88／12/26 0.89／12/27 0.88／12/28 進行中 0.88、均價 0.8900）",
   "note":"<b style='color:#ff6b6b'>五日未動，且穿過了古巴空襲、法案落地、創紀錄貿易逆差三個頭條。</b>我端 OI 1,228,349→1,380,264（+12.4%）／量 176,611，<b>但對抗驗證端三個端點 OI/volume 全回 null、未能重現 ⇒ 記為未能重現</b>"},
  {"item":"<b>Kalshi：維持不變／降息／升息>25bp</b>","prob":"維持 0.09–0.12｜降息 0.00–0.01｜>25bp 0.01–0.02","note":"<b>升息以外的三個分支加總約 0.10–0.15 ⇒ 市場幾乎只定價一種結果</b>"},
  {"item":"<b>Polymarket</b>","prob":"<b>未取得（http=000，連續第十期）</b>","note":"<b>已確認為來源問題；不臆測、不以 Kalshi 代填</b>"},
  {"item":"<b>CME FedWatch</b>","prob":"<b>未取得（不可達，連續多期）</b>","note":"<b>不自編機率</b>"},
  {"item":"<b>Deribit BTC 選擇權（機構定價而非機率市場）</b>","prob":"26MAR27 PCR 0.555（call 偏）／29JAN27 PCR 0.826／<b>1JAN27 PCR 1.308（唯一 put 偏斜，落在法案生效日）</b>","note":"<b style='color:#f0b72f'>遠月 call 偏、而生效日當週 put 偏 ⇒ 市場對「1/1 那一週」的定價與對「三月」的定價方向相反</b>"},
 ],
 "base":{"prob":"<b>45%</b>","desc":("<b>「法案落地後的橫斷面重排」延續，指數層級小幅震盪。</b>"
  "具體：SPY 在 12/24 收盤（740.23）±1% 內；SOXX 在 138–143；<b>設備腿對邏輯/記憶腿的超額維持在 +1.5pp 以上</b>；BTC 46,000–50,000；黃金 3,540–3,650。"
  "<b style='color:#ff6b6b'>可證偽門檻：若腿間超額翻負（設備腿反而跑輸 1.5pp 以上），這個情境的核心假設就錯了。</b>")},
 "bull":{"prob":"<b>20%</b>","desc":("<b>12/30 FOMC 紀要偏鴿（Kalshi H25 ≤0.80）＋ BIS 細則傳出從寬 ＋ 古巴降溫（川普已稱古巴「ready to talk」）。</b>"
  "具體：VIX 回 15 之下、SOXX 收復 141.76（12/24 收）、BTC 站回 49,425、黃金收復 3,646.70。"
  "<b>本期支持它的唯一乾淨證據：BTC/ETH 的 funding 都近零甚至轉負（ETH radar 分位 14%）⇒ 下跌沒有槓桿燃料；加上 F&G ＝ 13 的極端。</b>"
  "<b style='color:#f0b72f'>反對它的：結構 CVD 兩邊都在派發（BTC -119,618／ETH -2,537,398）。</b>")},
 "bear":{"prob":"<b>30%</b>","desc":("<b>美元/EM-FX 避險延續 ＋ 中國把反制從 reportedly 變成公告 ＋ 1/1 生效前的真空期沒有買盤。</b>"
  "具體：SOXX 跌破 127.50（下方裁決線）、BTC 測 46,038.25(HVN) 後 43,761.92(VAL)、黃金測 3,500、VIX 破 20。"
  "<b>本期支持它的：清算基礎已存在（今日 $319.5M／86,500 人）、四個波動率同向上升、結構 CVD 派發、MSTR 由買方轉為非買方（BTC 少一個邊際買方）。</b>"
  "<b style='color:#ff6b6b'>升級觸發線（客觀、可檢查）：HY OAS 單日 +10bps 或破 4.0%（目前 3.55%，但序列 T+3 ⇒ 要等新印次）＋ IG 同步走闊 ＝ 由局部轉系統性，此時金與加密會從承接變被拖下水。</b>")},
 "tail":{"prob":"<b>5%</b>","desc":("<b>三條，每一條都有本期的具體依據：</b>"
  "<br><b>①古巴升級到牽涉第三方</b>——俄羅斯已稱其為「無端侵略行為」（Reuters 13:47:51）、古巴已中止與美外交關係（Politico 14:23）、FAA 已封閉古巴領空（CNBC 12:22:41）。"
  "<b style='color:#f0b72f'>本期已量測到：現有量級下黃金完全不反應、油只反應 45 分鐘，所以升級的第一個傳導會是 EM FX 與波動率，不是商品。</b>"
  "<br><b>②1/1 生效當週的流動性真空</b>——Deribit 1JAN27 是近月唯一 put 偏斜（PCR 1.308）而它就落在生效日，且 12/31–1/1 是年末低流動性。"
  "<br><b>③天然氣曲線整段崩塌的二階效應</b>——Jan 3.014／Feb 2.778／Mar 2.225，今日 Jan 已 -12.49% 且明日到期；<b>能源生產商的信用面本期完全沒有資料（盲區）</b>。")},
}
json.dump(D, open("/tmp/part_f.json","w"), ensure_ascii=False)
print("part F ok", len(D["s7_banks"]["rows"]), len(D["s8_calendar"]["events"]), len(D["s9_scenarios"]["prediction_market"]))
