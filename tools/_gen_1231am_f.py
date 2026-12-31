#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-31-am（part F：s2 / s3 / s4 / s5 依裁決重寫）。"""
import json, pathlib

OUT = pathlib.Path(__file__).resolve().parents[1] / "data" / "2026-12-31-am.json"
R = "#ff6b6b"; G = "#2ecc71"; Y = "#f0b72f"; GR = "#aaa"


def b(t, c=None):
    return f"<b style='color:{c}'>{t}</b>" if c else f"<b>{t}</b>"


d = json.load(open(OUT))

# ========== s2 Regime 重寫 ==========
d["s2_regime"]["rows"] = [
    {"dim": "核心變數", "content": (
        b("★本期的核心變數被獨立 reviewer 改掉了：不是紀要，是 AI／半導體的全日去評價。", R)
        + "證據（我自行用 5m 複核）：SPY 在紀要前（18:55Z）已 -1.0279%、收盤 -0.9046% ⇒ 紀要之後回升 +0.1246pp；^VIX 紀要前 +9.7749%、收盤 +8.1672% ⇒ 波動率在紀要後反而下降。"
        + b("逐檔指紋：跳空全部打平或翻正、跌幅全在盤中逐步流失（NVDA +0.1998／-2.6498、MU +0.5517／-2.5214、AVGO +0.4447／-1.5159、CRWV +0.3011／-4.9620、AMD +0.5671／-1.3770）。", G)
        + "一手印次：Reuters 12/31 00:03:00Z「Stocks drop as AI uncertainty mounts」、BigGo 12/30 21:55Z「Nvidia Drops 2.5% as AI Chip Competition Fears Spread」。"
        + b("紀要（19:00Z）重定價的是利率：US5Y +4.6bp（曲線最大）＞ 2Y +2.9 ＞ 10Y +2.0 ＞ 30Y +1.7bp ＝ 腰部領漲 ＝「2027 再升息」的指紋；Kalshi 1 月升息盤前最後一筆 $0.87 @18:59:17Z → 12/31 回到 $0.88。", Y))},
    {"dim": "短期（1-5 日）", "content": (
        b("三條互不相干的線同時跑：", Y)
        + "①" + b("美股線") + "——AI/半導體全日流失（SOXX -1.5360%、SMH -1.5517%、NVDA -2.4552%），11 大類無一上漲，IWM -1.5492% 跌最多；"
        + "②" + b("資安線") + "——CIBR +3.0338%／HACK +3.6992%，12/12 具名成分股全紅第二日，與大盤完全脫鉤；"
        + "③" + b("加密線", R) + "——漲幅 100% 在 16:00 EST 收盤後，"
        + b("而且首腿（21:10Z 起，5m 量能跳到前幾根的 4.4 倍）早於新聞印次 33 分鐘 ⇒ 首腿驅動待查，22:10Z 那根（量能 11,469 ＝ 約 9 倍）才與 CoinDesk 21:43:03Z 的印次相容。", R))},
    {"dim": "中期（1-4 週）", "content": (
        b("政策生效日 ＝ 2027/1/1（五），而 1/1–1/3 美股不開市 ⇒ 真正的定價日是 1/4（一）。", R)
        + "兩件硬生效：晶片出口管制法（川普 12/27 不簽署、讓其自動生效；CBS 12/30 21:40:00Z）＋ 五角大廈中國磁鐵禁令。"
        + b("中國已表態：Bloomberg 12/30 23:38:35Z「China Set to Start With Measured Retaliation Over US Chip Curbs」——「measured」是關鍵字。", Y)
        + b("⇒ 跨三個日曆日的無交易窗，所有消息會壓縮到 1/4 開盤一次反映。", R))},
    {"dim": "長期（1-12 月）", "content": (
        "Fed 路徑已轉為「再升息」（紀要：more hikes ahead, some open to bigger moves）；"
        + b("本期的曲線形狀（腰部 US5Y 領漲）正是市場對「2027 升息」而非「長期通膨失控」的定價。", G)
        + "實質利率 DFII10 2.89%（12/29，+2bp）是貴金屬的主要對手盤——"
        + b("這條本期有一手機制印次：Reuters 12/30 20:03:46Z「Gold wallows at five-week low on Fed's hawkish tilt, dollar strength」，而 GC=F 收 3,533.60 的確是 5.7 週新低（上一次更低的收盤是 2026-11-20 的 3,515.40）。", G)
        + "　尾部：JP30Y 4.138%（+5.6bp，連二日 G4 長端最大）、JP10Y 2.791%（距 3.00% 僅 20.9bp）⇒ carry trade 平倉風險仍在累積。")},
    {"dim": "Regime 判定", "content": (
        b("『AI 去評價 × 利率腰部重定價，而信用與債券波動都不背書』", R)
        + "：股票波動升（VIX +8.1672%／VXN +6.1723%／VIX9D +13.1499%）× 債券波動降（MOVE -0.557%）× 信用四日收斂（HY 3.51、IG 0.96 不動）× 廣度交叉三條腿同步擴大"
        + "（.SPX -5.00→-15.35、^DJI -24.23→-79.39、" + b("^IXIC -546.95→-592.75 且收盤已跌破 MA50", R) + "）。"
        + b("這不是系統性 risk-off（HY+IG 未齊飆），是 AI 估值腿的局部去槓桿；而加密在這個 regime 之外自走一條由協議層消息驅動、且首腿早於新聞的線。", Y))},
]

