#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-29-pm：Part B — s1_quotes / s2_regime / s3_consensus / s4_matrix / s5_risk"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
OUT = os.path.join(REPO, "data", "2026-12-29-pm.json")
d = json.load(open(OUT, encoding="utf-8"))
R = "#ff6b6b"; Y = "#f0b72f"
def r(s): return f"<b style='color:{R}'>{s}</b>"
def y(s): return f"<b style='color:{Y}'>{s}</b>"

def A(sym, name, price, chg, dr):
    return {"sym": sym, "name": name, "price": price, "chg": chg, "dir": dr}

# ── S1：報價面板 ────────────────────────────────────────────────
# 口徑：美股個股/ETF 一律用 Yahoo「當盤 vs 前一日收盤」(規則：禁用幣安永續滾動 24h%)
#       幣安永續僅作交叉驗證，於 driver 欄註明；商品走 CNBC @XX.1（含合約月）
assets = [
    A("BTC", "Bitcoin（幣安永續）", "48,396.00", "-0.248%", "flat"),
    A("ETH", "Ethereum（幣安永續）", "1,551.00", "+0.769%", "up"),
    A("XAU", "黃金（幣安 XAUUSDT）", "3,581.65", "-0.362%", "down"),
    A("XAG", "白銀（幣安 XAGUSDT）", "42.0700", "+0.598%", "up"),
    A("@GC.1", "COMEX 金 GCG27 Feb'27", "3,589.00", "-0.39%", "down"),
    A("@SI.1", "COMEX 銀 SIH27 Mar'27", "42.15", "+0.61%", "up"),
    A("@HG.1", "COMEX 銅 HGH27 Mar'27", "5.4835", "+0.55%", "up"),
    A("@PL.1", "NYMEX 鉑 PLJ27 Apr'27", "1,409.50", "+3.27%", "up"),
    A("@PA.1", "NYMEX 鈀 PAH27 Mar'27", "936.50", "+1.85%", "up"),
    A("XPT", "鉑（幣安 XPTUSDT）", "1,404.75", "+2.278%", "up"),
    A("XPD", "鈀（幣安 XPDUSDT）", "941.88", "+0.822%", "up"),
    A("COPPER", "銅（幣安 COPPERUSDT）", "5.48400", "+0.550%", "up"),
    A("@CL.1", "WTI 原油 CLG27 Feb'27", "80.22", "+0.41%", "up"),
    A("@LCO.1", "Brent 原油 LCOG7 Feb'27", "90.57", "+0.47%", "up"),
    A("@NG.1", "天然氣 NGF27 Jan'27", "2.958", "-0.97%", "down"),
    A("SPY", "S&P 500 ETF（Yahoo 當盤）", "739.00", "-0.062%", "flat"),
    A("QQQ", "Nasdaq 100 ETF（當盤）", "—", "-0.080%", "flat"),
    A("SOXX", "費半 ETF（CNBC 當盤）", "141.38", "-0.86%", "down"),
    A("SMH", "半導體 ETF（當盤）", "448.35", "-0.74%", "down"),
    A("NVDA", "Nvidia（當盤）", "—", "-0.268%", "flat"),
    A("INTC", "Intel（當盤）", "—", "-0.679%", "down"),
    A("MU", "Micron（當盤）", "—", "-1.903%", "down"),
    A("QCOM", "Qualcomm（當盤）", "—", "-0.300%", "flat"),
    A("AVGO", "Broadcom（當盤）", "—", "-0.077%", "flat"),
    A("AMD", "AMD（當盤）", "—", "-0.727%", "down"),
    A("TSM", "台積電 ADR（當盤）", "—", "-0.547%", "down"),
    A("ASML", "ASML（當盤·設備腿）", "—", "-1.288%", "down"),
    A("LRCX", "Lam Research（設備腿）", "—", "-1.495%", "down"),
    A("AMAT", "Applied Materials（設備腿）", "—", "-0.990%", "down"),
    A("KLAC", "KLA（設備腿）", "—", "-1.256%", "down"),
    A("COHR", "Coherent（光通訊）", "—", "+0.647%", "up"),
    A("ALAB", "Astera Labs（當盤）", "—", "-3.433%", "down"),
    A("PLTR", "Palantir（當盤）", "—", "+0.687%", "up"),
    A("MSFT", "Microsoft（當盤）", "—", "-0.481%", "down"),
    A("GOOGL", "Alphabet（當盤）", "—", "-0.648%", "down"),
    A("META", "Meta（當盤）", "—", "-0.320%", "flat"),
    A("AMZN", "Amazon（當盤）", "—", "-0.155%", "flat"),
    A("TSLA", "Tesla（當盤）", "—", "+0.661%", "up"),
    A("ANT", "Anthropic, PBC（當盤）", "—", "+1.713%", "up"),
    A("SMCI", "Super Micro（當盤）", "—", "+0.243%", "up"),
    A("MSTR", "MicroStrategy（當盤）", "—", "-0.094%", "flat"),
    A("BMNR", "BitMine（當盤）", "—", "-1.166%", "down"),
    A("CRML", r("Critical Metals（當盤）"), "—", r("+27.071%"), "up"),
    A("USAR", r("USA Rare Earth（當盤）"), "—", r("+13.679%"), "up"),
    A("MP", "MP Materials（當盤）", "—", "+6.106%", "up"),
    A("UUUU", "Energy Fuels（當盤）", "—", "+0.839%", "up"),
    A("REMX", y("REMX 稀土腿 ETF（腿層級）"), "47.94", y("+1.010%"), "up"),
    A("URA", "鈾 ETF（當盤）", "—", "+1.709%", "up"),
    A("EWY", "南韓 ETF（當盤）", "—", "+1.176%", "up"),
    A("EWJ", "日本 ETF（當盤）", "—", "+0.246%", "up"),
    A("^TWII", "台灣加權（已收盤）", "38,774.44", "+2.387%", "up"),
    A("SPCX", "SpaceX（幣安永續·24h 滾動）", "153.91", "+0.150%", "flat"),
    A("IBIT", "BTC 現貨 ETF（當盤）", "—", "-0.796%", "down"),
    A("ETHA", "ETH 現貨 ETF（當盤）", "—", "-0.470%", "flat"),
    A("CRWV", "CoreWeave（AI 基建信用）", "58.79", "+1.73%", "up"),
    A("CCL", "嘉年華郵輪（古巴腿）", "—", "-0.652%", "down"),
    A("RCL", "皇家加勒比（古巴腿）", "—", "-0.273%", "flat"),
    A("NCLH", "挪威郵輪（古巴腿）", "—", "-1.760%", "down"),
]

