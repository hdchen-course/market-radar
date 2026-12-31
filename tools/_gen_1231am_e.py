#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-31-am（part E：依獨立 reviewer 裁決重寫受影響欄位）。

reviewer 打掉 C1/C4/C6/C7 並抓到 9 條算術/方法錯誤；以下更正皆由我獨立複核確認後才落地。
"""
import json, pathlib

OUT = pathlib.Path(__file__).resolve().parents[1] / "data" / "2026-12-31-am.json"
R = "#ff6b6b"; G = "#2ecc71"; Y = "#f0b72f"; GR = "#aaa"


def b(t, c=None):
    return f"<b style='color:{c}'>{t}</b>" if c else f"<b>{t}</b>"


d = json.load(open(OUT))

# ========== meta：主題改寫（C1 被打掉後，原主題的前半句是錯的） ==========
d["meta"]["theme"] = ("週四台北上午（美股 12/30 已收盤·美東 12/30 21:2x EST·冬令·下一個交易日 12/31 ＝ 2026 最後一個交易日）"
                      "——核心主題＝『我把一場盤前就跌完的 AI 去評價，整個歸因給了下午兩點的紀要；"
                      "獨立 reviewer 用「紀要前一分鐘的指數水位」一招把它打掉，而更正後的版本反而更強：紀要重定價的是利率不是股票』")
d["meta"]["regime"]["label"] = ("AI/半導體全日去評價（盤前就跌完）× 紀要只重定價利率（US5Y +4.6bp 為曲線最大）｜"
                               "信用四日收斂不背書｜加密盤後自走一條線（首腿早於新聞 33 分鐘）")
d["meta"]["generated_tpe"] = "2026-12-31 10:2x（台北）"

# ========== s0：補三列（reviewer 裁決 / 我的複核 / 我對 reviewer 的一條反駁） ==========
d["s0_backtest"]["rows"].append({
    "sym": b("★獨立 reviewer 裁決（本期打掉我 4 條核心宣稱＋9 條算術/方法錯誤）", R),
    "pred_range": "送審 12 條因果宣稱（C1–C12）",
    "pred_dir": "—",
    "actual": (b("CONFIRMED×4（C5/C9/C11/C12）｜PLAUSIBLE×3（C2/C3/C8/C10 之中 C8、C10、C2）｜REFUTED×4（C1／C4／C6／C7）", Y)
               + "｜reviewer 另列出 11 項我漏掉的事實、11 條它自己攻了但攻不破的項目、9 條算術/方法錯誤。"
               + b("★我對其中 4 條重大更正做了獨立複核並全部確認（WTI 收盤、DXY 收盤、openInterestHist 的 limit、紀要前的指數水位），不是照單全收。", G)),
    "result": b("4 條降級／改寫已全數落地於本報告，見下方三列與各 Section", R),
})
d["s0_backtest"]["rows"].append({
    "sym": b("★更正①（最嚴重）：我把「FOMC 紀要造成 12/30 下跌」寫死了，但跌勢在紀要前就已完成", R),
    "pred_range": "原宣稱 C1：紀要（19:00Z）造成 SPX -0.838%、VIX +8.17%",
    "pred_dir": "—",
    "actual": (b("我用 Yahoo 5m 自行重算 12/30 當日（79 根）、以 19:00Z 為切點：", G)
               + "<br>・SPY：紀要前最後一根 728.7020 ＝ " + b("-1.0279%") + "（vs prev 736.27）→ 收盤 729.61 ＝ -0.9046% ⇒ "
               + b("紀要之後反而回升 +0.1246pp", R)
               + "<br>・QQQ：紀要前 667.9547 ＝ -1.0027% → 收盤 669.63 ＝ -0.7544% ⇒ " + b("回升 +0.2508pp", R)
               + "<br>・^VIX：紀要前 17.07 ＝ " + b("+9.7749%") + " → 收盤 16.82 ＝ +8.1672% ⇒ " + b("波動率在紀要後是「下降」的 -1.4646pp", R)
               + "<br>・SOXX：紀要前 137.74 ＝ -1.5932% → 收盤 137.82 ＝ -1.5360% ⇒ 回升 +0.0581pp"
               + "<br>・當日低點全部落在 " + b("19:35Z") + "（SPY 727.20／QQQ 665.73／SOXX 136.8562），"
               + b("但那只比紀要前的水位再低 0.21/0.33/0.63pp，而且全部被收復 ⇒ CoinDesk 19:37:14Z「Nasdaq sinks to session low」字面為真、經濟意義接近零。", Y)),
    "result": (b("REFUTED。正確敘事：12/30 是一場「全日型」的 AI／半導體去評價，在紀要之前就已完成。", R)
               + "逐檔指紋一致——" + b("跳空全部打平或翻正、跌幅全在盤中逐步流失", G)
               + "：NVDA 跳空 +0.1998／盤中 -2.6498、MU +0.5517／-2.5214、AVGO +0.4447／-1.5159、CRWV +0.3011／-4.9620、AMD +0.5671／-1.3770。"
               + "一手印次：Reuters 12/31 00:03:00Z「Stocks drop as AI uncertainty mounts」、TradingView 12/30 23:46:18Z「Wall Street Falls as AI Concerns and Hawkish Fed Outlook Weigh」、BigGo 12/30 21:55Z「Nvidia Drops 2.5% as AI Chip Competition Fears Spread」。"
               + b("★而更正後的版本比原版更強：紀要確實重定價了「利率」，只是沒重定價「股票」——US5Y 4.916%（+4.6bp，CNBC 21:23:09 EST）是整條曲線最大的一點（2Y +2.9／10Y +2.0／30Y +1.7bp）＝「2027 要再升息」的腰部領漲指紋；Kalshi 1 月升息最後一筆盤前成交 $0.87 @18:59:17Z → 12/31 已回到 $0.88。", G)
               + b("⇒ 我原本把「12/30 的 Kalshi 日眾數 $0.87」讀成「機率微降」，其實那個眾數主要由紀要前的成交構成，反而「遮住」了紀要後的鷹派重定價。", R)),
})
d["s0_backtest"]["rows"].append({
    "sym": b("★更正②：我自己訂的「同窗」規則，建立在一個我沒查證的 API 假設上", R),
    "pred_range": "原宣稱 C3/C4：openInterestHist 本期「只回 30 根」，所以把 klines 截到 30 根",
    "pred_dir": "—",
    "actual": (b("我獨立複核：`openInterestHist?period=1h&limit=500` 實測回 500 根（12-10 07Z .. 12-31 02Z）。", R)
               + "我之所以只拿到 30 根，是因為" + b("我根本沒帶 limit 參數、吃了預設值 30", R)
               + "——我卻把它寫成「endpoint 本期只回 30 根」這個關於外部系統的事實宣稱。"
               + "<br>" + b("後果是實質的，不只是措辭：", R) + "改用宣稱原本寫的 40 根對齊窗後，"
               + b("BTC 的 OI 窗起分位由 81.4 → 63.4、ETH 由 15.2 → 57.7，兩個都落回我自訂的 30–70 合格帶內。", R)
               + "換句話說，" + b("我上期親手寫下的「起點效應作廢」規則，本期是被我自己選錯的視窗長度觸發的，不是被市場觸發的。", R)),
    "result": (b("方法錯誤已更正：本期一律改用 40 根對齊窗（limit=500 取最後 40 根，klines 鎖同一組首末 timestamp）。", G)
               + b("並補一條規則㉘：任何「某 endpoint 只回 N 筆」的宣稱，必須先顯式帶 limit 測過上限才能寫；"
                   "視窗長度必須事前宣告並附理由，不得由 API 預設值決定——因為視窗長度會直接翻轉我自己的作廢規則。", G)),
})
d["s0_backtest"]["rows"].append({
    "sym": b("★我對 reviewer 的一條反駁（依「不盲改」鐵則，保留我的版本）", G),
    "pred_range": "reviewer 稱：我漏掉的 C5 跳空催化是「Wyoming 宣布網攻緊急狀態」，印次 Beinsure 12/30 13:43:55Z（盤前）",
    "pred_dir": "—",
    "actual": (b("事實我接受、時序我不接受。", Y) + "我自己查 Google News RSS：Wyoming 州長宣布緊急狀態並派遣國民兵的"
               + b("最早一手印次是 12/29——BleepingComputer 12/29 16:32:43Z、ABC News 12/29 19:04:43Z、ABC4 Utah 12/28 20:08:16Z、CASRAI 12/29 15:08:49Z。", G)
               + "reviewer 引的 Beinsure 12/30 13:43:55Z 是" + b("隔日的跟進報導，不是新事件。", R)),
    "result": (b("更正 reviewer：Wyoming 緊急狀態是 12/28–12/29 的事件，它是 12/29 那一天資安腿的催化，不能用來解釋 12/30 的盤前跳空。", G)
               + b("⇒ 12/30 的 65% 跳空仍然是「隔夜重定價（成因待查）」，我不會為了填滿一個空格而把隔日跟進報導當成當日催化。", Y)
               + "（reviewer 另引的兩條我接受為有效的同日放大器，但兩條都在盤中而非盤前：Barron's 12/30 15:38Z、Seeking Alpha 12/30 18:49:28Z「Qualys +6% after reported Google breach」、S3 Partners via TradingView 12/30 23:22:50Z「cyber longs up nearly $1B」。）"),
})

# ========== s1：macro 更正 ==========
d["s1_quotes"]["macro"]["dxy"] = (b("106.98（12/30 收盤，vs 12/29 收 106.81 ＝ +0.159%）", R)
                                  + "｜" + b("★更正：我原本寫「-0.0093%」是錯的——那是 12/31 隔夜的漂移。", R)
                                  + "v8 日線的 12/30 列 close 為 None（規則㉒的陷阱，本期第二次踩到），我改用 1h 序列的 12-30 21:00Z ＝ 106.98；"
                                  + "UUP 12/30 開 29.94（12/29 收 29.92）獨立佐證美元走強。"
                                  + b("這條更正很重要：Reuters 12/30 20:03:46Z 把「dollar strength」列為黃金走弱的機制，我原本那個 -0.0093% 會錯誤地否證它。", Y)
                                  + "　106.98 亦為新高收盤（高於上期旗標的 106.80）。"
                                  + "｜dashboard 自報 DXY 變動與直算不符，連續第十一期同一 bug，採直算。")
d["s1_quotes"]["macro"]["move"] = ("88.6419（12/30 收，vs 12/29 收 " + b("89.14") + " ＝ -0.557%；印次 12-30 16:17:15 EST ＝ 收盤後 17 分鐘的新鮮列）"
                                  + b("｜★跨期更正：上期我把 12/29 的 MOVE 記成 89.6695，那是 14:47Z 的盤中停滯列（12/30 當日最高 89.7307）；12/29 的真實收盤是 89.14。不影響 ≥90.00 的裁決。", R))
d["s1_quotes"]["macro"]["hy_oas"] = (b("3.51%（FRED 12/29，T+1）⇒ 連續第四個交易日收斂", Y)
                                     + "（12/23 3.55 → 12/24 3.53 → 12/28 3.52 → 12/29 3.51）"
                                     + b("｜★更正：我原本寫「連續第五日」是 off-by-one（12/21 3.57 → 12/22 3.58 其實是走闊）；上期也犯過同一個錯（「連四日」實為三降）⇒ 五個觀測值 ＝ 四個變動，這是第二次了。", R))
d["s1_quotes"]["macro"]["ig_oas"] = "0.96%（FRED 12/29）｜12/18–12/29 序列 0.97/0.96/0.97/0.96/0.96/0.96/0.96 ⇒ 近四個交易日不動"
d["s1_quotes"]["macro"]["us10y"] = ("5.056%（12/30 收，prev 5.064 ＝ -0.8bp）｜盤後 CNBC 5.076%（+2.0bp）"
                                    + b("｜★本期補上曲線腰部：US5Y 4.916%（+4.6bp ＝ 整條曲線最大的一點），US2Y 4.868%（+2.9bp）、US30Y 5.488%（+1.7bp）⇒ 腰部領漲 ＝「2027 再升息」的指紋", G))
d["s1_quotes"]["macro"]["fng"] = ("19（Extreme Fear，印次 12-31 00:00Z）｜四日 13→12→10→19"
                                  + b("｜★caveat：19 是「漲完之後」的讀數（BTC 的 +5.6% 發生在 12-30 21Z–12-31 01Z，而此印次為 12-31 00:00Z）⇒ 它不是關於 12/30 的獨立證據，不可當翻多。", R))

# 報價面板：WTI / Brent / COPPER / DXY 更正
for a in d["s1_quotes"]["assets"]:
    if a["sym"] == "WTI":
        a["price"] = "76.36（12/30 結算）"
        a["chg"] = "-3.2560%"
    elif a["sym"] == "Brent":
        a["price"] = "87.03（12/30 結算）"
        a["chg"] = "-2.6190%（★口徑污染，見 S3）"
    elif a["sym"] == "COPPER":
        a["name"] = "銅（★改用 COMEX HG=F）"
        a["price"] = "5.4325（12/30 結算）"
        a["chg"] = "+1.0134%"
d["s1_quotes"]["assets"].append({"sym": "GC=F", "name": "黃金期貨（COMEX 12/30 結算）", "price": "3,533.60", "chg": "-0.8585%", "dir": "down"})
d["s1_quotes"]["assets"].append({"sym": "SI=F", "name": "白銀期貨（COMEX 12/30 結算）", "price": "40.2740", "chg": "-2.0884%", "dir": "down"})
d["s1_quotes"]["assets"].append({"sym": "US5Y", "name": "美國 5 年期公債（盤後）", "price": "4.916%", "chg": "+4.6bp（曲線最大）", "dir": "up"})
d["s1_quotes"]["assets"].append({"sym": "^IXIC", "name": "那斯達克綜合（12/30 收）", "price": "24,729.82", "chg": "-0.8282%", "dir": "down"})

json.dump(d, open(OUT, "w"), ensure_ascii=False, indent=1)
print("part E written: meta/s0/s1 corrected")