# ========== s3 共識 vs Reality 重寫 ==========
d["s3_consensus"]["rows"] = [
    {"theme": b("「鷹派紀要造成 12/30 大跌」——這是我自己的原始宣稱，已被打掉", R),
     "expect": "紀要 19:00Z 全鷹 ⇒ 指數在紀要後下殺、VIX 在紀要後跳升",
     "actual": (b("紀要前（18:55Z）SPY 已 -1.0279%、QQQ -1.0027%、SOXX -1.5932%、VIX 已 +9.7749%；收盤分別 -0.9046%／-0.7544%／-1.5360%／+8.1672% ⇒ ", R)
                + b("SPY 與 QQQ 都「收在紀要前的水位之上」，VIX 在紀要後是下降的。", R)
                + "當日低點全在 19:35Z 且只比紀要前再低 0.21–0.63pp，並被完全收復。"),
     "mispricing": b("★這條是本期最大的自我錯價：我把一場盤前就跌完的 AI 去評價，整個歸因給了一個事後的事件。正確的宣稱更強也更可檢驗——紀要重定價的是利率（US5Y +4.6bp 為曲線最大），不是股票。", G)},
    {"theme": "鷹派紀要 ⇒ 債券波動應該跳升",
     "expect": "「2027 要再升息、有人願意更大步」⇒ MOVE 應同步跳升",
     "actual": "US5Y 4.916%（+4.6bp）／US2Y 4.868%（+2.9bp）／US10Y 5.076%（+2.0bp）／US30Y 5.488%（+1.7bp）都動了，但 " + b("MOVE 88.6419（-0.557%，確認為 16:17:15 EST 的收盤後新鮮列；12/29 收盤更正為 89.14）", R),
     "mispricing": b("殖利率「水位」動了、波動率「保險」沒動 ⇒ 市場認為方向確定但路徑不確定性沒增加。可檢驗：若市場是對的，MOVE 在 1/4 政策定價日仍應低於 90；若錯了，MOVE 會補跳。", Y)},
    {"theme": "資安腿是一次性事件溢價",
     "expect": "12/29 的事件溢價應在第二日消退",
     "actual": "CIBR +3.0338%（超額 +3.9384pp）、HACK +3.6992%（+4.6038pp）、SECZ -3.9773%；12/12 具名成分股再度全紅（S +7.7365／RPD +5.0088／NET +4.8976／OKTA +4.7629／TENB +4.6547／QLYS +3.8768／ZS +3.6362／CRWD +3.4090／CHKP +3.2787／FTNT +3.2739／PANW +2.9958／AKAM +2.7213）",
     "mispricing": (b("溢價未消退反而擴大，且 ETF 層的 65% 跳空遮住了個股層的分裂：", Y)
                    + b("CRWD 99% 在跳空（+3.371／+0.037）、AKAM 跳空為正而盤中為負（+3.139／-0.405）；但 S（+2.980／+4.619）、RPD（+1.933／+3.017）、OKTA、NET 以盤中為主。", G)
                    + b("⇒ 不能一句「65% 在跳空」帶過；盤中買盤確實存在，只是集中在中小型標的。", Y)
                    + "同日放大器（盤中，非盤前）：Barron's 12/30 15:38Z、Seeking Alpha 12/30 18:49:28Z「Qualys +6% after reported Google breach」、S3 Partners via TradingView 12/30 23:22:50Z「cyber longs up nearly $1B」。"
                    + b("★跳空本身仍為「隔夜重定價、成因待查」——reviewer 提議的 Wyoming 緊急狀態其最早印次是 12/28–12/29（BleepingComputer 12/29 16:32:43Z、ABC News 12/29 19:04:43Z），是前一日的事件，不能解釋 12/30 的盤前跳空。", R))},
    {"theme": b("「地緣升級被庫存壓過」——我的油價宣稱，量級與盤別都錯了", R),
     "expect": "原宣稱：WTI -1.51%，地緣升級輸給 EIA 建庫",
     "actual": (b("★更正：WTI 12/30 結算 76.36（12/29 收 78.93）＝ -3.2560%，不是 -1.508%。", R)
                + "我那個 77.74 是 12/31 的 Globex 盤中價，被我拿去和 12/29 的收盤相比 ＝ 跨盤別比較。"
                + b("而我自己引的 Reuters 19:49:48Z 標題就寫「Oil down 3%」——我引了一個與我數字矛盾的來源卻沒發現。", R)
                + "<br>" + b("更重要的是結論要改：地緣沒有「輸」，它贏了隔夜——WTI 76.36 → 78.49（12/31 現價）＝ +2.7894%，時間上與 NYT 12/31 00:28:42Z、Guardian 12/31 01:36:00Z 吻合。", G)
                + "<br>Brent：v8 日線 12/29 C 89.37 → 12/30 C 87.03（-2.619%），但 v7 的 previousClose 回 87.18 ⇒ "
                + b("前月合約轉倉（2 月 Brent 到期）污染 ⇒ 本週任何 Brent 百分比皆不可用，標為未能證實。", R)),
     "mispricing": b("正確敘事：EIA 建庫主導 12/30 盤中（-3.26%），地緣主導隔夜（+2.79%）。現價仍幾乎沒有 Hormuz 斷流的風險溢價——疲乏本身就是最大的錯價。", R)},
    {"theme": b("「黃金沒漲 ⇒ 加密不是避險買盤」——我的反向檢查方法錯了", R),
     "expect": "原宣稱 C7：GLD -0.620% ⇒ 地緣避險解釋被否證",
     "actual": (b("★我用現貨盤資料去檢驗一個盤後假說。", R)
                + "在與 BTC 漲幅對齊的窗（12-30 20Z → 12-31 02Z）內，黃金其實是" + b("漲的", R)
                + "：XAU-perp 3,528.07 → 3,541.32 ＝ +0.376%、XAG +0.395%、銅 +0.802% ⇒ " + b("「符號」完全沒有否證避險說。", R)
                + "<br>" + b("真正能否證它的是量級：同窗 BTC +5.53% vs 黃金 +0.376% ＝ 14.7 倍不對稱 ⇒ 黃金不可能是這個定價管道。", G)),
     "mispricing": b("更正後的否證反而更乾淨：不是「黃金沒漲」（它漲了），而是「黃金的量級撐不起這個解釋」——這正是我自己鐵則裡的『量級對得上嗎』。我拿錯盤別的資料差點用一個錯的理由得到一個對的結論。", Y)},
    {"theme": "F&G 跳 +9 ⇒ 恐懼結束",
     "expect": "單日 10→19 是情緒反轉",
     "actual": "19 仍在 " + b("Extreme Fear") + " 區；" + b("且印次 12-31 00:00Z ＝ 在 BTC 漲完之後 ⇒ 它是結果不是原因", R)
               + "｜同時 Deribit DVOL：BTC 57.68／ETH 65.38（印次 12-31 02Z）",
     "mispricing": b("消退≠反轉；而且這個讀數是「漲完之後」的，不構成關於 12/30 的獨立證據。", Y)},
    {"theme": "半導體腿已止穩",
     "expect": "MU 連七跌後 12/29 翻正 ⇒ 記憶體腿落底",
     "actual": "MU -1.9836%（跳空 +0.5517／盤中 -2.5214）、NVDA -2.4552%、SOXX -1.5360%、SMH -1.5517%、EWY -0.9050%",
     "mispricing": b("12/29 的翻正是單日反彈不是落底；且 1/1 晶片管制法生效與中國 measured retaliation 的印次（21:40Z／23:38:35Z）都在收盤之後 ⇒ 完全沒被 12/30 收盤定價，1/4 才是定價日。", R)},
]
d["s3_consensus"]["alert"] = (
    b("★最大 Mispricing（更正版）：殖利率的「水位」被紀要推動了，但波動率的「保險」沒有。", R)
    + "　US5Y 4.916%（" + b("+4.6bp ＝ 整條曲線最大") + "）＞ US2Y +2.9bp ＞ US10Y +2.0bp ＞ US30Y +1.7bp ＝ 腰部領漲，"
    + "這正是「2027 要再升息」該有的形狀，所以" + b("紀要確實有被定價——只是定在利率上，不在股票上。", G)
    + "　而 " + b("MOVE 88.6419（-0.557%）") + "（已確認為 16:17:15 EST 的收盤後新鮮列，非停滯列）、"
    + b("HY OAS 連四個交易日收斂至 3.51、IG 四日釘在 0.96、VIX 在紀要後反而下降 1.4646pp。", Y)
    + "<br>" + b("★而我原本掛在這個分裂上的那句因果（「鷹派紀要砸了股票」）已被獨立 reviewer 用「紀要前一分鐘的指數水位」整條打掉，我也自行複核確認：", R)
    + "SPY 紀要前 -1.0279% → 收盤 -0.9046%、QQQ -1.0027% → -0.7544% ⇒ " + b("兩者都收在紀要前水位之上。", R)
    + "<br>" + b("兩種解釋互斥且都可檢驗：", G)
    + "（a）股票的跌與紀要無關（AI 去評價），紀要只動利率 ⇒ 預期 1/4 的主導變數是晶片管制法與中國回應，而非 Fed；"
    + "（b）紀要的股票衝擊只是被日內買盤吸收、將在 1/4 兌現 ⇒ 預期 1/4 開盤 VIX ≥20 且 MOVE 補跳過 90。"
    + b("★caveat：FRED 的 HY/IG 是 T+1，最新一筆是 12/29，完全不含 12/30 ⇒ 「信用沒動」這句本期只能用同日的 HYG -0.2622%／JNK -0.2847% 當『補強』而非『替代』", R)
    + "（它們是價格不是利差、且含存續期，同日 TLT -0.3524%；兩者僅跌 SPY 跌幅的 29%／31%、IWM 跌幅的 17%／18%）。"
)

