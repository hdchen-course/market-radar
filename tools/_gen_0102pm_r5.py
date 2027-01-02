# -*- coding: utf-8 -*-
"""依獨立對抗 reviewer 的裁決 + 我自行重跑的驗證，改寫受影響段落。"""
import json
p1=json.load(open('/tmp/part1.json',encoding='utf-8'))
p2=json.load(open('/tmp/part2.json',encoding='utf-8'))
p3=json.load(open('/tmp/part3.json',encoding='utf-8'))
p4=json.load(open('/tmp/part4.json',encoding='utf-8'))

# ========== meta 改寫 ==========
p1['meta']['theme']=("週六台北深夜（★美股 1/1 新年假日休市＋1/2–1/3 週末·美東 1/2 10:3x EST·最後交易日＝12/31·下一交易日＝1/4）"
 "——★核心主題＝『獨立 reviewer 打掉我 17 條宣稱裡的 5 條，而最貴的一條是<b>我的頭條</b>：我把本期寫成「能源供給衝擊＋<b>跨資產去槓桿</b>」，"
 "它只用我自己的部位資料就翻了後半句——事件窗內未平倉<b>口數</b>在 18 檔中有 <b>11 檔上升</b>，而且漲最多的正是動最大的（CL +28.03%、SOXL +17.99%、天然氣 +9.92%、BZ +8.74%、<b>黃金 +6.07%</b>）。"
 "去槓桿意味著部位總量收縮，這裡是擴張；而且我在同一份報告裡又說 BTC/ETH「新空開倉」——<b>兩者不能並存</b>。'"
 "★更狠的是它找到一個我<b>完全沒列舉</b>的腿：我宣告「需求破壞」卻從沒印過能源<b>股</b>——<b>XLEUSDT +5.64%、XOMUSDT +6.03%、OXYUSDT +9.33%</b>（全部 TRADING、我自己的規則㊷ 本來就要求枚舉 <code>exchangeInfo</code> 分類全表，983 檔我只用了 35 檔）。能源股漲 5–9% 與「需求破壞」不相容，它是<b>需求無彈性的供給衝擊</b>指紋。"
 "★第三條：我把「荷姆茲宣告關閉」寫成今天兌現的尾部——<b>那是 2026 年 10 月就宣告過、12/31 14:40:23Z 還在重申的舊聞</b>，今天真正新的是<b>四國實體出口設施停擺</b>（QatarEnergy 關 Ras Laffan／伊拉克南部全部終端停出口／以色列關離岸氣田＋停供埃及／IRGC 宣稱打沙烏地 Ras Tanura）。"
 "★第四條：我把 BTC 的 DVOL 基準<b>套到了 ETH 頭上</b>（ETH 12/31 真值是 67.79–68.47 不是 60.05–60.52）⇒「加密隱波在加價」只對 BTC 成立、ETH 幾乎持平。"
 "★第五條：<b>「CL funding 98 分位 ＝ 多頭擁擠」是統計假象</b>——近 120 期有 <b>117 期的 funding 恰好是 0</b>，分位只是在說「funding≠0」。"
 "★而我最強的一條（黃金對升級零反應）通過了它最硬的攻擊，並被它改得更強：<b>不是「沒有流量」，是黃金 OI 本期 +6.07%、成交 $472.7M、量能最大那小時 21.7 倍——流量來了，價格沒動。</b>』")
p1['meta']['regime']={"label":"能源供給衝擊（四國實體出口設施停擺：WTI +13.43%／Brent +11.05%／天然氣 +4.86%／XLE +5.64%／OXY +9.33%）× 風險資產重定價且以新部位進場為主（OI 口數 11/18 上升）× 去槓桿僅見於 14:05Z 單一脈衝","color":"bear"}
p1['meta']['generated_tpe']="2027-01-02 23:4x（台北）"

