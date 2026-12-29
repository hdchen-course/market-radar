#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-29-am Part F：adversarial 裁決 ＋ dashboard ＋ footer ＋ 落檔。"""
import json, os

OUT = os.path.join(os.path.dirname(__file__), "..", "data", "2026-12-29-am.json")
d = json.load(open(OUT + ".parte", encoding="utf-8"))

R = "#ff6b6b"
Y = "#f0b72f"

V = [
    ("<b>C1（本期原頭條）</b>：12/28「不是 risk-off 日」，是「開盤恐慌、整日買回」日", "REFUTED",
     f"<b>［我獨立重跑後完全接受］</b> <b style='color:{R}'>這是教科書級的「消退→反轉」跳級，而且是我自己列過的鐵則。</b>"
     "<b>終局狀態每一個總量指標都是 risk-off：^GSPC -0.161%／^IXIC -0.383%／^DJI -0.113% 三大指數全黑、"
     "VIX +4.116%、VXN +4.369%（收在當日最低 21.02）、MOVE +7.202%、F&amp;G 16→13→12、BTC -0.519%、ETH -0.248%。</b>"
     "四家一手通訊社的框架與我相反：Reuters 21:26:38「Wall Street <b>ends lower</b> as Cuba attack dampens risk appetite」、AP 21:28:00、"
     "WSJ 21:39:00「U.S. Stocks Decline Slightly」、Seeking Alpha 21:06:58。<br>"
     f"<b style='color:{R}'>★而我的兩個修飾語也都被我自己的表格否證</b>：「幾乎全市場負跳空」不成立"
     "（<b>ASML +0.633／AVGO +0.040／ANT +0.404／XLP +0.090／XLU +0.252／XLV +0.055／稀土四檔 +3.465~+13.946 全為正跳空</b>）；"
     "「盤中全面翻正」也不成立（<b>TSLA -0.791／MSFT -0.471／MP -2.116／UUUU -1.517／ANT -2.235／XLU -0.388 共 6 檔盤中仍為負</b>）。<br>"
     f"<b style='color:{Y}'>★改寫後的版本（全報告已採用）：「開盤恐慌在盤中被收回了<b>大部分</b>，但沒有反轉——"
     "負跳空+正盤中的組合在 39 個拆解標的裡出現 26 個，VIX 自己就是最乾淨的形狀（跳空 +15.655% → 盤中 -9.977%）；"
     "但跳空不是無差別的，盤中回補也不是全面的，而三大指數與兩個波動率都收在比 12/24 更差的位置。」</b>"),

    ("<b>C2</b>：跳空的具名驅動是古巴空襲 ＋ MATCH Act 無簽名成法", "REFUTED",
     f"<b>［印次錯，機制可留；我接受］</b> <b style='color:{R}'>MATCH Act 的最早公開印次是 12/27（週日）21:39:00 GMT</b>"
     "（Reuters「Trump will not sign China AI chip bill but will let it become law」／CNN 21:39:02；"
     "其後 NBC 22:03:34、NYT 22:19:55、CBS 22:22:00、CNBC 22:40:57、WaPo 22:48:13）"
     "<b>⇒ 我引的 WSJ 12/29 00:56 與 Reuters 21:26:38 全是收盤後 wrap，不能當驅動印次。</b><br>"
     f"<b style='color:{R}'>★而且這條違反我上期寫死的規則⑩（事件→資產宣稱必須用事件時點的分鐘級資料檢驗）——整條沒有任何分鐘級檢驗。</b><br>"
     f"<b style='color:{Y}'>★reviewer 替我補到更該用的跳空窗印次，我採納</b>："
     "<b>MT Newswires 12/28 10:44:31Z「Shares of US Chipmakers Fall Premarket as Trump Rejects Export Controls Modernization Act」</b>、"
     "同社 <b>14:12:03Z「Update: Shares of US Chipmakers Fall, <b>Rare Earth Stocks Rise</b> Premarket…」</b>"
     "——後者比我引的 24/7 Wall St 14:13:00 早 1 分鐘，且<b>同時涵蓋晶片與稀土兩腿</b>，是本期最該當頭的跳空窗印次。<br>"
     "<b>古巴印次的口徑爭議見 S8 末段（我維持 07:13:00 並標明 reviewer 未能重現；官方一手另有 U.S. Department of War 17:54:34）。</b>"),

    ("<b>C3</b>：事前宣稱①結算 —— SOXX 收 142.61 &gt; 141.76 ⇒ 美國時段讀法勝", "CONFIRMED",
     f"<b>［裁決成立，但我漏結算一半、且有一句框架錯誤］</b> "
     f"<b style='color:{Y}'>reviewer 原本要指控我把宣稱編號記錯，自己查證後撤回該攻擊</b>（12/28-pm 的前瞻清單①確實就是這條）。<br>"
     f"<b style='color:{R}'>我必須補的兩點</b>：<b>①亞洲讀法的另一半我沒結算</b>——pm 版補定義「稀土那一半改以腿層級 REMX 為準」，"
     "而 REMX 只有 +0.381%，遠不及 +5% ⇒ <b>亞洲讀法在兩個半邊都失敗</b>；"
     "<b>②我寫「門檻下界 139.30 與實際開盤 139.33 只差 0.0215%、兩個分支在同一天各被碰到一次」是錯的框架</b>"
     "——<b>139.30 的門檻掛在「收盤」，而收盤 142.61 高於它 2.4%，開盤價在定義上不可能觸發它</b>；"
     "<b>而且 139.33 這個數字本身也錯：Yahoo SOXX 的 12/28 日線 open 就是 139.30（逐位）。</b>"
     f"<b style='color:{Y}'>⇒ 我差點用一個不存在的「巧合」去弱化一條本來很乾淨的裁決。</b>"),

    ("<b>C4</b>：事前宣稱③結算 —— 設備腿對邏輯腿超額 +3.807pp ≥ +1.5pp ⇒ 分化延續", "CONFIRMED",
     f"<b>［算術重現，但違反我自己的規則⑪］</b> reviewer 逐位重算：設備腿均值 +3.145%、邏輯腿 -0.6618% ⇒ 超額 <b>+3.807pp</b>"
     "（我原稿寫 +3.803pp，採 reviewer 的值）。<br>"
     f"<b style='color:{R}'>★兩個我必須自己揭露的缺陷，我接受</b>："
     "<b>①規則⑪（分化類指標必須同段印出歷史分布分位）本期沒做</b>——我上期才因為這條撤回 RSP−SPY，本期在最重要的宣稱上又沒做；"
     "我沒有設備腿超額的歷史序列，誠實處置是標明「<b>無分位 ＝ 無法判斷這 +3.807pp 算不算大</b>」。"
     "<b>②籃子敏感度</b>：若把全部 9 檔非設備晶片股等權（加 AVGO +1.441／INTC +2.401／QCOM -0.273／ALAB +0.869），"
     "邏輯腿變 +0.125%、超額降為 <b>+3.020pp</b> ⇒ 裁決不變，但<b>「乾淨不重疊」的敘述垮了：INTC +2.401% 高於最差的設備股 AMAT +2.175%</b>。<br>"
     f"<b style='color:{Y}'>可用的配對量（規則①）：四檔設備股全部贏過我選的那五檔邏輯股，最差設備與最佳邏輯（AMD +0.630）之間仍有 1.545pp 空檔——"
     "但這個性質只在我那個籃子裡成立。</b>"),

    ("<b>C5</b>：設備腿領先的具名驅動是「Chip Law Relief」而非「Greenland rare earths plan」", "PLAUSIBLE",
     f"<b>［否定那半很強、肯定那半被降級；我接受並換印次］</b> "
     f"<b style='color:{Y}'>否定半邊 reviewer 複核後更強</b>：那則「格陵蘭計畫」的一手是 <b>GlobeNewswire 12/28 14:00:00 ＝ 發行人自己的通訊社稿</b>，"
     "Stockhouse 14:00:37／StockTitan 14:00:00／Manila Times 14:14:17／Quiver 14:11:00 全是同一篇轉載，"
     "<b>BigGo 18:05:00 標題自己寫「as GRML Slips」</b> ⇒ Quantisnow「ASML and Lam lead chip equipment rally on Greenland rare earths plan」的拼接判定成立。<br>"
     f"<b style='color:{R}'>肯定半邊被降級，我接受</b>：我引的 TradingNEWS 21:13:26 是「Price Forecast／$1,590 Upside Target」<b>預測文不是新聞印次</b>"
     "⇒ 改引 reviewer 找到的更早更乾淨的一則：<b>PrimeXBT 12/28 16:03:56「ASML's U.S. shares rally as Trump lets MATCH Act proceed without his signature」</b>。<br>"
     f"<b style='color:{Y}'>★而 reviewer 提出一個我沒考慮的更簡解釋，我採納為並陳</b>：<b>設備腿是全場最超賣的</b>"
     "（TIKR 12/25 15:20:56「Lam Research Is Down 10% in a Week」、AktienCheck 12/21「ASML Stock: US Export Law Costs Just Over 2 Percent」），"
     "<b>而上期我自己就記錄過設備腿「連續兩日逆著自己的壞消息上漲」</b> ⇒ 「超賣反彈」與「Chip Law Relief」在本期資料上<b>無法分離</b>，兩者並陳。"),

    ("<b>C6</b>：設備腿 vs 邏輯腿的分化「跳空與盤中兩段都有貢獻，盤中占 56%」", "CONFIRMED",
     f"<b>［算術重現］</b> 跳空差 1.6637pp、盤中差 2.1236pp、盤中占 <b>56.07%</b>，逐位對上。<br>"
     f"<b style='color:{R}'>★但 reviewer 抓到我違反自己 12/25 寫死的規則④（跳空/盤中一律用日線 open vs 前一日 close），我獨立重跑 21 檔確認它是對的</b>："
     "<b>Yahoo 的 12/28 日線列「有 open、只有 close 是 None」</b>（我驗了 SOXX 139.30／NVDA 138.655／MU 725.765／ASML 1,353.05／MSTR 63.0775／"
     "CRML 3.35／USAR 6.725／UUUU 7.25／MP 43.00／REMX 47.61／SPY 736.55／CCL 29.50／RCL 297.75／NCLH 17.92／UUP 29.79 等）"
     "⇒ 我用 5m 首根 open 並寫一段「口徑揭露」是<b>多餘的、而且違反自己的規則</b>。"
     f"<b style='color:{Y}'>影響很小但方向明確：21 檔裡只有 SOXX 一檔不同（139.30 vs 139.33），其跳空/盤中已更正為 <b>-1.735%／+2.376%</b>，其餘 20 檔逐位相同。</b><br>"
     "<b>另揭露：跳空+盤中 ＝ 3.787pp ≠ 全日超額 3.807pp（複利殘差）；同樣缺規則⑪的分位。</b>"),

    ("<b>C7</b>：稀土腿個股口徑極度放大腿層級（個股 +19.4%／+13.1%／+5.8% vs REMX +0.381%）", "PLAUSIBLE",
     f"<b>［量測 CONFIRMED／驅動 REFUTED；我接受改寫為「無共識」］</b> "
     "量測全部成立（放大倍率、腿內盤中方向相反：CRML +4.776／USAR +2.528 vs UUUU -1.517／MP -2.116）。<br>"
     f"<b style='color:{R}'>★但我把三個互相矛盾的歸因並列當成共同支撐，這違反我 12/25 自己寫死的「一手歸因互相矛盾 ⇒ 寫無共識」</b>："
     "<b>①法案成法</b>（MT Newswires 14:12:03Z／24/7 Wall St 14:13:00／TipRanks 15:05:47）"
     "<b>②中國收緊</b>（TradingKey 10:31:10——<b>而 reviewer 指出這不是空話：MOFCOM 第 62/63 號令本來就排定 12/29 生效</b>，NewsCord 11/30、Geopolitechs 11/30）"
     "<b>③Greenland Mines 自家新聞稿</b>（GlobeNewswire 14:00:00）。<b>三者落在同一個 15 分鐘窗內。</b>"
     f"<b style='color:{Y}'>⇒ 正確寫法是「無共識」，報告已改（見 6-E CRML 段）。</b>"),

    ("<b>C8</b>：股票波動率與債市波動率分道揚鑣（VIX 跳空全收回、MOVE 沒收回）", "PLAUSIBLE",
     f"<b>［日層級成立；盤中對比被攻擊，我部分採納並反向補充量化］</b> "
     "Yahoo 日線逐位吻合（VIX O 17.14/H 17.29/L 15.42/C 15.43；MOVE O 89.5403/H 90.3140/L 88.6751/C 88.6880）。<br>"
     f"<b style='color:{R}'>reviewer 的攻擊</b>：「MOVE 盤中沒收回」大半是該指數盤中幾乎不更新造成的——它舉 12/22 的日內全距只有 0.12%，對比 VIX 12/28 的 12.1%，"
     "拿 -0.952% 和 -9.977% 並列是蘋果比橘子。<br>"
     f"<b style='color:{Y}'>★我獨立重算近 10 日 MOVE 全距，結果是「reviewer 的方向對、但它舉的例子是極端值」</b>："
     "<b>12/14 2.230%／12/15 1.145%／12/16 1.802%／12/17 1.571%／12/18 1.815%／12/21 1.472%／12/22 0.115%／12/23 0.941%／12/24 2.490%／12/28 1.848%</b>"
     "⇒ <b>MOVE 的日內全距中位約 1.6%（不是 0.12%），而 12/28 的 1.848% 在它自己的分布裡偏高</b>；"
     "VIX 近 10 日全距 6.4–23.2%、中位約 10.8% ⇒ <b>兩者量級天生差 6–7 倍</b>。<br>"
     f"<b>⇒ 處置：可守住「日層級 MOVE +7.202% vs VIX +4.116%」；盤中那一半降級為「以各自分布標準化後，MOVE 的回補相對自己並不大，但不能和 VIX 直接比」。</b>"),

    ("<b>C9</b>：事前宣稱⑤結算 —— MOVE 續升且 10Y +0.8bp（±3bp 內）⇒ 供給/波動率分支成立", "CONFIRMED",
     f"<b>［裁決成立，而 reviewer 替我補上缺的硬印次］</b> "
     f"<b style='color:{Y}'>★我原稿只有 Crypto Briefing 18:03:44；reviewer 補上三則更硬的</b>："
     "<b>Nasdaq 12/28 18:09:00「Two-Five, Five-Year Note Auctions Attract <b>Below Average Demand</b>」／"
     "TipRanks 18:10:07「Medium-term Treasury notes draw thinner bids at auction」／"
     "AktienCheck 18:11:58「US Treasury Bonds: Fewer Bids, But No Flight」</b>。<br>"
     f"<b style='color:{Y}'>★時序：弱標售結果落在 18:00–18:10Z（＝13:00–13:10 ET），正是 VIX 已經收完、而 MOVE 沒收回的那一段</b>"
     f"<b style='color:{R}'>⇒ 我自己在送審前抓到的那個時序否證仍然成立且更精確：MOVE 的跳空（+8.232%）在 09:30 ET 開盤就完成了，標售無法解釋它；"
     "標售只能解釋「為什麼 MOVE 沒像 VIX 那樣在盤中收回」，而那一段我沒有分鐘級 MOVE 可以驗證（^MOVE 無 intraday）。</b><br>"
     f"<b>★反向檢查也必須同段印出：整條我能測的曲線日變動全在 ±2bp 內（13 週 -2.0bp／5Y +0.8bp／10Y +0.8bp／30Y +0.6bp），"
     f"<b style='color:{R}'>而 2Y 本身我端無源</b> ⇒ 「$69B 兩年期標售需求疲軟」的歸因<b>在殖利率上無法被我確認</b>，這是它只能是 PLAUSIBLE-to-CONFIRMED 邊緣的原因。</b>"),

    ("<b>C10</b>：事前宣稱②結算 —— ETH/BTC 完整日 K 0.032122 介於兩界 ⇒ 無裁決", "CONFIRMED",
     "<b>［裁決正確］</b> reviewer 同意，並評我自揭的那一點是「本期最有價值的方法論註記」："
     f"<b style='color:{Y}'>上期寫門檻時引的「進行中 0.031714（差 0.000008 就觸發）」與完整日 K 的 0.032122 相差 1.286%，"
     "離下界的距離從 0.03% 變成 1.26%</b> ⇒ <b>我在同一份報告裡一邊寫「禁用未完成末根」的規則，一邊用未完成末根去描述這個門檻有多接近。</b>"),

    ("<b>C11</b>：BTC 與 ETH 的籌碼本期方向相反（BTC OI 升+淨買／ETH OI 降+淨賣）", "PLAUSIBLE",
     f"<b>［符號對，但缺我自己規則①要求的配對量；我接受並改寫結論］</b> "
     f"<b style='color:{R}'>★reviewer 算出的配對量直接改寫了我的 BTC 讀法</b>："
     "<b>BTC 的 OI 增量只有 +530.8 BTC（118,186.311 ÷ 1.00451），僅覆蓋同窗 taker 淨買 +6,086.1 BTC 的 <b>8.7%</b></b>"
     "⇒ <b>絕大部分主動買沒有變成新倉</b>，加上 BTC 當日 UTC 日 K <b>-0.519%</b>"
     f"<b style='color:{Y}'>⇒ 誠實讀法是「主動買被吸收（有人在對面承接/派發）」，不是「建多倉」。報告已改。</b><br>"
     "<b>而 ETH 那一側反而是結構自洽的：淨賣 -22,015.7 ETH 覆蓋了 OI 降幅約 17,934 ETH 的 <b>81.5%</b> ⇒ 真的在平倉。</b>"
     f"<b style='color:{Y}'>⇒ 同樣是「OI 與 taker 同時看」，BTC 的解讀是「承接」、ETH 的解讀是「去槓桿」，兩者不可互相套用——這比我原稿的「方向相反」精確得多。</b>"),

    ("<b>C12</b>：Kalshi 1 月升息 25bp 連續第六個交易日釘在 0.88–0.90", "CONFIRMED",
     f"<b>［獨立重現，連毫秒都一致］</b> reviewer 用 trades 端點獨立拉取：12/28 區間 0.88–0.89、12/29 n=11 平均 0.8873、"
     "<b>最新一筆 2026-12-29T01:18:41.712131Z ＝ $0.8900，與我逐位相同（含毫秒）</b>。"
     "唯一無法完全重現的是我的 n=189（它 limit=50 只看到 12/28 的 39 筆），但不矛盾。"
     f"<b style='color:{Y}'>★本期最大不對稱因此成立：三個波動率指標同日抬升（VIX 開盤 +15.655%／VXN +4.369%／MOVE +7.202%）而政策機率一格未動。</b>"),

    ("<b>C13</b>：事前宣稱④（天然氣）本期不得裁決 —— 時點未到 ＋ 規格錯位", "CONFIRMED",
     f"<b>［兩個理由都成立，而理由 (ii) 是真正的規格瑕疵］</b> reviewer 核對 pm 清單④，確認分母寫的是「NGF27 12/29 到期後，NGG27 相對今日收盤」，"
     f"<b style='color:{R}'>而連續代號當時早已 roll 到 Feb</b>（本期實測 NGF27 2.95 量只有 22；NGG27 2.75 量 2,295；Yahoo NG=F 與 NGG27 逐位相同）"
     "⇒ 上期那條宣稱的參照本身就錯位。<b>不得裁決正確；該宣稱作廢重設，不計成功也不計失敗。</b>"),

    ("<b>C14</b>：白銀「工業腿領先」第三次失敗（銅對金超額僅 +0.047pp）", "REFUTED",
     f"<b>［程序違規 ＋ 重複計分；我獨立查證 12/28-am 原文後完全接受並撤下］</b> "
     f"<b style='color:{R}'>data/2026-12-28-am.json 白紙黑字：白銀工業腿指標「<b>本期起永久退役，不再滾下一期</b>……要再測工業腿必須先寫出一個"
     "『在 15 分鐘內不會變號』的新定義」</b>（理由是它在 &lt;1% 位移下 15 分鐘就從 +0.142pp 翻成 -0.07~-0.11pp），"
     "<b>而上期 pm 的六條前瞻清單裡根本沒有白銀。</b><br>"
     f"<b style='color:{R}'>我在沒有新定義的情況下把它重跑了一次，還記成「第三次失敗」——而「第三次垮台」在 12/28-am 就已經記過了，這是重複計分。</b><br>"
     f"<b style='color:{Y}'>★處置：本期已撤下。它不再是宣稱，僅作為背景記錄（HGH27 +0.486% 對 GCG27 +0.439%、超額 +0.047pp）。"
     "並寫死規則⑮：每期開工前必須先列出「已退役指標清單」，退役的指標不得以任何形式重新出現在宣稱欄。</b>"),

    ("<b>C15</b>：信用腿本期無壓力，但 FRED 四序列我端全 http=000 ⇒ 結論降級", "CONFIRMED",
     f"<b>［兩端同時失敗，盲區屬實］</b> <b style='color:{Y}'>reviewer 對 BAMLH0A0HYM2／BAMLC0A0CM／DGS10／DFII10 四個序列逐一呼叫，"
     "<b>四個全部 http=000</b></b>——這是本系列少見的「兩端同時取不到」（上期是「我端 200／對方 000」）。"
     "<b>⇒ 降級處理正確：信用腿的結論僅建立在 ETF 代理上（HYG -0.105%／JNK -0.109%／CRWV +1.297%），而且 S9 的 Tail 情境因此本期完全無法定價。</b>"),

    ("<b>C16</b>：12/28 下跌的是「大型科技/高 beta 腿」而非「晶片腿」（SOXX/SMH 逆漲）", "CONFIRMED",
     f"<b>［一手來源獨立同意］</b> <b style='color:{Y}'>AP 12/28 21:28:00 標題直接寫「US stocks slip following US strikes on Cuba, <b>pullback in Big Tech stocks</b>」</b>；"
     "WSJ 19:49:00「Nasdaq Sent Lower By Cuba Strike, Chip Bill」。"
     "<b>而 INTC 的 +2.401% 另有具名驅動佐證方向：TipRanks 12/28 19:47:12「Intel Stock (NASDAQ:INTC) <b>Gains</b> amid New Chip Export Law」。</b>"),

    ("<b>C17</b>：lenses 的 NVDA「量能僅 42%」紅旗不適用於 12/28", "REFUTED",
     f"<b>［結論反了；我獨立重算後完全接受］</b> <b style='color:{R}'>我自己拉 Yahoo 重算：NVDA 的 20 日均量（排除 12/28）＝ <b>263,208,845</b>，"
     "12/28 實際量 139,791,083 ⇒ <b>53.1%</b>，仍然只有均量的一半、<b>紅旗依然成立</b>，只是從 42% 緩解到 53%。</b>"
     f"<b style='color:{R}'>而且我寫「139.79M 遠大於 12/24 的 116.82M」這個比較是無效的——<b>12/24 是半日市</b>（其比率為 42.4%），換算每小時反而是 12/24 較高。</b>"
     f"<b style='color:{Y}'>⇒ 正確寫法（報告已改）：「lenses 取的 close 確實落後一天（用 12/24 的 141.83），故該讀數本身要重算；"
     "重算後 53.1%，<b>量能紅旗仍成立</b>，不得宣告不適用。」</b>"),

    (f"<b style='color:{Y}'>★reviewer 補上我漏掉的 14 項事實（我逐條複核後全部寫入報告）</b>", "CONFIRMED",
     "<b>①12/28 其實有排定的美國經濟數據，我一條都沒列</b>：達拉斯聯準製造業（12 月）15:30Z ＝ 總體企業活動 <b>-1.9</b>（前值 +6.8，轉負）、"
     "但<b>生產分項 +20.2</b>（前值 +4.4）＝混合報告（Newsquawk 15:50:00／investingLive 15:37:16／TradingView 15:32:00／Seeking Alpha 15:34:39／Dallas Fed 自家 21:24:32）"
     "——<b>它落在盤中回補窗內</b>。<br>"
     f"<b style='color:{R}'>②古巴事件機制最專一的腿是郵輪/航空，而我整份沒有它</b>（WSJ 12/28 16:40:41「Cruise, Airline Stocks Fall After U.S. Strike Against Cuba」）："
     "<b>CCL 跳空 -3.311%／RCL -3.778%／NCLH -2.873%</b>（日線 open 口徑；NCLH 量 137% 為 reviewer 提供、我未獨立重算）。<br>"
     "<b>③MSTR -3.490% 的具名驅動</b>（我原稿寫驅動待查）：Strategy 一週未買任何比特幣、改花 $242.6M 回購 STRC、另募 $300M"
     "（TradingView 16:08:15／FinanceFeeds 16:24:15／Briefs Finance 21:22:00／BeInCrypto 21:00:00）。<br>"
     f"<b style='color:{Y}'>④BMNR -2.993% 的驅動落在盤前 13:30:00Z（08:30 ET）PR Newswire 公告：ETH 持倉 6.117M 顆、回購 2,700 萬美元自家股票、"
     "<b>且 Tom Lee 宣告停止買進 ETH</b>（unchainedcrypto 15:00:00／CoinGape 14:53:44／CryptoPotato 18:48:00／Benzinga 16:30:05）"
     "——<b>這同時是 ETH 腿淨賣 -22,015.7 最強的候選驅動</b>。</b><br>"
     f"<b style='color:{R}'>⑤BTC 的下跌端驅動不是古巴：Mt. Gox 關聯錢包移動 34,358 BTC（約 16.6 億美元），最早印次 The Block 12/28 07:01:42"
     "＝比古巴的 CBS 07:17:00 <b>早 16 分鐘</b>，而 BTC 日內低點正是 07:00Z</b>；回升端三個印次（unchainedcrypto 11:50:00「No Sign of a Sale」／"
     "Crypto Briefing 14:42:21「shakes off Mt. Gox transfers and Cuba strike news」／BeInCrypto 19:51:53）。<br>"
     "<b>⑥Polymarket 本期有可引用的第三方轉述</b>（shattered.io 12/28 15:53:58「Bitcoin Dip to $47,500 Hits <b>69%</b> on Polymarket After Cuba Strike and Mt. Gox Transfer」）。<br>"
     "<b>⑦ETF 的明標 as-of 數字</b>：12/24（Christmas Eve）BTC 現貨 ETF 淨流入 <b>$281.7M</b>（四源一致）、假期週僅 <b>+$7.6M</b>、年度首次淨流出 <b>-$74.5 億</b>；"
     "<b>12/28 當日流量在報告時點尚未發布 ⇒ 依鐵則不給數字</b>。<br>"
     "<b>⑧12/29 亞洲時段已發生</b>：Reuters 00:48:40「Asia shares gain on hopes Cuba tensions will be brief」、"
     "TradingKey 00:36:24「Kospi Retakes 5,200, Nikkei 225 Reclaims 60,000 as SK Hynix Surges 3%」。<br>"
     "<b>⑨EWY -1.366% 的具名驅動</b>：TIKR 16:21:25「<b>SK hynix's China Fabs Get No Reprieve</b>」⇒ 上期 VOA 報的豁免被否掉；"
     "<b>⑩MU 的具名驅動</b>：TIKR 15:29:05「Micron Falls 2% as Trump Lets China Chip Export Bill Become Law, Calling It 'Hostile and Insulting'」。<br>"
     "<b>⑪ANT 的候選驅動</b>：Direxion 13:53:22「Anthropic's January Unlocks Put a <b>Billion Shares</b> on the Calendar」。<br>"
     "<b>⑫投行/賣方 12/28 觀點</b>（我原稿寫「本期未取得任何投行研究」）：Barclays 目標價被突破、Barron's 15:06:00、Dan Niles 19:17:13、Mike Khouw 16:59:21、"
     "<b>以及「晶片腿本期無任何個股評等異動」這個反證</b>。<br>"
     "<b>⑬12/29–12/31 行事曆</b>：12/30 FOMC 紀要（<b>但兩端都查不到明寫時刻 ⇒ 標為慣例時間、未經確認</b>）、12/31 初領失業金、12/29 MOFCOM 62/63 號令生效；"
     "<b>Chicago PMI 與成屋待完成銷售兩端都查不到 ⇒ 寫「暫未查到」不憑慣例填。</b><br>"
     "<b>⑭古巴的後續升級印次（收盤後、明日定價）</b>：WSJ 23:14:00「Trump Calls Cuba Strike <b>'Phase One'</b>」、OPB 23:02:22「diplomatic rupture」、"
     "AP 12/29 00:27:00、USA Today 12/29 01:25:00。"),

    (f"<b style='color:{R}'>★reviewer 另外抓到、而我沒送審的一條口徑錯誤：DXY「日變動 +0.288%」不是 12/28 的數字</b>", "REFUTED",
     f"<b>［我獨立重跑 Yahoo 後完全接受，這是本期我自己最大的資料錯誤］</b> "
     f"<b style='color:{R}'>DX-Y.NYB 的 12/28 列 open 106.359、<b>close ＝ None</b>（沒有 12/28 收盤）；我引的 106.365 來自標 12/29 的那一列。</b>"
     "<b>UUP 也一樣（12/28 列 O 29.79、C ＝ None）⇒ 我的「29.78 vs 29.68 ＝ +0.337%」同樣是跨窗差。</b><br>"
     f"<b style='color:{Y}'>★兩條交叉匯率直接否證它</b>：<b>EURUSD 的 12/28 完整日 K 收 1.069839 vs 12/24 的 1.067464 ＝ +0.2225%（美元對歐元是<b>貶</b>的）</b>、"
     "<b>USDJPY 161.907 vs 161.809 ＝ 僅 +0.061%</b>；"
     "<b>真正的美元升值發生在 12/29 亞洲時段（USDJPY 162.711 ＝ +0.499%、EURUSD 1.067464 ＝ -0.190%）</b>，"
     "與印次吻合（Yahoo Finance 12/29 01:03:00「Dollar stands strong as strikes on Cuba lift safe-haven demand」）。<br>"
     f"<b>⇒ 處置（全報告已改）：可寫的只有兩句——(a) DXY 在 12/28 <b>開盤跳空</b>到 106.359 ＝ 相對 12/24 收盤 +0.282%（避險買盤）；(b) 到 12/29 盤中仍在 106.36–106.38。</b>"
     f"<b style='color:{Y}'>L4 反向檢查的結論不受影響：「弱美元推漲」在任何一個口徑下都對不上（12/28 美元對歐元還貶了）。</b>"),

    (f"<b style='color:{Y}'>★reviewer 自己查了又被資料否證、依鐵則誠實列出的六條</b>", "CONFIRMED",
     "<b>①它原本要指控我把事前宣稱的編號全記錯</b>（因為 12/28-<b>am</b> 的 ①~⑤ 是 BTC 52,000／ETH-BTC／白銀工業腿／基輔空襲／FOMC 紀要）"
     "——查證後發現 12/28-<b>pm</b> 的清單已重新編號為 ①SOXX 二選一 ②ETH/BTC ③設備腿超額 ④天然氣 ⑤MOVE ⑥Kalshi，<b>與我的對應逐條正確，撤回攻擊</b>。<br>"
     "<b>②它原本懷疑「139.30」是我從 pm 的 SOXX bias 欄錯搬的</b>——pm 的①本文就寫著這個數字，撤回。<br>"
     "<b>③它原本要說 Kalshi 的 n=189 無法重現</b>——它自己的 limit=50 拉取與我逐位相同（含毫秒），撤回。<br>"
     "<b>④它原本要質疑 FRED 盲區是我端的問題</b>——它自己四個序列也全部 http=000，撤回。<br>"
     "<b>⑤它原本要質疑 SOXX 的 58.7% 量能比</b>——21,747,264 ÷ 37,057,010 ＝ 58.69%，逐位正確，撤回。<br>"
     f"<b style='color:{R}'>⑥它懷疑法案名稱「MATCH Act」有誤</b>（MT Newswires 一貫稱它為「Export Controls Modernization Act」），"
     "<b>但它無法證實兩者是不同法案、也無法證實是同一個 ⇒ 依鐵則只寫「暫未查到足以裁決名稱的證據」。</b>"
     f"<b style='color:{Y}'>我的處置：本期兩個名稱並列呈現（MT Newswires 10:44:31Z 用「Export Controls Modernization Act」、"
     "PrimeXBT 16:03:56 與 Reuters 12/27 21:39:00 用「China AI chip bill」／「MATCH Act」），不替它裁決，列為本期新增的待查項。</b>"),
]