# ========== s4：更正受影響的列 ==========
for row in d["s4_matrix"]["rows"]:
    a = row["asset"]
    if a.startswith("COPPER"):
        row["asset"] = "銅 HG=F（★COMEX 12/30 結算）"
        row["chg"] = "+1.0134%"
        row["driver"] = (b("★口徑更正（我自己的 commodity_venue 鐵則）：原本用的 +1.340% 是幣安永續 24h，被隔夜污染；COMEX 當盤為 +1.0134%（5.378→5.4325）。", R)
                         + b("工業買盤成立；但配對量仍打臉傳導：SI=F -2.0884% 輸 GC=F -0.8585% 達 1.2299pp。", Y))
    elif a == "SPY":
        row["driver"] = (b("★更正：不可歸因於紀要。", R) + "紀要前（18:55Z）已 -1.0279%，收盤 -0.9046% ⇒ 紀要之後回升 +0.1246pp。"
                         + b("真正的驅動是全日型 AI/半導體去評價（Reuters 12/31 00:03:00Z「Stocks drop as AI uncertainty mounts」）。", G)
                         + "跳空 +0.0204%／盤中 -0.9247%。")
    elif a.startswith("XAU"):
        row["driver"] = (b("已查證且有一手機制：", G) + "Reuters 12/30 20:03:46Z「Gold wallows at five-week low on Fed's hawkish tilt, dollar strength」。"
                         + b("GC=F 收 3,533.60 ＝ -0.8585%，確為 5.7 週新低（上一次更低的收盤是 2026-11-20 的 3,515.40，我已獨立核對）。", G)
                         + b("★DXY 更正後支持這條：12/30 收 106.98 vs 12/29 106.81 ＝ +0.159%（我原本的 -0.0093% 是 12/31 漂移，會錯誤地否證 Reuters 的機制）。", R))
    elif a.startswith("GLD"):
        row["driver"] = ("同上｜" + b("★更正：這條原本被我當成「加密避險說」的反證，但方法錯了——在與 BTC 漲幅對齊的盤後窗內黃金其實是漲的（XAU-perp +0.376%）。真正的否證是量級（BTC +5.53% vs 金 +0.376% ＝ 14.7 倍），不是符號。", R))
    elif a.startswith("XAG"):
        row["chg"] = "-2.0884%（SI=F，COMEX 當盤）"
        row["driver"] = (b("連續第四期無法定性（但口徑已修正為 COMEX）：", R)
                         + "HG=F +1.0134%（工業買盤成立）而 SI=F -2.0884%、輸 GC=F 1.2299pp ⇒ 工業腿否證；跟金方向對但量級錯 2.43 倍 ⇒ 貨幣腿不完整。"
                         + b("★但須加一條 scope：在盤後對齊窗內白銀其實有回應（+0.395%，與金 +0.376% 同量級）⇒「沒回應銅的買盤」只適用於 12/30 現貨盤，不適用於隔夜。", Y))
    elif a.startswith("SLV"):
        row["driver"] = "同上｜輸 GLD 1.1601pp（ETF 口徑）／輸 GC=F 1.2299pp（期貨口徑）"
    elif a.startswith("SOXX"):
        row["driver"] = ("跳空 +0.6644%／盤中 -2.1859% ⇒ 跌幅全在盤中，但" + b("紀要前（18:55Z）已 -1.5932%、收盤 -1.5360% ⇒ 紀要之後反而回升 0.0581pp ⇒ 不可歸因於紀要，是全日流失。", R)
                         + "量能 16,737,339。" + b("MA50 144.8260 ＜ MA200 163.8234，缺口 -18.9974（★更正：我原本的 -18.28 是 12/29 的值被標成 12/30——規則㉒第二次踩到，已用 v7 的 12/30 收盤補齊）。", R))
    elif a == ".SPX":
        row["driver"] = "死亡交叉第二日，MA50 7,386.6828 ＜ MA200 7,402.0292 ⇒ 缺口 -15.3464（T-1 -5.0003，擴大 3.069 倍）"
    elif a == "^DJI":
        row["driver"] = b("死亡交叉缺口 -24.2346 → -79.3855（擴大 3.276 倍），距上期門檻 -100 剩 20.61 點", Y)
    elif a == "^IXIC":
        row["driver"] = (b("★reviewer 補上的第三條腿：MA50 24,766.858 ＜ MA200 25,359.610，缺口由 -546.95 擴大到 -592.75，且收盤 24,729.82 已跌破 MA50。", R)
                         + "｜另：死亡交叉敘事在 12/30 盤前就已公開（24/7 Wall St 12/30 12:03:00Z「The S&P 500 and the Dow Just Flashed Death Crosses on the Same Day」）⇒ 不是事後解讀。")
    elif a.startswith("NVDA"):
        row["driver"] = (b("已查證且時間軸相符：", G) + "全日型 AI 競爭疑慮（BigGo 12/30 21:55Z「Nvidia Drops 2.5% as AI Chip Competition Fears Spread」）；跳空 +0.1998%／盤中 -2.6498% ⇒ 開盤打平、全日流失。"
                         + b("1/1 晶片管制法（CBS 21:40:00Z）與中國 measured retaliation（Bloomberg 23:38:35Z）印次都在收盤後 ⇒ 是 1/4 的風險、不是 12/30 的原因。", R))
    elif a.startswith("CRWV"):
        row["driver"] = (b("AI 基建信用個股本期跌最深（跳空 +0.3011／盤中 -4.9620 ⇒ 100% 在盤中）", R)
                         + "｜信用面未背書：HY OAS 連四個交易日收斂、IG 四日不動（T+1，不含 12/30）；同日代理 HYG -0.2622%／JNK -0.2847%")