d["s1_quotes"] = {
    "assets": assets,
    "macro": {
        "dxy": ("<b>.DXY 106.441（+0.04%，CNBC 10:01 ET；當日 O 106.359／H 106.506／L 106.267）</b>"
                + r("★量級結論先寫在最前面：+0.04% 撐不起今天任何一個 ±2% 的解釋，本報告沒有任何一條因果掛在美元上。")
                + y("真正在動的匯率腿是日圓：USD/JPY 162.739 vs 161.907 ＝ +0.514%（Yahoo JPY=X 完整日 K）；"
                    "EUR/USD 1.067236 vs 1.069839 ＝ -0.243%；而人民幣是走強的 ——USD/CNH 當日 O 6.68107 → 6.67131 ＝ -0.146%。")
                + r("★口徑揭露（連續第九期同一個 bug）：strategic_dashboard.py 自報 DXY「+0.75%」，"
                    "而我直接向 CNBC .DXY 取得的是 +0.04%、向 Yahoo DX-Y.NYB 取得的是 106.429 vs 106.400 ＝ +0.027% —— "
                    "兩個獨立來源互相一致而與 dashboard 差一個數量級，故本報告一律不採 dashboard 的 DXY 欄。")),
        "vix": "<b>.VIX 15.60（+1.10%；當日 O 15.55／H 16.05／L 15.41）＠10:01 ET</b>｜<b>.VXN 20.99（-0.14%）＠10:01 ET、"
               "而 10:2x ET 我重拉為 20.84（-0.86%）、reviewer 在 10:13 ET 讀到 +0.14%</b>"
               + r("★撤回我原稿的「兩個波動率方向相反」：VXN 在 30 分鐘內三個讀數跨越零軸 ⇒ 那句話建立在挑哪一刻的快照上。")
               + y("誠實寫法：VIX 與 MOVE 小升、VXN 在零軸附近擺盪，三者量級都在 ±1.1% 內 ＝ 與零不可分辨。"),
        "move": "<b>.MOVE 89.07（+0.43%，連續第二日上升；12/28 ＝ 88.69 為 +7.202%）</b>"
                + r("★注意當日 O 88.94／H 89.07／L 88.94 ＝ 全日區間只有 0.15%，它的「升」幾乎全部在跳空，"
                    "與昨天（跳空 +8.232% 完成全部漲幅）是同一個形狀 —— 量級已塌（+7.202% → +0.43%）。"),
        "us10y": "<b>US10Y 5.064%（prev 5.036 ＝ +2.8bp；當日 O 5.028／H 5.105／L 5.024 ⇒ 盤中衝高後回落）</b>"
                 + y("★驅動本期有具名印次（我原稿留白、reviewer 補上，我已獨立複核）：<b>今日有 $44B 七年期公債標售</b>"
                     "（Hindustan Times 12/29 12:08:22「US Treasury yields rise as 10-year tops 5.09% ahead of $44 billion auction, Fed minutes」／"
                     "Quartz 13:46:46「Treasury yields rise ahead of 7-year note auction, Fed minutes」／"
                     "MarketWatch 12:36:00「How weak U.S. Treasury auctions are leading global bond markets lower」／"
                     "CNBC 09:23:15「Treasury yields rise, leaving 10-year yield above 5%, as investors look ahead to Fed minutes」）")
                 + r("★這條同時修掉我原稿的一個內部矛盾：我在 Calendar 寫「今日無排定數據」，又在這裡把債市驅動留白——"
                     "而那個驅動就是我漏掉的排定事件之一。")
                 + "｜佐證：StockTitan 12/29 14:14:16「The 10-Year Treasury Yield Has Eased From an Early High but Is Still Above 5%」"
                 + r("｜★口徑衝突須揭露、我不替它裁決：BigGo Finance 12/29 14:55:00 報「10-Year Yield Hits 5.118%」，"
                     "而我與 reviewer 兩端從 CNBC 讀到的當日高都是 5.105%。兩個數字並列。"),
        "us30y": "<b>US30Y 5.464%（prev 5.438 ＝ +2.6bp；O 5.432／H 5.514／L 5.427）</b>｜<b>US2Y 4.874%（prev 4.865 ＝ +0.9bp）</b>"
                 + r("★更正我自己的「長端領漲」：10Y +2.8bp 其實大於 30Y +2.6bp ⇒ 10s30s 由 40.2bp 微平到 40.0bp，"
                     "陡化只發生在 2s10s（17.1 → 19.0bp）。正確寫法是「相對 2 年期的長端領漲」，不是「真長端領漲」。")
                 + y("依 SOP 的短長端鐵則，這一段不歸 Fed 而歸財政/供給/期限溢價——而本期終於有具名的供給印次（見 us10y 欄）。"),
        "hy_oas": "<b>FRED HY OAS 3.53%（2026-12-24）</b>，由 12/22 的 3.58、12/23 的 3.55 <b>連兩日收窄共 -5bp</b>"
                  + y("（我端 http=200 直取成功；而 strategic_dashboard.py 內部同來源 read timeout ＝ 連續第四期「同來源兩種呼叫結果相反」）")
                  + r("★時效限制比我原稿寫的更嚴重：FRED 最新列只到 12/24 ＝ T+3，<b>完全落在古巴空襲（12/28）之前</b> ⇒ "
                      "它對「古巴升級有沒有被定價」零資訊量。我原稿雖然揭露了 T+3，卻仍把它寫進「反向檢查通過」，那是過度宣稱。")
                  + y("★並更正一個分類錯（reviewer 指出）：CRWV 58.79 (+1.73%) 是 CoreWeave 普通股＝AI capex beta，<b>不是信用工具</b>，"
                      "不能當作「信用市場沒在定價 risk-off」的口徑。")
                  + "<b>扣掉過期的 OAS 與分類錯的 CRWV，當日唯一的真信用證據是 HYG 76.2305 (-0.08%)／JNK 91.295 (-0.07%)"
                  "——那與零不可分辨，只能支持「沒有可觀測的信用壓力」。</b>"
                  + y("★真正通過的反向檢查在別的地方（見 s3 Mispricing 框）：防禦三檔今天全部跑輸大盤。"),
        "ig_oas": "<b>FRED IG OAS 0.96%（2026-12-24，由 12/22 的 0.97 收窄 1bp）</b>"
                  + y("⇒ HY 與 IG 同向小幅收窄 ＝ 依 SOP 分級鐵則，既非「局部鎖在高收益端」也非「系統性齊飆」，而是第三種：兩端都平靜。"),
        "taiex": y("<b>^TWII 38,774.44（+2.387%，vs 12/28 的 37,870.34）＝ 今天全球最強的一條腿</b>")
                 + r("★撤回我原稿的「驅動待查證」——reviewer 找到了，我已複核：")
                 + "<b>①Taiwan News 12/29 09:07:00「TAIEX reclaims 38,000 points on <b>year-end portfolio adjustments</b>」（年底作帳）"
                 "②BigGo Finance 12/29 06:56:00「Taiwan Stocks Surge 904 Points to Reclaim 38,000 Level as <b>Electronics Heavyweights Lead Rebound</b>」"
                 "③BigGo 06:35:00 同日另一則記「盤中一度漲逾 1,000 點」</b>"
                 + y("★而且它不是台灣獨有的腿，是區域晶片反彈：我自己向 CNBC 重拉亞洲全場 —— "
                     "<b>.KS11 5,238.44（+1.93%）／.N225 60,755.81（+1.35%）／.HSI 22,496.09（+0.50%）</b>，"
                     "台股最強但韓國只差 0.45pp ⇒ 我把 EWY 當成另一件事報是錯的，KOSPI 本體就 +1.93%。")
                 + r("★兩個會壓低這條權重的事實：①台股 12/28 前一日 KOSPI 才 -2.046%（5,246.43→5,139.09）⇒ 今天是從 -2% 反彈；"
                     "②它沒有傳導到美股時段——TSM ADR 今天 -0.547%。所以「今日最強的亞洲腿」在跨時區上是死胡同。"),
        "usdjpy": "<b>USD/JPY 162.739（+0.514%，Yahoo JPY=X 完整日 K 162.657→162.739 vs 12/28 的 161.907）</b>"
                  + y("＝本期美元腿唯一有量級的部分；carry 車道續盯。"),
        "fng": "<b>加密 F&G ＝ 12（Extreme Fear）</b>，序列 15 → 16 → 13 → 12 ＝ <b>連續三日走低、已是本系列記錄到的最低值</b>",
        "jp10y": r("日本 10Y／30Y JGB：連續第十期無源")
                 + "（Yahoo 四個代號全 Not Found；Google News RSS 最新一手仍是 12/24「Japan bond yields steady」，"
                 "已逾 5 日 ⇒ 依鐵則寫「暫未查到」不臆測）",
        "de10y": r("德國 10Y Bund：連續第七期無源（標暫缺，不臆測）"),
    },
}