d["adversarial"] = {
    "gate_a": True,
    "gate_b": True,
    "gate_c": False,
    "subagent_opened": True,
    "verdicts": [{"claim": c, "verdict": v, "note": n} for c, v, n in V],
}

# ═══════════════════════ dashboard ═══════════════════════
p = json.load(open("/tmp/dashpay.json", encoding="utf-8"))
p["summary"] = (
    "Risk-Off <b>54/100</b>（🟡 中性偏謹慎）｜日內大單邊 <b>24%</b>（💤 震盪/絞肉盤）｜🔀 板塊分化（多頭 ETF 2 漲 / 3 跌）<br>"
    f"<b style='color:{R}'>★本期必須同段揭露的四件工具口徑（否則讀者會誤讀這個面板）</b>：<br>"
    f"<b>① DXY 自報 +0.77%，而 12/28 根本沒有收盤可以算日變動</b>（Yahoo DX-Y.NYB 的 12/28 列 close ＝ None）"
    f"<b style='color:{Y}'>⇒ 連續第十一期同一個 bug，但本期比前十期更嚴重：前十期是量級錯，本期是「那個日變動在來源上不存在」。"
    "以我更正後的口徑為準：12/28 開盤跳空 +0.282%，升值主體在 12/29 亞盤（USDJPY +0.499%）。</b><br>"
    f"<b>② 信用欄為 N/A</b>：工具內部呼叫 FRED 兩序列 read timeout，<b>而本期我手動 curl 同來源也是 http=000、對抗 reviewer 端同樣四序列全 000</b>"
    f"<b style='color:{Y}'>⇒ 這是本系列少見的「三端同時失敗」，與前四期「同來源兩種呼叫結果相反」的型態不同，本期不算入那個 bug 計數。</b><br>"
    f"<b>③ 槓桿 ETF 的「昨漲跌」欄標籤仍是錯的，值其實是當日即時</b>——<b>可驗證：SOXL +2.24% ÷ 3 ＝ +0.75%，約等於 SOXX 當日的 +0.600%；"
    "MSTU -6.67% ÷ 2 ＝ -3.34%，約等於 MSTR 當日的 -3.490%</b> ⇒ 本期這一欄讀作「當日」，而且它是 MSTR 跌幅的獨立交叉驗證。<br>"
    f"<b style='color:{Y}'>④ 面板裡本期最有資訊量的一欄是幣安美股永續 24h 榜（獨立於 Yahoo 的第二資料源）</b>："
    "<b>漲幅前十含 ASML +4.1%／LRCX +3.8%／TER +3.3% 三檔設備/測試股</b>，與我在 S0／S3／6-E 的設備腿結論同向；"
    "跌幅榜 NVD -10.3%／DJT -9.9%／USDEX -9.6%／KORU -7.0%／QNTX -6.8%／MRNA -6.5%／UVXY -5.5%／MSTU -5.5%。"
    f"<b style='color:{R}'>★注意跌幅榜的 NVD（NVDA 反向 2×）-10.3% 與 Yahoo 當盤 NVDA +0.014% 不可互推——永續是滾動 24h、Yahoo 是當盤，口徑不同。</b><br>"
    f"<b>★Risk-Off 54 與日內大單邊 24% 的取樣時點為 2026-12-29 10:13:23（台北）</b>；"
    f"<b style='color:{Y}'>上期揭露過這兩個數字對取樣時點高度敏感（相隔兩分鐘可由 54/55% 變成 51/65%），故本期同樣標明時點、不當成穩定讀數。</b>"
)
d["dashboard"] = p