d["s4_matrix"]["rows"].append({
    "rank": "43", "asset": "WTI 原油（★12/30 結算）", "chg": "-3.2560%",
    "st": "（未自算 ST）",
    "driver": (b("★最大的一條更正：我原本寫 -1.508%，那是拿 12/31 的 Globex 盤中價（77.74）去比 12/29 的收盤。真值 ＝ 12/29 收 78.93 → 12/30 結算 76.36 ＝ -3.2560%。", R)
               + b("機制已查證：EIA 原油庫存 +5M 桶（週結 12/25，印次 12/30 15:30:36Z，TradingView／Seeking Alpha 同分鐘）、WSJ 16:11Z「Large Weekly Increase」、Reuters 19:49:48Z「Oil down 3% as US inventories rise」。", G)
               + b("組成（reviewer 補）：Cushing -0.039M（前期 +1.218M，Newsquawk 15:50Z）、煉廠開工 -225,000 b/d（Oil & Gas Journal 19:32:34Z）；另有具名異見 Alhajji Substack 12/30 23:42:18Z「A 5-Million-Barrel Head Fake」。", Y)),
    "leg_tag": "商品·供需主導",
})
d["s4_matrix"]["rows"].append({
    "rank": "44", "asset": "WTI 原油（12/31 隔夜至今）", "chg": "+2.7894%（76.36 → 78.49）",
    "st": "（未自算 ST）",
    "driver": (b("★結論更正：地緣沒有「輸」，它贏了隔夜。", G)
               + "時間上吻合 NYT 12/31 00:28:42Z「Trump Weighing New Round of Major Strikes Against Iran」、Guardian 12/31 01:36:00Z「Houthis claim attacks on Saudi ports, airport and power station」。"
               + b("正確敘事 ＝「EIA 主導 12/30 盤中、地緣主導隔夜」，而不是「地緣被壓過」。", G)),
    "leg_tag": "商品·地緣",
})