# ── S2：Regime ─────────────────────────────────────────────────
d["s2_regime"] = {"rows": [
    {"dim": "核心變數", "content":
        "<b>①2027/1/1（三天後）兩件硬生效同時落地：五角大廈中國稀土磁鐵進口禁令 ＋ MATCH Act（晶片出口管制法，已無簽名成法）</b>"
        "<b>②12/30 FOMC 紀要（本週唯一排定事件）</b>"
        "<b>③美國對古巴的軍事行動是否進入第二階段</b>"
        + y("——今天的橫斷面已經在為①定價、而總量指標幾乎不動（.SPX -0.07%），這個組合本身就是本期最重要的事實。")},
    {"dim": "短期（1–5 日）", "content":
        "<b>腿間重排，不是方向。</b>稀土/關鍵金屬腿爆發（CRML +27.07%／USAR +13.68%／MP +6.11%），"
        "晶片腿續弱（SOXX -0.86%／SMH -0.74%／設備腿四檔全黑），貴金屬內部 PGM 獨漲而金落後，"
        "而指數三大全在 ±0.15% 內。" + r("反向檢查：若這是系統性 risk-off，信用利差該走闊——HY 3.53%（12/24）是收窄的、"
            "HYG/JNK 今日僅 -0.08%/-0.07% ⇒ 不是 risk-off，是資金在腿之間換位置。")},
    {"dim": "中期（1–3 個月）", "content":
        "<b>財政主導的債市 ＋ 鷹派 Fed 的雙重壓制仍在。</b>US10Y 5.064%、US30Y 5.464%、2s10s 熊陡到 19.0bp；"
        "Fed 在 12/8-9 已升息 25bp 並預示 2027 年兩次以上（Chase/CBS 12/09），"
        "Kalshi 對 2027/1 再升 25bp 連第七個交易日報 $0.86–0.90。"
        + y("實質利率 DFII10 2.87%（12/24，T+3）＝ 無息貴金屬的最大對手盤仍在高位，這是金價 -0.39% 的結構背景。")},
    {"dim": "長期（6–12 個月）", "content":
        "<b>AI Capex Boom 的瓶頸由「算力」移到「材料與管制」。</b>今天的橫斷面是這個論點最乾淨的一次表達："
        "出口管制法成法 ＋ 磁鐵禁令生效 ＋ 中國可能全面禁稀土，把溢價從「誰買得到晶片」重新分配到「誰供得出中國以外的磁鐵」"
        "（Business Insider 12/29 10:50:00 正是這個標題）。" + r("但這是結構判讀不是價格宣稱——"
            "CRML 今年仍累跌約 50%（24/7 Wall St. 12/29 13:27:00），單日 +27% 是從深坑裡彈，不是結構翻多。")},
    {"dim": "Regime 判定", "content":
        y("<b>AI Capex Boom（腿間重排中：晶片設備腿 → 稀土/關鍵金屬腿）＋ 財政主導（長端領漲、熊陡）</b>")
        + "；<b>不是</b>流動性寬鬆（Fed 剛升息、預示再升）、<b>不是</b>通縮衰退（HY/IG 雙雙收窄、CRWV +1.73%）、"
        + r("<b>也不是</b>去美元化（DXY +0.04% 無方向、金價下跌）。")},
]}