# ========== Section 0：Tail 結算改寫 + 新增 reviewer 打掉的條目 ==========
rows=p1['s0_backtest']['rows']
rows[0]['actual']=("<b style='color:#ff6b6b'>★<b>結算方式已依獨立 reviewer 的裁決改寫（我自行複查後接受）</b>：我原本把「伊朗宣告荷姆茲關閉」當成今天兌現的那一步——"
 "<b>錯了，那是舊聞</b>。Middle East Eye <b>2026-10-17</b>「IRGC declares Strait of Hormuz closed after tankers hit」、EnergyNow <b>2026-12-31 14:40:23Z</b>「Iran Says Strait of Hormuz Will Remain Closed Until Conditions Are Met」"
 "⇒ 今天的 News18 13:32:28Z／NDTV 14:04:59Z 是<b>重申</b>不是新事件。</b>"
 "<b style='color:#2ecc71'><br>★<b>但尾部確實兌現了，而且是以比「宣告」硬得多的形式——四個國家的實體出口設施同日停擺</b>（這才是「打擊波灣能源基礎設施」那一句的真正內容）：</b>"
 "<br>① <b>卡達</b>：QatarEnergy 關閉 Ras Laffan（全球最大 LNG 出口港）與 Mesaieed、令所有船隻離港（最早帶秒印次 <b>Devdiscourse 08:59:05Z</b>、The Peninsula Qatar 09:01:34Z、scanx 09:04:11Z、Report.az 09:08:14Z）"
 "<br>② <b>伊拉克</b>：<b>南部全部出口終端停止出油</b>（Crypto Briefing <b>13:28:31Z</b> 引 Reuters、Oil &amp; Gas ME 14:48:40Z「Iraq halts oil exports from all southern terminals」）<b style='color:#ff6b6b'>　★這一條我原稿完全沒有，是 reviewer 找到的，而它的實體量級（伊拉克南部約 3.3 mb/d）比我引的 IRGC 宣稱大得多也有據得多</b>"
 "<br>③ <b>以色列</b>：關閉離岸氣田、宣布能源緊急狀態、停止對埃及供氣 1.2 bcf/d（Türkiye Today <b>11:24:38Z</b>、marketscreener 12:34:13Z 引 WSJ、ClashReport 12:52:00、Ynetnews 13:33:27Z）<b style='color:#ff6b6b'>　★這一條我原稿也沒有</b>"
 "<br>④ <b>美軍撤除護航</b>：Reuters 08:22:12Z（Bloomberg 原報）「We cannot guarantee safety」"
 "<br>⑤ <b>沙烏地／UAE</b>：IRGC 宣稱打擊 Jubail／Ras Tanura／Ruwais（<b>最早的具名印次是 ClashReport 13:26:00（秒 :00、依規則㊸ 不作錨點）、Greek City Times 13:30:52Z</b>）")
rows[0]['result']="區間：— ｜ 方向：<b style='color:#ff6b6b'>★尾部兌現，但兌現的是「實體設施停擺」不是「宣告關閉」（我原本的結算理由已撤回）</b>"
rows.insert(3,{"sym":"★【reviewer 打掉·我的頭條後半句】「跨資產去槓桿」",
 "pred_range":"我原稿把本期 regime 寫成「能源供給衝擊 × 需求破壞 × <b>跨資產去槓桿</b>」",
 "pred_dir":"—",
 "actual":"<b style='color:#ff6b6b'><b>被我自己的部位資料打掉。</b>我重跑事件窗（01-01 16Z → 01-02 14Z、1h period）的未平倉<b>口數</b>：<b>18 檔中 11 檔上升</b>，而且漲最多的正是動最大的——"
  "<b>CL +28.034%</b>／<b>SOXL +17.993%</b>／NATGAS +9.921%／BZ +8.744%／QQQ +8.317%／KORU +7.811%／<b>XAU +6.067%</b>／SOXX +6.067%／MSTR +4.885%／NVDA +2.992%／BTC +1.297%；"
  "下降者少且幅度小：SOL -0.613／XAG -0.614／SPY -0.856／XPT -1.304／ETH -1.731／COPPER -2.020／EWY -4.861%。</b>"
  "<b style='color:#aaa'>　（reviewer 報 12/19 上升，我自己的窗得 11/18；端點與標的清單略異，<b>結論相同</b>。）</b>",
 "result":"區間：— ｜ 方向：<b style='color:#ff6b6b'>❌ REFUTED —— 去槓桿意味部位<b>收縮</b>，這裡是<b>擴張</b>；且與我同篇的「BTC/ETH 新空開倉」自相矛盾。已改寫為「<b>以新部位進場為主</b>」，去槓桿的描述<b>只保留給 14:05Z 那單一脈衝</b>。</b>"})