# ========== s5：更正受影響的 risk/setup ==========
d["s5_risk"]["risks"][1] = {
    "risk": b("殖利率水位動了、債券波動沒動；而股票的跌根本不是紀要造成的", R),
    "prob": "高（已發生，尚未解決）",
    "impact": (b("紀要確實重定價了利率：US5Y 4.916%（+4.6bp ＝ 曲線最大）＞ 2Y +2.9 ＞ 10Y +2.0 ＞ 30Y +1.7bp ＝ 腰部領漲 ＝「2027 再升息」。", G)
               + b("但它沒重定價股票：SPY 紀要前 -1.0279% → 收盤 -0.9046%、QQQ -1.0027% → -0.7544%、VIX +9.7749% → +8.1672%（我自行用 5m 複核）。", R)
               + b("也沒重定價波動保險與信用：MOVE 88.6419（-0.557%，16:17:15 EST 新鮮列）、HY OAS 連四個交易日收斂至 3.51、IG 四日釘在 0.96。", Y)
               + b("★caveat：FRED T+1，最新 12/29 不含紀要反應；同日只能用 HYG -0.2622%／JNK -0.2847% 補強（價格非利差、含存續期，TLT 同日 -0.3524%）。", R)),
    "assets": "全市場（US5Y/MOVE/VIX/HY/IG）", "severity": 4,
}
d["s5_risk"]["risks"][2]["impact"] = (
    b("已查證的升級清單：", R) + "NYT 12/31 00:28:42Z「Trump Weighing New Round of Major Strikes Against Iran」｜Haaretz 12/30 21:14:00Z「Israel on high alert…possible renewed U.S. offensive in Iran」｜"
    + "JPost 12/30 19:10:53Z「Trump convenes high-level meeting on Iran」｜Guardian 12/31 01:36:00Z「Houthis claim attacks on Saudi ports, airport and power station」｜Gulf News 12/30 14:16:04Z「another tanker is struck in Strait of Hormuz」。"
    + b("★結論已更正：12/30 盤中是 EIA 建庫主導（WTI -3.2560% 至 76.36），但隔夜是地緣主導（76.36 → 78.49 ＝ +2.7894%）⇒ 不是「地緣被壓過」，是兩者分盤別各自主導。", G)
    + b("風險仍在：$78.49 相對於「Hormuz 可能斷流 ＋ 美國可能對伊朗動武」這個組合，風險溢價依然極薄。", R))
