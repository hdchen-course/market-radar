# -*- coding: utf-8 -*-
import json
p4=json.load(open('/tmp/part4.json',encoding='utf-8'))
# ===== s7 新聞時序全面更正 =====
rows=p4['s7_banks']['rows']
rows[0]['view']=("<b>01-01 23:08:21Z</b> Axios「Israeli officials believe Iran's supreme leader killed in strike」→ <b>01-02 03:5x–04:0xZ</b> KATV／KRCR／13WHAM「TIMELINE: Key moments in the Iran war」"
 "→ <b>05:59:21Z</b> Axios「U.S. and Israel launch major strikes against Iran」→ <b>08:22:12Z</b> Reuters「US military suspends Hormuz transit support for shipping companies, <b>Bloomberg News reports</b>」"
 "→ <b>08:59:05Z</b> Devdiscourse「QatarEnergy suspends port operations, orders all vessels to leave Ras Laffan and Mesaieed」<b style='color:#2ecc71'>（★最早帶秒印次，<b>reviewer 找到、我已自行複查確認</b>；我原稿寫的 09:17:22Z 不是最早）</b>"
 "→ 09:01:34Z The Peninsula Qatar（卡達本地報）→ 09:04:11Z scanx → 09:08:14Z Report.az → 09:12:43Z The New Arab「Iran bans oil tankers from Gulf ports」→ 09:17:22Z Economic Times → 09:25:53Z Doha News → 09:28:00 Gulf Times"
 "→ <b>11:24:38Z</b> Türkiye Today「Israel suspends operations at gas fields after Iran's retaliatory attacks」→ <b>12:34:13Z</b> marketscreener「Israel suspends gas exports to Egypt, <b>WSJ reports</b>」→ 12:52:00 ClashReport「1.2 Billion Cubic Feet」"
 "→ <b>12:54:00</b> ClashReport「Isfahan Nuclear Complex Hit in Aerial, Missile Attacks, IAEA Says」→ <b>12:57:00</b> ClashReport「U.S. Embassies in Riyadh, Baghdad and Doha Targeted by Drones」"
 "→ <b>13:28:31Z</b> Crypto Briefing「<b>Iraq halts oil exports from southern terminals</b>: Reuters」→ 13:30:52Z Greek City Times（IRGC 打沙烏地/UAE 的最早帶秒印次）→ 13:33:27Z Ynetnews「Israel declares energy emergency, shuts down offshore gas platforms」"
 "→ 14:09:22Z Bloomberg（QatarEnergy）→ 14:44:54Z Reuters「Trump restarts Iran war…says leader may have been killed」→ 14:48:40Z Oil &amp; Gas ME「Iraq halts oil exports from <b>all</b> southern terminals」")
rows[0]['impact']=("<b style='color:#ff6b6b'>★<b>本期三次時序量測，有兩次被 reviewer 修正，我都自行複查後接受</b>：</b>"
 "<br>① <b>天然氣 08:50–08:55Z 的第一段脈衝</b>：原稿說它早於最早印次 22–27 分鐘 ⇒ <b>錯，真正最早是 08:59:05Z，所以只早 4–9 分鐘</b>，落在合理的 wire 領先範圍內、不構成「價格領先新聞」的論據。"
 "<br>② <b>天然氣 09:55–10:05Z 的最大段</b>：晚於 08:59:05Z 約 56–66 分鐘。<b style='color:#f0b72f'>　★且 reviewer 指出它與原油<b>同步</b>（CL 09:55Z x7.51、BZ x3.75）⇒ 我原稿「天然氣腿與油腿分離」的說法<b>在最大那一段上不成立</b>；分離只在 08:50–08:55Z 的第一段成立。</b>"
 "<br>③ <b>原油 11:30Z 衝 93.22 那一根（x8.0）</b>：<b style='color:#ff6b6b'>催化<b>未能證實</b>。</b>我原指的 Al Jazeera 11:57:57Z 標題是「Alerts issued as Iran attacks Gulf nations」——<b>不是</b>那條具名的油氣設施宣稱；"
 "具名宣稱最早是 ClashReport <b>13:26:00</b>（秒 :00、依規則㊸ 不作錨點）與 Greek City Times <b>13:30:52Z</b>，<b>晚 116 分鐘</b> ⇒ 依規則㉙ 不能算歸因。"
 "我能找到最接近的帶秒印次是 Türkiye Today 11:24:38Z（早 6 分鐘），但那是天然氣事件不是原油事件。<b>結論：11:30Z 成因待查。</b>"
 "<b style='color:#aaa'><br>★同時誠實揭露一個我沒處理的問題（reviewer 指出）：Section 2／4 的橫斷面終端是 <b>15Z 這根未完成棒</b>（快照時約 10 分鐘），我對 6-C/6-D 的籌碼嚴格執行了規則㊲ 卻沒對橫斷面執行。已在本期標明；下期改為<b>橫斷面一律終止於最後一根完成棒</b>。</b>")