rows.insert(4,{"sym":"★【reviewer 找到·我完全沒列舉的一條腿】能源「股」",
 "pred_range":"我宣告「需求破壞」，證據是銅 -0.81%＋貴金屬全跌",
 "pred_dir":"—",
 "actual":"<b style='color:#ff6b6b'>我從頭到尾沒有印過能源股。依規則㊷ 我自己列印 <code>exchangeInfo</code> 分類全表複查：<b>983 檔</b>（COIN 706／EQUITY 224／HK_EQUITY 18／COMMODITY 10／KR_EQUITY 8／PREMARKET 4／FX 4／TW_EQUITY 4／INDEX 3／CN_EQUITY 2），而我只用了 35 檔。</b>"
  "<b style='color:#2ecc71'><br>實測（全部 TRADING）：<b>OXYUSDT +9.325%</b>（$2.39M）、<b>XOMUSDT +6.026%</b>（$1.40M）、<b>XLEUSDT +5.642%</b>（$1.84M）、CVXUSDT／EQTUSDT 亦存在。</b>"
  "<b style='color:#ff6b6b'><br>★<b>能源股漲 5.6–9.3% 與「需求破壞」不相容</b>——需求破壞會同時壓低能源股的量價假設。這是<b>需求無彈性的供給衝擊</b>指紋（價格上升、數量受限、生產者獲利擴張）。</b>"
  "<b style='color:#f0b72f'><br>★同時清掉兩個我宣告過的盲區：<b>TMFUSDT（3x 20年期公債）-1.723%</b> 與 <b>TBTUSDT（-2x）+1.107%</b> ⇒ 隱含 TLT <b>-0.574%／-0.554%</b>（兩腿相差 0.02pp、互相驗證）⇒ <b>長天期殖利率週末確實上行了幾個 bp，「公債腿本週前半失明」是錯的</b>；"
  "<b>UVXYUSDT +10.920%</b>（$7.93M）⇒ 波動率在週末是被買的，而 VIX 凍結在 17.69 看不到這件事。</b>",
 "result":"區間：— ｜ 方向：<b style='color:#ff6b6b'>❌ 我的「需求破壞」框架已改寫；規則㊷ 第三次咬到我（前兩次是原油永續、SOXX 永續）</b>"})
rows.insert(5,{"sym":"★【reviewer 打掉】Kalshi「史上最大地緣升級只動了 1 美分」＋「$0.92 門檻未達」",
 "pred_range":"事前宣稱⑤：眾數 ≥$0.92 ＝ 上行有資訊；且（12/30 自訂）須同報<b>最後一筆與眾數</b>",
 "pred_dir":"—",
 "actual":"<b style='color:#ff6b6b'><b>兩個錯。</b>(1) <b>基準日錯</b>：我拿 01-01（假日）的 $0.90 當基準得出「只動 1 美分」。以<b>最後一個交易日 12/31</b> 為基準：當日眾數 <b>$0.88</b>（n=232）、最後一筆 $0.90 ⇒ 到現在是 <b>+4 美分（眾數）／+2 美分（最後一筆）</b>。且 12/31 日內路徑顯示重定價發生在美股時段（13Z $0.88 n=55 → 15Z $0.89 → 16Z $0.90）。"
  "(2) <b>門檻其實已達成</b>：我自行重抓後最新三筆是 <b>$0.9200 @15:26:23.799254Z／15:24:44.679524Z／15:10:06.371068Z</b>，14Z 眾數 <b>$0.92（9/13）</b>、15Z 三筆全 $0.92。我原稿寫的「最後一筆 $0.91 @14:59:43Z」只是<b>快照過舊</b>。</b>"
  "<b style='color:#aaa'><br>　而我用「n 僅 13」去否定那個 $0.92 ＝ <b>事後加的判準</b>，我事前寫的判準裡沒有這一條 ⇒ 依規則不得用它推翻自己的事前宣稱。</b>",
 "result":"區間：<b style='color:#2ecc71'>★門檻達成（最後一筆＋14/15Z 眾數 $0.92）</b> ｜ 方向：<b style='color:#ff6b6b'>❌ 我的「無資訊」裁決與「只動 1 美分」敘事<b>雙雙撤回</b></b>"})