d["s5_risk"]["risks"].append({
    "risk": b("我自己的方法風險：視窗長度由 API 預設值決定，而視窗長度會翻轉我自己的作廢規則", R),
    "prob": "已發生（本期）",
    "impact": (b("我宣稱「openInterestHist 本期只回 30 根」——實測帶 limit=500 回 500 根（12-10 07Z..12-31 02Z）；我只是沒帶 limit、吃了預設 30。", R)
               + b("後果：改用宣稱原本寫的 40 根後，BTC 窗起分位 81.4 → 63.4、ETH 15.2 → 57.7，兩者都落回我自訂的 30–70 合格帶內 ⇒ 我上期寫下的「起點效應作廢」規則，本期是被我選錯的視窗長度觸發的。", R)
               + b("已寫死規則㉘：任何「某 endpoint 只回 N 筆」的宣稱必須先顯式帶 limit 測過上限；視窗長度必須事前宣告並附理由。", G)),
    "assets": "所有籌碼型宣稱（BTC/ETH OI × taker）", "severity": 3,
})

for s in d["s5_risk"]["setups"]:
    if s["asset"] == "WTI":
        s["price"] = "76.36（12/30 結算）／78.49（12/31 現價）"
        s["pattern"] = b("12/30 -3.2560%（EIA 建庫）→ 隔夜 +2.7894%（地緣）", Y)
        s["basis"] = b("★更正：原寫 -1.508% 係拿 12/31 Globex 價比 12/29 收盤 ＝ 跨盤別比較", R)
    elif s["asset"] == "COPPER":
        s["asset"] = "銅 HG=F（COMEX）"
        s["price"] = "5.4325"
        s["pattern"] = "+1.0134%（當盤）"
        s["basis"] = b("★口徑更正：原 +1.340% 為幣安永續 24h；依自訂 commodity_venue 鐵則改用 COMEX", R)
    elif s["asset"] == "BTC DVOL":
        s["price"] = "57.68"
        s["pattern"] = b("漲勢中先升後崩：60.05@21Z → 61.11@23Z → 58.11@01Z → 57.68@02Z", Y)
        s["basis"] = (b("★更正：原本只寫「五日分位 0.0」是個幾乎沒資訊的統計——五日視窗的最高點 65.65@12-28 10Z 正是上期banked 的那次壓力，所以分位只是在說「比上次恐慌低」。", R)
                      + b("改報水位與方向：首腿（21Z–23Z）DVOL 其實上升 +1.06 點，之後才被壓掉 3.43 點 ⇒ 不是單純的 vol-crush。", G))
    elif s["asset"] == "ETH DVOL":
        s["price"] = "65.38"
        s["pattern"] = "66.85@21Z → 67.94@23Z → 65.38@02Z（同 BTC：先升後崩）"
        s["basis"] = b("★連續十一期盲區已清除（Deribit get_volatility_index_data，145 根 hourly）；分位統計同樣作廢，改報水位與方向", G)
    elif s["asset"] == "HY OAS":
        s["pattern"] = "連續第四個交易日收斂（★更正：原寫第五日為 off-by-one）"
        s["basis"] = "12/23 3.55 → 12/24 3.53 → 12/28 3.52 → 12/29 3.51；12/21 3.57 → 12/22 3.58 其實是走闊（FRED，T+1）"
    elif s["asset"] == "IG OAS":
        s["pattern"] = "近四個交易日不動"
        s["basis"] = "12/18–12/29：0.97/0.96/0.97/0.96/0.96/0.96/0.96 ⇒ HY 動 IG 不動 ＝ 壓力仍局部"
    elif s["asset"] == "F&G":
        s["basis"] = b("★caveat：印次 12-31 00:00Z ＝ 在 BTC 漲完之後 ⇒ 是結果不是原因，不構成關於 12/30 的獨立證據", R)
