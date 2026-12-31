#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-31-am（part B：s4 強弱矩陣 / s5 風險雷達）。"""
import json, pathlib

OUT = pathlib.Path(__file__).resolve().parents[1] / "data" / "2026-12-31-am.json"
R = "#ff6b6b"; G = "#2ecc71"; Y = "#f0b72f"; GR = "#aaa"


def b(t, c=None):
    return f"<b style='color:{c}'>{t}</b>" if c else f"<b>{t}</b>"


ST_N = "1d/4h/1h 全中性"

# (rank, asset, chg, st, driver, leg_tag)
M = [
    ("1", "ETH（幣安永續 24h）", "+6.582%", ST_N + "（ATR 1d 93.01）",
     "盤後協議層消息外溢（Waystone 抗量子升級 rough consensus，CoinDesk 12/30 21:43:03Z）＋高 beta 跟隨；" + b("但催化本體是 Bitcoin-specific，ETH 卻跑贏 BTC（ETH/BTC +1.113%）⇒ ETH 自身催化待查", R)
     + "｜籌碼依我上期自訂的作廢規則：窗起分位 15.2＜30 ⇒ " + b("起點效應、無資訊", R), None),
    ("2", "BTC（幣安永續 24h）", "+5.591%", ST_N + "（ATR 1d 2,396.59）",
     b("已查證：", G) + "Waystone 抗量子升級提案取得 rough consensus（CoinDesk 12/30 21:43:03Z）→ Bloomberg 12/31 00:57Z「Bitcoin Reclaims $50,000 on Signs of Consensus on New Security」、Bitcoin Magazine 12/30 22:36:25Z「Sudden Late-Day Rally」"
     + "｜" + b("時間軸鐵證：紀要那一小時（19Z）只 +0.18%，漲幅集中在 21Z 之後（+1.22/+1.59/+0.71/+2.09%）＝ 美股收盤後", G), None),
    ("3", "MSTR（幣安鏡像 24h）", "+5.005%", ST_N + "（ATR 1d 4.96）",
     "BTC 代理（美股 12/30 正規收盤僅 -0.3035%，盤後鏡像才拉到 66.30）｜"
     + b("跳空/盤中：開 64.28（跳空 +2.667%）→ 收 62.42（盤中 -2.894%）⇒ 正規時段是「高開低走」，與盤後鏡像方向相反", Y), None),
    ("4", "資安 ETF HACK", "+3.6992%", "（非追蹤庫標的，未自算 ST）",
     b("已查證：", G) + "資安腿事件溢價第二日；12/12 具名成分股全紅（見 6-E）｜超額 +4.6038pp vs SPY", None),
    ("5", "資安 ETF CIBR", "+3.0338%", "（非追蹤庫標的，未自算 ST）",
     b("已查證：", G) + "同上；" + b("超額 +3.9384pp ⇒ 通過上期事前門檻 ≥+2.00pp", G) + "｜跳空 +1.9562%／盤中 +1.0569%（65%:35%）", None),
    ("6", "PLTR", "+2.1052%", "（Yahoo 當盤）",
     b("驅動待查", R) + "——全市場普跌中逆勢上漲 2.11%，未查到一手催化（Google News RSS／Yahoo search 皆未取得當日具名新聞）；"
     + "可能與資安/政府 AI 預算主題同源但" + b("未經證實，不作因果", R), None),
    ("7", "COPPER（幣安永續 24h）", "+1.340%", "（未自算 ST）",
     b("工業金屬買盤", G) + "；但配對量打臉傳導：SLV -1.7800% 輸 GLD -0.6199% 達 1.16pp、XAG 24h -1.720%", "工業"),
    ("8", "TSLA", "+0.8588%", "（Yahoo 當盤）", b("驅動待查", R) + "——未查到 12/30 當日具名催化", None),
    ("9", "MSFT", "+0.0715%", "（Yahoo 當盤）", "大型科技中唯一收紅，幅度在雜訊內（+0.07%）⇒ 不給理由", None),
    ("10", "XPT 鉑金（24h）", "-0.116%", "（未自算 ST）", b("驅動待查", R) + "；幅度在雜訊內", "貴金屬·未定性"),
    ("11", "REMX 稀土 ETF", "-0.2112%", "（未自算 ST）",
     "中國擴大禁稀土仍停在 reportedly（Yahoo 12/28 17:08:11Z）未成公告｜" + b("配對量：MP -1.6834% ⇒ ETF 與龍頭同向但量級差 8 倍 ⇒ 仍是個股故事非板塊輪動", Y), None),
    ("12", "MSTR（美股正規收盤）", "-0.3035%", ST_N, "見第 3 列（高開低走）", None),
    ("13", "TSM ADR", "-0.3532%", "（Yahoo 當盤）", "半導體腿中跌最少；1/1 晶片管制法生效尚未定價", None),
    ("14", "XAU 黃金（24h）", "-0.473%", ST_N + "（ATR 1d 83.67）",
     b("已查證的逆風：", Y) + "鷹派紀要 → 實質利率（DFII10 2.89%）為主要對手盤｜"
     + b("但量級須誠實：DXY 僅動 -0.0093%（近乎零）⇒ 不得寫「強美元壓金」", R)
     + "｜配對量：GLD -0.6199%", "貨幣"),
    ("15", "GLD 黃金 ETF", "-0.6199%", "（見 XAU）", "同上｜" + b("★這條同時是加密「地緣避險」解釋的反證：若為避險買盤，黃金不該跌", G), "貨幣"),
    ("16", "QQQ", "-0.7544%", "（未自算 ST）", "鷹派紀要殺高估值；跌幅小於 SPY ⇒ 本期不是純估值殺", None),
    ("17", "AMZN", "-0.7847%", "（Yahoo 當盤）", "大型科技普跌", None),
    ("18", "AMD", "-0.8177%", "（Yahoo 當盤）", "半導體腿；跌幅小於 NVDA/MU", None),
    ("19", "SPY", "-0.9046%", "（未自算 ST）",
     b("已查證：", G) + "FOMC 紀要全鷹（19:00Z 發布；CoinDesk 19:37:14Z「Nasdaq sinks to session low」）｜跳空 +0.0203%／盤中 -0.9247% ⇒ "
     + b("幾乎全部在盤中、在紀要之後", G), None),
    ("20", "EWY 南韓", "-0.9050%", "（未自算 ST）", "記憶體腿連動；1/1 晶片管制法生效前的部位調整（" + b("推測，未證實", R) + "）", None),
    ("21", "RSP 等權 S&P", "-0.9200%", "（未自算 ST）", b("配對量：只輸市值權 SPY 0.0154pp ⇒ 本期不是廣度單獨惡化，是全面下跌", Y), None),
    ("22", ".SPX", "-0.838%", "（未自算 ST）", "死亡交叉第二日，MA50−MA200 缺口 -5.00 → -15.35（擴大 3.07 倍）", None),
    ("23", "^IXIC", "-0.8282%", "（未自算 ST）", "交叉已完成數週；本期與 ^DJI 同步", None),
    ("24", "^TWII 台股", "-0.9333%", "（未自算 ST）", "跟隨半導體腿", None),
    ("25", "^DJI", "-0.9779%", "（未自算 ST）", b("死亡交叉缺口 -24.23 → -79.39（擴大 3.28 倍），距上期門檻 -100 剩 20.61 點", Y), None),
    ("26", "AVGO", "-1.0779%", "（Yahoo 當盤）", "半導體腿｜" + b("注意 12/31 是 AVGO 的股息「發放日」$2.67（非除息日）⇒ 不影響 12/30 價格", Y), None),
    ("27", "GOOGL", "-1.2257%", "（Yahoo 當盤）", "上期 Gemini 事件的另一端；本期與資安腿反向（資安 +3%、GOOGL -1.23%）⇒ " + b("配對量支持「資安是受益方、Google 是受害方」的分化讀法", Y), None),
    ("28", "SOXX 費半 ETF", "-1.5360%", "1d 中性（ATR 4.91）/ 4h 中性（ATR 4.30）/ 1h 中性（ATR 2.25）",
     "跳空 +0.664%／盤中 -2.186% ⇒ " + b("跌幅全在盤中（紀要之後），跳空反而是正的", G) + "｜量能 16,737,339", None),
    ("29", "SMH 半導體 ETF", "-1.5517%", "（未自算 ST）", "同上腿", None),
    ("30", "IWM 羅素2000", "-1.5492%", "（未自算 ST）", b("本期跌最多的大類 ⇒ 真正的分化在「規模」（小型股）而非「權重法」", R), None),
    ("31", "BMNR", "-1.5686%", "（未自算 ST）", "加密代理股卻逆 BTC 下跌（BTC 盤後才漲，BMNR 收盤在漲之前）⇒ 時間差非背離", None),
    ("32", "INTC", "-1.6174%", "（Yahoo 當盤）", "半導體腿", None),
    ("33", "QCOM", "-1.6556%", "（Yahoo 當盤）", "半導體腿", None),
    ("34", "MP 稀土", "-1.6834%", "（未自算 ST）", "見 REMX 列", None),
    ("35", "XAG 白銀（24h）", "-1.720%", ST_N + "（ATR 1d 2.54）",
     b("連續第四期無法定性：", R) + "銅 +1.340%（工業買盤成立）但白銀完全沒回應（SLV -1.7800% 還輸黃金 1.16pp）；"
     + "貨幣腿方向（跟金）對、量級錯（跌得比金多 3 倍）" + "｜" + b("兩條腿都解釋不了 ⇒ 驅動待查", R), "待定性"),
    ("36", "SLV 白銀 ETF", "-1.7800%", "（見 XAG）", "同上｜" + b("輸 GLD 1.1601pp", R), "待定性"),
    ("37", "MU 美光", "-1.9836%", "（Yahoo 當盤）", "12/29 連七跌後首度翻正，12/30 又跌 ⇒ " + b("上期「落底」的讀法被否證，是單日反彈", R), None),
    ("38", "SPCX（幣安永續 24h）", "-2.162%", "（未自算 ST）", b("驅動待查", R), None),
    ("39", "META", "-2.3377%", "（Yahoo 當盤）", "大型科技跌幅第二｜" + b("驅動待查", R) + "（未查到具名催化）", None),
    ("40", "NVDA 輝達", "-2.4552%", "（Yahoo 當盤）",
     "AI 核心跌幅最大｜1/1 晶片出口管制法生效（CBS 12/30 21:40Z）＋ 中國 measured retaliation（Bloomberg 12/30 23:38:35Z）"
     + b("——注意兩則印次都在 12/30 收盤之後，不能用來解釋 12/30 的收盤跌幅", R), None),
    ("41", "SECZ 資安反向", "-3.9773%", "（未自算 ST）", "資安腿的配對量（反向 ETF，與 CIBR/HACK 互為鏡像）", None),
    ("42", "CRWV CoreWeave", "-4.6759%", "（未自算 ST）",
     b("AI 基建信用個股本期跌最深", R) + "｜但信用面未背書：HY OAS 連五日收斂、IG 不動 ⇒ " + b("壓力仍是股權端非債務端（HY 為 T+1，不含 12/30）", Y), None),
]