rows.insert(6,{"sym":"★【reviewer 打掉】「加密隱波本期在加價」（DVOL）",
 "pred_range":"我寫：BTC DVOL 62.72／ETH 67.55，相對「12/31 20–23Z 的 60.05–60.52」為上升約 +2.2 點",
 "pred_dir":"—",
 "actual":"<b style='color:#ff6b6b'><b>我把 BTC 的基準套到了 ETH 頭上。</b>我自行重抓 Deribit hourly 確認：<b>ETH 12/31 20–23Z 的真值是 67.79–68.47</b>（BTC 才是 60.05–60.52）。正確讀數：<b>BTC 60.38 → 63.14 ＝ +2.76 點（確實上升）</b>；<b>ETH 68.28 → 68.63 ＝ +0.35 點（幾乎持平）</b>。</b>"
  "<b style='color:#2ecc71'><br>★而且兩條序列的<b>高點都在 01-01 23Z–01-02 00Z</b>（BTC 高 64.52、ETH 12/31 21Z 高 68.47）＝ 對應「最高領袖可能被擊斃」的傳聞，<b>今天的三件升級（撤護航／Ras Laffan／IRGC 打沙烏地）沒有把隱波推上新高</b>。"
  "⇒ 更正後的結論<b>反而支持</b>我的主軸：<b>沒有人在為今天的升級搶買保護。</b></b>",
 "result":"區間：— ｜ 方向：<b style='color:#ff6b6b'>❌ REFUTED（跨資產基準錯置）</b>，但更正後結論更強"})
rows.insert(7,{"sym":"★【reviewer 打掉】「CL funding 98 分位 ＝ 多頭極度擁擠」",
 "pred_range":"事前宣稱⑫ 以 funding 分位判擁擠度",
 "pred_dir":"—",
 "actual":"<b style='color:#ff6b6b'><b>分位在這個分布上沒有鑑別力。</b>我自行拉 500 期 <code>fundingRate</code> 複查：<b>CLUSDT 近 120 期有 117 期（97.5%）的 funding 恰好是 0.000000%</b>（500 期中 342 期為零、151 負、僅 7 正）。"
  "在一個有 97.5% 並列值的分布上，任何非零值都會落在 98 分位——<b>它只是在說「funding≠0」</b>。同型：NATGAS 近 120 期 <b>120/120 為零</b>、COPPER 80.8%、SPY 77.5%、XAU 59.2%。"
  "<b>而 BTC／ETH 在 500 期中零值 ＝ 0 ⇒ 它們的 funding 分位是有效的、TradFi 永續的不是。</b></b>"
  "<b style='color:#2ecc71'><br>★正確的講法改為<b>絕對水位</b>：CLUSDT 在 <b>01-02 12:00Z 結算 +0.143731%</b>，<b>等於 500 期的最大值</b>（且 04Z／08Z 兩期仍是 0 ⇒ 是尖峰不是持續）。"
  "多頭在 11:30Z 那根衝高時付出了樣本內最高的資費——<b>這個結論存活，但它的證據是水位不是分位</b>。</b>",
 "result":"區間：— ｜ 方向：<b style='color:#ff6b6b'>❌ 分位論證 REFUTED</b>／<b style='color:#2ecc71'>✅ 擁擠結論以絕對水位存活</b>"})