d["s5_risk"]["setups"].append({
    "asset": "GC=F 黃金期貨", "price": "3,533.60", "pattern": b("-0.8585%，5.7 週新低", R),
    "basis": "上一次更低的收盤是 2026-11-20 的 3,515.40（我已獨立核對）；機制 Reuters 12/30 20:03:46Z「Fed's hawkish tilt, dollar strength」"})
d["s5_risk"]["setups"].append({
    "asset": "SI=F 白銀期貨", "price": "40.2740", "pattern": "-2.0884%（輸 GC=F 1.2299pp）",
    "basis": b("依 commodity_venue 鐵則改用 COMEX；但盤後對齊窗內白銀其實 +0.395%、與金 +0.376% 同量級 ⇒ 「沒回應」只適用現貨盤", Y)})
d["s5_risk"]["setups"].append({
    "asset": "US5Y", "price": "4.916%", "pattern": b("+4.6bp ＝ 整條曲線最大", G),
    "basis": "CNBC 印次 12-30 21:23:09 EST；腰部領漲 ＝「2027 再升息」的指紋（2Y +2.9／10Y +2.0／30Y +1.7bp）"})
d["s5_risk"]["setups"].append({
    "asset": "^IXIC", "price": "24,729.82", "pattern": b("死亡交叉缺口 -592.75（由 -546.95 擴大），收盤跌破 MA50", R),
    "basis": "MA50 24,766.858 ＜ MA200 25,359.610 ⇒ 廣度故事的第三條腿"})

json.dump(d, open(OUT, "w"), ensure_ascii=False, indent=1)
print("part F written: s2/s3/s4/s5 corrected")