d = {}
d["s4_matrix"] = {"rows": [{"rank": r, "asset": a, "chg": c, "st": s, "driver": dr,
                            **({"leg_tag": t} if t else {})} for r, a, c, s, dr, t in M]}

# ---------------- Section 5 ----------------
RISKS = [
    {"risk": b("2027/1/1（五）兩件政策硬生效，而 1/1–1/3 美股不開市 ⇒ 真正定價日 ＝ 1/4（一）", R),
     "prob": "確定（已立法／已公告）",
     "impact": (b("晶片出口管制法（川普 12/27 不簽署、讓其自動生效；CBS 12/30 21:40:00Z）＋ 五角大廈中國磁鐵禁令。", R)
                + "中國已表態：Bloomberg 12/30 23:38:35Z「China Set to Start With Measured Retaliation Over US Chip Curbs」"
                + b("——「measured」是關鍵字，不是全面報復；但 12/30 收盤完全沒定價這兩件事（兩則印次都在收盤後）。", Y)
                + b("跨 3 個日曆日的無交易窗 ＝ 所有消息會壓縮到 1/4 開盤一次反映。", R)),
     "assets": "SOXX / SMH / NVDA / MU / AVGO / QCOM / EWY / TSM / ^TWII / REMX / MP", "severity": 5},
    {"risk": b("鷹派紀要 vs 債券波動不動的分裂——若債市是對的，股票這波跌是過度；若股票是對的，MOVE 要補跳", R),
     "prob": "高（已發生，尚未解決）",
     "impact": ("VIX 16.82（+8.1672%）／VXN 23.05（+6.1723%）／VIX9D 14.80（+13.1499%）vs MOVE 88.6419（" + b("-0.5568%，且已確認是 16:17:15 EST 的收盤後新鮮列", G) + "）。"
                + b("配對量：HY OAS 連五日收斂至 3.51、IG 連五日釘在 0.96、Kalshi 1 月升息從 $0.89 微降到 $0.87。", Y)
                + b("★caveat：FRED 為 T+1，最新一筆 12/29 不含紀要反應；同日代理只能用 HYG -0.2622%／JNK -0.2847%（僅為 SPY 跌幅的 29%／31%）。", R)),
     "assets": "全市場（VIX/MOVE/HY/IG/US2Y）", "severity": 4},
    {"risk": b("地緣升級已被市場「定價疲乏」——這本身是最大的錯價", R),
     "prob": "中高（多源實質升級已發生）",
     "impact": (b("已查證的升級清單：", R) + "NYT 12/31 00:28:42Z「Trump Weighing New Round of Major Strikes Against Iran」｜Haaretz 12/30 21:14:00Z「Israel on high alert…possible renewed U.S. offensive in Iran」｜"
                + "JPost 12/30 19:10:53Z「Trump convenes high-level meeting on Iran」｜Guardian 12/31 01:36:00Z「Houthis claim attacks on Saudi ports, airport and power station」｜Gulf News 12/30 14:16:04Z「another tanker is struck in Strait of Hormuz」。"
                + b("而油價卻跌 1.51%（EIA +5M 桶建庫壓過一切）⇒ 現價 $77.74 幾乎沒有 Hormuz 斷流的風險溢價。", R)),
     "assets": "WTI / Brent / XAU / 航運 / 通膨預期", "severity": 4},
    {"risk": b("日本長債：JP30Y 連續第二日為 G4 長端最大單日變動（+5.6bp → 4.138%）；JP10Y 距 3.00% 門檻 20.9bp", R),
     "prob": "中（結構性累積中）",
     "impact": (b("carry trade 平倉是「跨資產同步暴動」最常見的隱形觸發。", Y)
                + "USDJPY 162.356（-0.0136%）尚未反映。"
                + b("門檻事件 ＝ JP10Y 破 3.00%（30 年新高）⇒ 日資回流、全球流動性收緊、無息貴金屬與高估值腿同壓。", R)
                + "本期已可取得源（CNBC JP10Y-JP／JP30Y-JP，連續第二期），不再是盲區。"),
     "assets": "全球風險資產 / USDJPY / 貴金屬 / 加密", "severity": 3},
    {"risk": b("加密的驅動是協議層治理消息，而「rough consensus」不是「已部署」", R),
     "prob": "高（已是本期唯一成立的加密催化）",
     "impact": (b("CoinDesk 12/30 21:43:03Z 的原文是「'Rough consensus' in sight as Bitcoin developers update initial Waystone quantum upgrade proposal」——", Y)
                + "是「in sight（在望）」＋「proposal（提案）」＋「initial（初版更新）」，離實際軟/硬分叉部署還很遠。"
                + b("⇒ +5.6% 定價的是治理不確定性下降，不是升級完成；任何共識破裂的消息都可以完整退回。", R)
                + "可檢驗：BTC 若跌破 49,075.86（本期寬帶下緣）即為退回。"),
     "assets": "BTC / ETH / MSTR / IBIT / ETHA / BMNR", "severity": 3},
    {"risk": b("資安腿已連兩日超額，組成卻從盤中轉為跳空 ⇒ 第二日起不可歸因於盤中資訊", Y),
     "prob": "中", "impact": ("12/29 ＝ 盤中為主（可歸因於 SEC 揭露 09:39 ET）；12/30 ＝ 65% 跳空／35% 盤中。"
                            + b("盤前跳空那一半沒有對應的盤中一手資訊 ⇒ 只能寫「隔夜重定價」，不可寫「市場在盤中消化了 X」。", Y)
                            + "放大器：Bill Ackman「DEFCON 1」（上期查證，最早 Moneycontrol 12/30 06:29:23Z）點名 CRWD/PANW/OKTA。"),
     "assets": "CIBR / HACK / SECZ / CRWD / PANW / OKTA / S / NET / ZS / FTNT", "severity": 2},
    {"risk": b("機率市場只剩 Kalshi 一源（Polymarket 連續第十四期 http=000、CME FedWatch 不可達）", R),
     "prob": "—（結構性）",
     "impact": (b("本期 Kalshi 的分頁缺陷已修復（8 頁 / 7,696 筆、最舊日首筆 00:03:45Z）⇒ 資料品質改善；", G)
                + b("但單一來源仍無法交叉驗證，而 12/29 法院裁定直接點名 Kalshi ⇒ 來源連續性本身是風險。", R)),
     "assets": "所有政策機率判讀", "severity": 2},
    {"risk": "白銀連續第四期無法定性（工業腿與貨幣腿同時解釋不了）",
     "prob": "—（方法論風險）",
     "impact": (b("銅 +1.340% 成立但白銀零回應（SLV -1.7800% 輸 GLD 1.1601pp、XAG -1.720%）⇒ 工業腿否證；", Y)
                + "跟金方向對但量級錯 3 倍 ⇒ 貨幣腿不完整。"
                + b("實體證據完全空白（LBMA/EFP/租賃利率無免費即時源——已試 LBMA 官網、FRED、Yahoo 皆無序列）⇒ 依規則㉕只能寫「本期未取得」。", R)),
     "assets": "XAG / SLV", "severity": 2},
]