# ── S3：共識 vs Reality ────────────────────────────────────────
d["s3_consensus"] = {"rows": [
    {"theme": "古巴空襲升級", "expect": "軍事升級 ⇒ 避險買盤（金漲、油漲、股跌）",
     "actual": "<b>金 -0.39%、WTI +0.41%、.SPX -0.07%</b>；郵輪腿 CCL -0.652／RCL -0.273／NCLH -1.760（量級最專一但也只有 1.8% 以內）",
     "mispricing": y("市場把它定價成「區域性、不影響能源通道」——與 2026 年對伊朗事件的反應完全不同"
                     "（WANA 12/29 06:29:21 直接以此為題：「Global Markets Shrug Off US Attack on Cuba: Why Was Iran Different?」）。"
                     "升級≠買金，這一條今天被乾淨驗證。")},
    {"theme": "晶片出口管制法「未經簽署成法」", "expect": "晶片出口管制 ⇒ 晶片股續殺、設備腿最慘",
     "actual": "<b>晶片腿確實弱（SOXX -0.86%／SMH -0.74%），但設備腿與邏輯腿的超額已由 +3.807pp 反轉為 -0.698pp</b>（進行中）",
     "mispricing": r("我上期的頭條框架（設備腿因細則預期而跑贏）今天在進行中讀數上符號反轉。"
                     "正確處置是等收盤，而不是把「超額消失」改寫成「反向分化」。")},
    {"theme": "稀土／關鍵金屬（雙向）", "expect": "晶片法案成法 ⇒ 中國報復 ⇒ 中國以外供應商受惠",
     "actual": "<b>CRML +27.071%／USAR +13.679%／MP +6.106%／UUUU +0.839%；REMX +1.010%</b>",
     "mispricing": r("★我原稿寫的「個股口徑放大量級（26.8 倍）」已撤回：reviewer 指出 REMX 的成分與這四檔幾乎不重疊"
                     "（它報前 15 大只有 MP 一檔、權重 5.98%，鋰約 22.9%、中國 A 股約 20.5%，而中國掛牌稀土股對『中國禁出口』的曝險方向相反且當時未交易）。")
                   + y("我端兩個持股來源皆被擋（vaneck http=302／stockanalysis http=403）⇒ 無法獨立複核那張表。"
                       "但無論如何該推論都站不住 ⇒ 改為「REMX 與這四檔不可直接類比，原因待查（成分或口徑）」。")
                   + r("★並記我自己的量詞違規（規則⑭）：原稿寫「成分個股 +6~+27%」，而我自己列的 UUUU 是 +0.839% ⇒ 反例計數 1/4。")},
    {"theme": "Fed 路徑", "expect": "年底流動性稀薄 ⇒ 升息押注鬆動",
     "actual": "<b>Kalshi 2027/1 升息 25bp：100 筆（08:38:49Z–15:11:57Z）分布 $0.86×10／$0.87×17／<b>$0.88×69（眾數）</b>／$0.89×4，"
               "最新與最舊皆 $0.88</b>｜波動率 VIX +1.10%／MOVE +0.43%／VXN 在零軸擺盪（30 分鐘內三個讀數跨越零）",
     "mispricing": r("★撤回我原稿的「部分解消」：機率眾數 $0.88 與上期 $0.89 不可分辨，波動率三者量級都在 ±1.1% 內。")
                   + y("正確寫法：不對稱既沒有擴大也沒有解消 ＝ 維持原狀，連續第七個交易日釘在 0.86–0.89。")},
    {"theme": "信用／AI capex 可持續性", "expect": "AI 基建債務 ⇒ 信用利差走闊是遲早的事",
     "actual": "<b>HY OAS 3.53%（12/24，連兩日收窄 -5bp）／IG 0.96%／CRWV +1.73%／HYG -0.08%</b>",
     "mispricing": r("★降級：這不是「最強的反向檢查」。FRED 的 12/24 完全落在古巴空襲之前＝對今天零資訊量；"
                     "CRWV 是普通股不是信用工具（分類錯）。")
                   + y("扣掉這兩個，當日唯一的真信用證據是 HYG/JNK 的 -0.07~-0.08% ＝ 與零不可分辨 ⇒ "
                       "只能寫「沒有可觀測的信用壓力」，不能寫「反向檢查通過」。")},
]}