rows.insert(1,{"src":"<b style='color:#ff6b6b'>★兩條我原稿完全漏列、而量級比我引的更大的實體供給事實（reviewer 找到）</b>",
 "view":"① <b>伊拉克停止南部<b>全部</b>出口終端出油</b>（Crypto Briefing 13:28:31Z 引 Reuters；Oil &amp; Gas ME 14:48:40Z；ClashReport 13:48:00）——伊拉克南部出口約 <b>3.3 mb/d</b>，是本期<b>最大且最可查證</b>的實體數量損失。"
  "<br>② <b>以色列關閉離岸氣田、宣布能源緊急狀態、停止對埃及供氣 1.2 bcf/d</b>（Türkiye Today 11:24:38Z／marketscreener 12:34:13Z 引 WSJ／ClashReport 12:52:00／Ynetnews 13:33:27Z）。",
 "impact":"<b style='color:#ff6b6b'>★我引的是 IRGC 的<b>宣稱</b>（沙烏地/UAE 設施），而 reviewer 找到的是<b>已執行的出口停擺</b>（伊拉克、以色列、卡達）。<b>宣稱與執行不是同一級的證據，我用了弱的、漏了強的。</b></b>"
  "<b style='color:#2ecc71'><br>★修正後的供給帳更清楚：<b>卡達（LNG 出口港）＋伊拉克（南部全部原油終端）＋以色列（離岸氣田＋對埃及供氣）＝ 三個國家的出口實際停擺</b>，"
  "外加美軍撤除護航（使復航的保險成本上升）。<b>這才是支撐 WTI +13.43%／Brent +11.05%／天然氣 +4.86% 的東西，而且它同時解釋了為什麼能源股漲 5.6–9.3%</b>（生產者在價漲量限下獲利擴張）。</b>"
  "<b style='color:#aaa'><br>★另兩則同窗事件（僅記錄、未用於歸因，秒數 :00）：ClashReport 12:54:00「Isfahan Nuclear Complex Hit, IAEA Says」、12:57:00「U.S. Embassies in Riyadh, Baghdad and Doha Targeted by Drones」、13:31:00「Air France Suspends Dubai, Tel Aviv and Beirut Flights Through Jan. 4」。</b>"})
# options_structure DVOL 更正
p4['s7_banks']['options_structure']=p4['s7_banks'].get('options_structure','')
rows.append({"src":"<b>★本期新枚舉到的波動率與利率腿（規則㊷）</b>",
 "view":"<code>UVXYUSDT</code>（1.5x 短期 VIX 期貨）<b>+10.920%</b>（$7.93M）｜<code>TMFUSDT</code>（3x 20年期公債）<b>-1.723%</b>（$1.10M）｜<code>TBTUSDT</code>（-2x）<b>+1.107%</b>（$0.41M）",
 "impact":"<b style='color:#2ecc71'>★<b>我宣告的兩個盲區被自己的規則推翻</b>：UVXY 說<b>波動率在週末是被買的</b>（VIX 凍結在 17.69 看不到）；TMF／TBT 兩腿隱含 TLT <b>-0.574%／-0.554%</b>（相差 0.02pp、互相驗證）⇒ <b>長天期殖利率週末上行了幾個 bp</b>。"
  "<b style='color:#aaa'>　簿子薄 ⇒ 只作方向不作量級；但兩腿獨立一致，與我對 SOXL/SOXS 用的是同一套交叉驗證邏輯。</b></b>"})
json.dump(p4,open('/tmp/part4.json','w'),ensure_ascii=False)
print('s7 rows=',len(rows))