rows.insert(8,{"sym":"★【reviewer 打掉】11:30Z 油價衝 93.22 的催化歸因",
 "pred_range":"我指給它 IRGC 打擊沙烏地 Jubail／Ras Tanura，並自評 PLAUSIBLE",
 "pred_dir":"—",
 "actual":"<b style='color:#ff6b6b'><b>連 PLAUSIBLE 都不該給。</b>我引的 Al Jazeera 11:57:57Z 標題是「Alerts issued as Iran attacks Gulf nations」——<b>不是</b>那條具名的油氣設施宣稱。該宣稱最早的印次是 ClashReport <b>13:26:00</b>（秒 :00、依我自己的規則㊸ 不得作錨點）與 Greek City Times <b>13:30:52Z</b>"
  "⇒ 比 11:30Z 那根晚 <b>116 分鐘</b>。依規則㉙ 這不能算歸因。</b>"
  "<b style='color:#aaa'><br>　我能找到最接近 11:30Z 的帶秒印次是 Türkiye Today <b>11:24:38Z</b>「Israel suspends operations at gas fields」（早 6 分鐘），但那是天然氣事件不是原油事件 ⇒ <b>11:30Z（x8.0、+1.75%、高 93.22）的成因列為未能證實。</b></b>",
 "result":"區間：— ｜ 方向：<b style='color:#ff6b6b'>❌ REFUTED，改寫為「成因未能證實」</b>"})
rows.insert(9,{"sym":"★【reviewer 打掉】14:05Z 脈衝「20 檔全部下跌」",
 "pred_range":"我寫「20 檔互不相關的永續同時爆量且全部下跌」",
 "pred_dir":"—",
 "actual":"<b style='color:#ff6b6b'><b>「全部」是錯的，而且錯在我自己清單的第二項。</b>我複查 XPDUSDT 14:05Z 那根：<b>O 942.17 → C 942.86 ＝ +0.0732%（上漲）</b>（我原本用的是 14:00收盤→14:10收盤 ＝ -0.0563%，口徑不同）⇒ 正確描述是 <b>19 跌 1 漲</b>。</b>"
  "<b style='color:#f0b72f'><br>★另外兩點我也接受：(a) <b>QQQ 的 x1.97 不該放進標題寫「同時爆量」的清單</b>（那是接近中位數的一根）；(b) <b>XAU 的 x10.04 低於它自己的 p99（13.29）</b>，而黃金在本視窗的真正最大倍數是 01-01 20:50Z 的 x121.10 ⇒ 「連黃金都被賣」這句<b>不能靠 x10.04 撐</b>，要靠的是同一根的價格與 OI，而那兩個量都很小（-0.05%／-0.13%）。</b>"
  "<b style='color:#2ecc71'><br>★<b>但脈衝的「形狀」本身存活且已加固</b>：XPT x327.75 與 ETH x42.20 確實是整個 1,477–1,488 根 5m 視窗的最大值；"
  "我另做的跨窗長檢驗（5 組視窗定義）顯示 BTC／ETH／XAU／XAG／SOL 的 OI 口數 <b>25/25 全為負</b>，而 XPT 的符號<b>不穩健</b>（+1.205／+1.205／-0.102／+0.071／+0.058%）⇒ 依規則㊶(ii) XPT 的 OI 方向作廢。</b>",
 "result":"區間：— ｜ 方向：<b style='color:#ff6b6b'>❌「全部下跌」與倍數敘事 REFUTED</b>／<b style='color:#2ecc71'>✅ 脈衝的同步性與 OI 收縮（5 檔 ×5 窗）存活</b>"})
json.dump(p1,open('/tmp/part1.json','w'),ensure_ascii=False)
print('part1 rewritten, s0 rows=',len(p1['s0_backtest']['rows']))