d["s3_consensus"]["alert"] = (
    r("■ 本期最大 Mispricing ＝「三件足以搬動市場的事全部在場，而三大指數動不到 0.17%」——但這句話必須加上一個我原稿漏掉的限定：這是第二日。")
    + "<b>古巴空襲已升級到總統公開說「還沒完」（NYT 12/29 14:44:31「Trump Warns He's 'Not Finished'」）、"
    "晶片出口管制法已無簽署成法（The Morning Standard 12/28 23:03:30／國會 331–0，Howl.Link 12/29 00:34:02）、"
    "中國 MOFCOM 62/63 號令今日生效 —— 而 .SPX -0.17%／.DJI +0.15%／.IXIC -0.10%（10:2x ET）。</b>"
    + y("ChartMill 12/29 12:45:50「Cuba Strike and China Chip Bill Fail to Rattle Wall Street」；"
        "我另經 reviewer 補上兩則同向印次：CNBC 12/29 11:05:10「Markets shrug off U.S. strike on Cuba」、"
        "MarketWatch 12:28:00「Wall Street took the Cuba strikes in stride」。")
    + r("★但第一日的反應是存在的，而且被多家通訊社具名歸因於正是這兩個事件 —— 我漏了，reviewer 補上我已複核：")
    + "<b>Reuters 12/29 01:46:09「Wall Street ends lower as Cuba attack dampens risk appetite」（12/28 收盤 wrap）、"
    "MSN 12/28 17:15:07「Wall ST falls as China chip bill, Cuba strikes <b>rattle</b> markets」"
    "——字面上就是 ChartMill 否定的那個動詞。12/28 對 12/24：.SPX -0.161%／.IXIC -0.383%／.DJI -0.113%，"
    "兩日累計 .SPX <b>-0.381%</b>。</b>"
    + y("⇒ 正確寫法是「<b>第二日定價平淡</b>（兩日累計 -0.381%）」，不是「沒有驚動華爾街」。這是我自己記過的「印次差一天」族。")
    + "<br>" + r("★我該跑卻沒跑、而 reviewer 跑了的反向檢查（結果是幫我的，這才是本期真正通過的那一條）：")
    + "<b>防禦三檔今天全部跑輸大盤 —— 我自己重拉 10:2x ET：XLP -0.55%／XLU -0.45%／XLV -0.24% vs .SPX -0.17%。"
    "真正的 risk-off 輪動會看到防禦腿相對強勢。加上 IGV +0.38% 逆漲、HYG/JNK 僅 -0.07~-0.08%、@CL.1 收正 +0.41%"
    " ⇒ 今天是廣泛而淺的利率驅動漂移，不是 risk-off。</b>"
    + y("（廣度微負但不顯著：RSP -0.28% vs .SPX -0.17%。）")
    + "<br>" + r("★同日雙向印次並存，我原稿只報了升級那一半：")
    + "<b>降溫側 —— RealMoney Pro 12/29 13:37:00「Risk-Off Mode as <b>US, Cuba Head to Talks</b>」；"
    "升級側 —— AP 12/29 10:05:10「major escalation leading to a diplomatic rupture」、"
    "DW 06:41:28「Trump says Cuba will be hit with 'crippling' US attack if it retaliates」。</b>"
    + y("依鐵則「區辨事件方向與升級」，正確寫法是「同日雙向印次並存」，不是單向敘事。")
    + "<br>" + r("★另一個我沒處理的競爭敘事（reviewer 補）：")
    + "<b>Reuters 12/29 11:31:31「US stock futures slip as <b>AI trade</b> and Cuba jitters persist; yields jump」、"
    "12:52:10「AI fears linger」——而今天 GOOGL -0.648%／MSFT -0.481% 正是跌最多的權值股，NVDA 反而只有 -0.268%。</b>"
    + "<br>" + y("可檢驗的推論（寫成門檻、下期結算）：以 .SPX 當日全距（H÷L−1）對照它自己近 20 個完整交易日的中位數 "
        "<b>1.057%</b>（平均 1.306%／最小 0.578%／最大 3.232%；近五日 0.684／0.621／1.075／0.578／0.589%）——"
        "<b>12/29 收盤全距 &lt; 1.057% ＝「第二日定價平淡」成立／≥ 1.057% ＝ 我撤回這句話</b>。截至 10:2x 全距僅 0.227%。")
    + r("★規則⑧自測（第一版沒通過）：我原本想寫「&lt;0.8%」，但近五日有四日本來就低於 0.8% ⇒ 會被盤勢自動滿足。"
        "改用它自己的 20 日中位數當分界，構造上就是 50/50，輸贏才有意義。")
)
json.dump(d, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("part B written. keys:", list(d.keys()), "| assets:", len(assets))