# ═══════════════════════ footer ═══════════════════════
d["footer"] = (
    f"<b>■ STEP 3.5 對抗式驗證閘門（逐條查證後回答，不憑印象）</b>：<br>"
    f"<b style='color:{R}'>(a) 追蹤資產庫任一標的 |24h%| ≥ 5.0 ？【是】</b>——<b>INTC 幣安永續 +5.034%</b>"
    "（庫外另有 CRML Yahoo 當盤 +19.388%／USAR +13.126%／UUUU +5.778%／^MOVE +7.202%）。<br>"
    f"<b>(b) Calendar 當日或 Google News RSS 當日查到 FOMC／CPI／PCE／非農／Fed 官員談話／關稅或地緣突發 ？【是】</b>——"
    "<b>①MATCH Act 無簽名成法（政策，最早印次 Reuters 12/27 21:39:00 GMT）②美軍空襲古巴並於收盤後升級為「Phase One」（地緣，WSJ 12/28 23:14:00）"
    "③達拉斯聯準製造業 15:30Z 總體 -1.9／生產 +20.2（數據，我原稿漏列、reviewer 補）④$69B 兩年期＋五年期國債標售需求低於平均（供給，Nasdaq 18:09:00）"
    "⑤Mt. Gox 關聯錢包移動 34,358 BTC（鏈上，The Block 07:01:42）⑥中國 MOFCOM 62/63 號令排定 12/29 生效</b>。"
    "<b>※ 已先查 Calendar 與 RSS 後才回答；並經查證確認 12/28 無任何 Fed 官員談話（查證後的「沒有」）。</b><br>"
    f"<b>(c) 本 session 對話出現進場/出場/加碼/減碼/賭反彈等持倉動作詞 ？【否】</b>——使用者本期僅下 `/dailyecreport`，無持倉動作詞。<br>"
    f"<b style='color:{R}'>⇒ (a)(b) 皆為【是】＝ 已開獨立 general-purpose subagent 跑對抗式驗證</b>"
    "（並已先跑 lenses.py 鏡頭層取機械紅旗當彈藥，NVDA／SI=F 兩個標的，rc=0；"
    f"<b style='color:{Y}'>★轉述本回合 [realtime] 時戳給 subagent 已執行（台北 12/29 10:17／美東 12/28 21:17 EST），它因此沒有發生時間錯亂</b>）。"
    "<b>本期送審 17 條宣稱，reviewer 攻破 5 條（C1／C2／C7 驅動半／C14／C17）、降級 4 條（C5／C8／C11／C3 的一半）、確認 8 條，"
    "另補 14 項我漏掉的事實、1 條我沒送審的口徑錯誤（DXY），並誠實列出 6 條它自己查了又被否證的攻擊。"
    f"<b style='color:{R}'>我對每一條被攻破的都獨立重跑（Yahoo 日線 21 檔 open／12/28-am 的退役原文／NVDA 20 日均量／MOVE 近 10 日日內全距／EURUSD・USDJPY 完整日 K）後全部接受，"
    "並在一處反向補充它的量化（C8 的 MOVE 全距中位是 1.6% 不是 0.12%）。</b>裁決全文見「對抗式驗證裁決」段（共 21 條）。</b><br><br>"

    f"<b>■ 工具狀態（STEP 3.6／3.7／3.8，每個二擇一、不得留白）</b>："
    "<b>lenses.py ✅ 已跑 rc=0</b>（NVDA／SI=F；NVDA L3 紅旗＝量能紅旗，"
    f"<b style='color:{R}'>★本期更正：該工具的 close 落後一天（用 12/24 的 141.83），我原稿據此宣告紅旗「不適用」是錯的；"
    "以 12/28 實際量重算 ＝ 53.1%，紅旗仍成立</b>；L4 兩個紅旗＝DXY 與 10Y 的方向/量級反向檢查，結論不受 DXY 口徑更正影響）｜"
    "<b>silver_daily.py ✅ 已跑 rc=0</b>（6-B 含 tilt 偏多(低信心)+2／COT 20,607 口／三尺度 88.0%・94.1%・33.6%／26 週全距 13,423／空單佔 OI 18.2%／淨多 11,837 分位 0.0）｜"
    "<b>radar.py ✅ BTC＋ETH 兩個 --html 已跑 rc=0</b>（另加跑 XAU／XAG／MSTR 共五個）｜"
    "<b>vpvr.py ✅ 五標的已跑</b>（BTC／XAU／XAG／MSTR 走幣安；SOXX 走 Yahoo 日線餵 vpvr.vpvr→sr_zones，<b>兩個視窗 180/90 根並報</b>）｜"
    "<b>patterns.py ✅ SOXX 已跑</b>（detect_last 兩組並印：12/28 完整日 ＋ 12/24 前一根完整）｜"
    "<b>urpd.py ✅ 已跑</b>｜<b>options_maxpain.py ✅ 已跑</b>（CBOE 403 連十七期→Yahoo v7 備援成功）｜"
    "<b>strategic_dashboard.py ✅ 已跑 rc=0</b>（四件口徑已揭露）<br><br>"

    f"<b>■ STEP 3.8 五標的四件（XAU／XAG／SOXX／BTC／MSTR）全數齊備</b>，另含 BTC URPD ⑥ 與 MSTR 選擇權籌碼 ⑤。"
    f"<b style='color:{Y}'>★本期補齊了上期誠實標明的一處缺口：上期寫「MSTR 的 4h／1h SuperTrend 只有方向沒有 U/L/ATR 數字，我不補編」——"
    "本期改用幣安 MSTRUSDT klines 自算 ST(300,3)，三框 U/L/ATR 全部為實算值。</b>"
    f"<b style='color:{R}'>★仍須誠實標明的兩處</b>：(1) SOXX 的 4h 由 1h 每 4 根聚合（1,271 根），<b>最後一組未完成</b>，其 C 141.93 落後實際收盤 142.61 ⇒ 該框方向僅為約略；"
    "(2) 郵輪腿 CCL/RCL/NCLH 我只報跳空不報全日，因為它們的 12/28 收盤我未取得（Yahoo 列 close＝None 且我未補 5m）。<br><br>"

    f"<b>■ 本期盲區</b>：<b style='color:{R}'>FRED 四序列三端同時 http=000（我 curl／dashboard 內部／reviewer 端）＝ 信用腿與實質利率本期皆無讀數</b>；"
    "<b>2Y 殖利率本身我端無源</b>（只有 dashboard 自報的 4.82%，未能獨立重現）；"
    "<b>日本 10Y/30Y JGB 連續第九期無源</b>（Yahoo 四代號全 Not Found；RSS 最新一手仍為 12/24「Japan bond yields steady」）；"
    "<b>德國 10Y Bund 連續第六期無源</b>；<b>Polymarket 我端連續第十期 http=000</b>（但本期有第三方轉述可引，已標明）；"
    "<b>CME FedWatch 不可達</b>；<b>CoinGlass 500/401 ⇒ 清算熱力圖／鏈上真 URPD／CME Gap 皆未取得</b>；"
    "<b>LBMA／EFP／租賃利率無源 ＝ 白銀實體證據完全空白</b>；<b>Deribit ETH 未單獨取得連續第八期、ETH DVOL 亦無</b>；"
    "<b>VIX 期限結構與 SPX GEX 未取得</b>；<b>Kalshi 的 candlesticks 端點 http=200 但價格欄位全 null、open_interest 連續第二期盲區</b>（trades 端點可用，欄位名已改為 yes_price_dollars）；"
    "<b>Chicago PMI 與成屋待完成銷售的本週排定印次兩端都查不到 ⇒ 寫「暫未查到」不憑慣例填</b>；"
    "<b>12/30 FOMC 紀要的確切發布時刻兩端都查不到 ⇒ 標為「慣例美東 14:00、未經來源確認」</b>；"
    f"<b style='color:{Y}'>★新增待查項：法案全名（MT Newswires 稱「Export Controls Modernization Act」vs 其餘來源稱「MATCH Act」／「China AI chip bill」，"
    "reviewer 兩端都無法裁決是否同一法案 ⇒ 本期兩個名稱並列，不替它裁決）。</b><br><br>"

    f"<b>■ 本期寫死的新規則（四條，全部源於本期被打掉的宣稱）</b>："
    f"<b style='color:{Y}'>⑫事前宣稱的門檻距離必須與該標的當期實際波動幅度同量級（約 1 個日 ATR 內），超過 2 個 ATR 的一律不得作為宣稱</b>"
    "（理由：BTC 的 52,000／43,000 連續六期不裁決，而 43,000 距現價 2.3 個 ATR、在一個窗內全距 2.4% 的震盪期結構上不可能被觸發 ＝ 等同沒有宣稱）。"
    f"<b style='color:{Y}'>⑬任何以商品為標的的事前宣稱，門檻必須寫成具體合約代號（NGG27），不得寫成「連續代號」或「天然氣」</b>"
    "（理由：我上期寫下規則⑦的同一份報告裡，用連續代號 NG=F 設計了一個跨月的二元宣稱，分母本身就錯位）。"
    f"<b style='color:{Y}'>⑭任何「幾乎全部／全面」的量詞，必須在同一段印出反例的個數與名單，否則改用精確計數</b>"
    "（理由：我寫「幾乎全市場負跳空」「盤中全面翻正」，而我自己的表格就有 7 檔正跳空、6 檔盤中仍負；正確寫法是 26/39）。"
    f"<b style='color:{R}'>⑮每期開工前必須先列出「已退役指標清單」，退役的指標不得以任何形式重新出現在宣稱欄</b>"
    "（理由：白銀工業腿已於 12/28-am 判定永久退役，我本期仍把它重跑並記成「第三次失敗」＝程序違規＋重複計分）。<br><br>"

    f"<b>■ 下期（12/29 二 美股收盤後）必須結算的事前宣稱（每一條都附可證偽門檻，且每一條都已通過規則⑧的自測與規則⑫的距離檢查）</b>：<br>"
    f"<b style='color:{Y}'>① 沿用並續測（本系列目前唯一連兩期被乾淨裁決的宣稱）</b>：<b>設備腿（ASML／LRCX／AMAT／KLAC 等權）對邏輯/記憶/光通訊腿"
    "（NVDA／MU／AMD／TSM／COHR 等權）的日報酬超額</b>。本期 ＝ <b>+3.807pp</b>（上期 +3.437pp）。"
    "<b>門檻：12/29 ≥ +1.5pp ＝ 分化延續第三日／≤ -1.5pp ＝ 反轉、我撤回該框架／介於 ±1.5pp ＝ 無資訊。</b>"
    f"<b style='color:{R}'>★並且依 C4 的裁決，下期必須同時印出「9 檔寬籃子」版本（本期 +3.020pp），兩個籃子都要過門檻才算乾淨成立。</b><br>"
    f"<b style='color:{Y}'>② 新增（本期最大不對稱的直接檢驗，距離合理）</b>：<b>12/30 FOMC 紀要後，Kalshi KXFEDDECISION-27JAN-H25</b>"
    "（現為 $0.89，連續第六個交易日 0.88–0.90）。<b>門檻：≥ $0.92 ＝ 鷹派確認／≤ $0.80 ＝ 路徑鬆動／$0.85–0.91 ＝ 無資訊（第七日釘住）。</b>"
    "<b>★同段必須印出三個波動率（VIX／VXN／MOVE）的同期變動，因為這條宣稱的意義就在於「波動率動了而機率沒動」這個不對稱會不會解消。</b><br>"
    f"<b style='color:{Y}'>③ 新增（取代已作廢的天然氣宣稱，依規則⑬寫成具體合約代號）</b>：<b>NGG27（Feb'27）相對 12/28 收盤 2.771</b>"
    "（NGF27 已於 12/29 美東到期，量只有 22 ⇒ 不再引用）。<b>門檻：12/29 收盤 ≥ 2.910（+5.0%）＝ 到期機制有顯著成分／≤ 2.632（-5.0%）＝ 暖冬基本面定價為主／介於 ＝ 無裁決。</b>"
    "<b>★逆價差配對量必須同印：本期 NGF27 2.95 vs NGG27 2.75 ＝ 近月貴 7.3%。</b><br>"
    f"<b style='color:{Y}'>④ 新增（BTC 的籌碼讀法，直接把 C11 的配對量變成可證偽門檻）</b>：<b>BTC 的「OI 增量 ÷ taker 淨買」覆蓋率</b>"
    "（本期 530.8 ÷ 6,086.1 ＝ <b>8.7%</b> ＝ 主動買被吸收）。<b>門檻：次一窗 ≥ 30% ＝ 轉為真正建倉／≤ 10% 且價格不漲 ＝ 承接讀法延續／"
    "介於 10–30% ＝ 無資訊。</b><b>★通過規則⑧自測：這是比率不是方向，上漲日與下跌日都不會自動滿足任一分支。</b><br>"
    f"<b style='color:{R}'>⑤ 沿用但<b>降級為觀察項、不再是宣稱</b></b>：ETH/BTC 比值（&lt;0.031722 相對走弱／&gt;0.032504 撤回）。"
    "現為 0.032136，距上界僅 +1.15% ⇒ 距離合格；<b>但它已連續兩期無裁決，依規則⑫的精神我把它降為觀察項，若下期仍無裁決則比照 BTC 43,000 處理（停止滾動）。</b><br>"
    f"<b style='color:{R}'>⑥ 正式停止滾動</b>：<b>BTC 的 52,000／43,000 絕對價位門檻</b>（連續六期不裁決、距現價 1.3／2.3 個日 ATR）"
    "——依本期新規則⑫，<b>自本期起不再列為事前宣稱</b>，改為純粹的裁決線記錄（仍每期重算穿越次數，但不當成檢驗）。<br><br>"

    f"<b>■ 關鍵（依「能移動價格的量級 × 時點確定性」）</b>："
    "<b>12/30 FOMC 紀要</b>（唯一排定、唯一能動那個六日不動的 0.88–0.90；而三個波動率指標同期全部抬升 ＝ 不對稱最大處；"
    f"<b style='color:{R}'>發布時刻兩端都查不到，標為慣例美東 14:00 ＝ 台北 12/31 03:00、未經確認</b>）"
    "→ <b>BIS 實施細則</b>（量級最大、時點未定；本期新資訊＝橫斷面已經不等細則就開始重排，超額由 +3.437pp 升到 +3.807pp）"
    "→ <b>2027/1/1 MATCH Act 硬生效 ＋ Deribit 1JAN27（OI 17,809／PCR 1.305 ＝ 近月唯一 put 偏斜）</b>"
    "→ <b>古巴是否從「Phase One」真的進入第二階段</b>（四個收盤後印次明日定價；郵輪腿 CCL -3.311%／RCL -3.778%／NCLH -2.873% 的跳空是最專一的量尺）"
    "→ <b>12/29 中國 MOFCOM 62/63 號令生效</b>"
    "→ <b>12/31 初領失業金 ＋ 中國 PMI ＋ MSTR 選擇權到期（Max Pain 61.00，與其 VPVR POC 60.6621 只差 0.56%）</b>"
    "→ <b>1/2 Tesla Q4 交車量</b> → <b>1/27-28 FOMC</b> → <b>1/29 Deribit 84,796 口（Max Pain 52,000）</b> → <b>3/26 Deribit 93,204 口</b>"
    "→ <b>美中休戰 2027/7/10</b>。<br><br>"

    f"<b>■ 驗證紀錄</b>：schema VALID ＋ <b>Gate E 四個工件皆新鮮（tpe_date 2026-12-29：radar／silver／urpd／options，皆於今日台北 10:0x 寫入）</b> "
    "＋ 零簡體掃描通過 ＋ <b>除息掃描 12/28 全追蹤庫零命中</b> ＋ "
    f"<b>Calendar 星期已用 `TZ=Asia/Taipei date` 逐日核對</b>（12/28 一、12/29 二、12/30 三、12/31 四、2027/1/1 五、1/2 六、1/27 三、1/28 四、1/29 五、3/26 五、7/10 六）"
    f"＋ <b style='color:{Y}'>跳空/盤中一律改用日線 open vs 前一日 close（規則④，本期已更正 SOXX 一檔）</b>"
    f"＋ <b style='color:{R}'>程序事故續報（第五期）：12/26-am、12/26-pm、12/27-pm 三份仍未 commit（工件已被覆蓋、Gate E 無法背書，處置權在使用者）</b>。<br>"
    "※ 免責：本報告為量化觀察與結構底稿，<b>非投資建議</b>；所有 S/R 為籌碼磁吸傾向而非定律，強趨勢盤會直接棄守；"
    "操作表中的進場／止損／目標皆為對標的本身的通用客觀價位，<b>不針對任何特定持倉</b>。"
)

json.dump(d, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
for suf in (".parta", ".partb", ".partc1", ".partd", ".parte"):
    try:
        os.remove(OUT + suf)
    except OSError:
        pass
print("FINAL written:", OUT, len(json.dumps(d, ensure_ascii=False)), "bytes; verdicts", len(d["adversarial"]["verdicts"]))