SETUPS = [
    {"asset": "BTC", "price": "50,849.30", "pattern": b("三外部（bull）", G),
     "basis": "patterns 日線末根；前一根為收盤光頭光腳(bull)＋長線(bull)＋吞沒(bull) ⇒ 連兩根多方型態"},
    {"asset": "ETH", "price": "1,641.23", "pattern": b("捉腰帶（bull）＋三外部（bull）", G),
     "basis": "radar 日線型態；站上 VA 上緣 1,615.98（radar 口徑）"},
    {"asset": "MSTR-perp", "price": "66.30", "pattern": b("Hikkake 陷阱（bear）", R),
     "basis": "patterns 日線末根；前一根為跳空三法(bear)＋鑷頂(bear) ⇒ 連兩根空方型態，與價格 +5% 相反"},
    {"asset": "SOXX", "price": "137.82", "pattern": b("Hikkake 陷阱（bull）", G),
     "basis": "patterns（Yahoo 日線 ＋ 依規則㉒以 v7 補上缺失的 12/30 列：O140.90/H141.27/L136.73/C137.82）"},
    {"asset": "XAU", "price": "3,540.66", "pattern": "無明顯型態",
     "basis": "patterns 日線末根與前一根皆無訊號；再前一根為收盤光頭光腳(bear)＋長線(bear)"},
    {"asset": "XAG", "price": "40.5700", "pattern": b("母子（bull）", G),
     "basis": "patterns 日線末根；radar 另報錘子線(bull)＋母子(bull) 且判在籌碼區低檔"},
    {"asset": "XPD 鈀金", "price": "908.7300", "pattern": "未取得（無 patterns 執行）",
     "basis": b("誠實標註：本期未對 XPD 跑 patterns（非 3.8 五標的），不假裝有型態判讀", Y)},
    {"asset": "XPT 鉑金", "price": "1,390.6100", "pattern": "未取得（無 patterns 執行）",
     "basis": b("同上", Y)},
    {"asset": "SPY", "price": "729.61", "pattern": "跳空 +0.0203% / 盤中 -0.9247%",
     "basis": "幾乎全部跌幅在盤中、在 19:00Z 紀要之後 ⇒ 可歸因"},
    {"asset": "CIBR", "price": "124.30", "pattern": "跳空 +1.9562% / 盤中 +1.0569%",
     "basis": b("65% 跳空、35% 盤中 ⇒ 與 12/29 相反", Y)},
    {"asset": "MSTR（美股）", "price": "62.42", "pattern": "跳空 +2.6673% / 盤中 -2.8938%",
     "basis": b("高開低走；正規時段與盤後鏡像方向相反", Y)},
    {"asset": "NVDA", "price": "136.67", "pattern": "跳空 +0.1998% / 盤中 -2.6498%",
     "basis": "跌幅全在盤中"},
    {"asset": "MU", "price": "698.22", "pattern": "跳空 +0.5518% / 盤中 -2.5227%",
     "basis": "跌幅全在盤中"},
    {"asset": "S（SentinelOne）", "price": "39.41", "pattern": "跳空 +2.9798% / 盤中 +4.6190%",
     "basis": b("資安腿漲最多者，約 61% 在盤中 ⇒ 個股層仍有盤中資訊", G)},
    {"asset": "VIX", "price": "16.82", "pattern": b("+8.1672%，期限結構仍正價差", Y),
     "basis": "VIX9D 14.80 ＜ VIX 16.82 ＜ VIX3M 19.12 ⇒ 無逆價差 ＝ 非恐慌"},
    {"asset": "MOVE", "price": "88.6419", "pattern": b("-0.5568%（收盤後新鮮列）", R),
     "basis": "印次 12-30 16:17:15 EST ⇒ 本期可裁決，非停滯列"},
    {"asset": "BTC DVOL", "price": "58.07", "pattern": b("五日分位 0.0（五日最低）", G),
     "basis": "Deribit，印次 12-31 02Z；價漲 +5.6% 配隱含波動創五日低 ＝ 有序重定價非軋空式擴張"},
    {"asset": "ETH DVOL", "price": "65.43", "pattern": b("五日分位 0.0（五日最低）", G),
     "basis": b("★連續十一期的盲區本期清除：ETH DVOL 已取得（Deribit volatility_index_data，145 根）", G)},
    {"asset": "HY OAS", "price": "3.51%", "pattern": "連續第五日收斂",
     "basis": "3.58→3.55→3.53→3.52→3.51（FRED，T+1，最新 12/29 不含紀要反應）"},
    {"asset": "IG OAS", "price": "0.96%", "pattern": "連續第五日不動",
     "basis": "0.97/0.96/0.96/0.96/0.96 ⇒ HY 動 IG 不動 ＝ 壓力仍局部"},
    {"asset": "WTI", "price": "77.74", "pattern": b("-1.5077%，地緣升級被庫存壓過", R),
     "basis": "EIA +5M 桶（週結 12/25，印次 12/30 15:30:36Z）"},
    {"asset": "COPPER", "price": "5.52200", "pattern": "+1.340%",
     "basis": "工業買盤成立，但白銀零回應 ⇒ 傳導斷裂"},
    {"asset": "F&G", "price": "19", "pattern": "Extreme Fear（四日 13→12→10→19）",
     "basis": "單日 +9 但仍在極度恐懼區；情緒指標落後，不可當翻多"},
]

d["s5_risk"] = {"risks": RISKS, "setups": SETUPS}

old = json.load(open(OUT))
old.update(d)
json.dump(old, open(OUT, "w"), ensure_ascii=False, indent=1)
print("part B written; keys:", list(old.keys()))
