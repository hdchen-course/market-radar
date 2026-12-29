#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-29-am Part D：S6 BTC/ETH/stocks ＋ targets_38。"""
import json, os

OUT = os.path.join(os.path.dirname(__file__), "..", "data", "2026-12-29-am.json")
d = json.load(open(OUT + ".partc1", encoding="utf-8"))

R = "#ff6b6b"
Y = "#f0b72f"


def frag(path):
    s = open(path, encoding="utf-8").read()
    i = s.find("<div")
    return s[i:].strip()


RADAR_BTC = frag("/tmp/radar_btc.html")
RADAR_ETH = frag("/tmp/radar_eth.html")
URPD_BTC = frag("/tmp/urpd_btc.html")
OPT_MSTR = frag("/tmp/opt_mstr.html")

BAND_WARN = (
    f"<br><b style='color:{R}'>★帶寬法的已證實失效（兩期合併結論）</b>：上期三個下界被貫穿、本期四個全中，"
    "而<b>兩期的窗內全距都比帶寬窄</b>"
    f"<b style='color:{Y}'>⇒ 寬度一直過寬，IN/OUT 由中心點是否被單邊趨勢拖走決定。此區間只在「下一個窗是震盪窗」時有意義。</b>"
)

# ═══════════════════════ 6-C BTC ═══════════════════════
d["s6"]["btc"] = {
    "st": ("<b>1d 中性</b>（U 56,172.9925／L 41,813.8075／ATR(300) 2,393.1975／C 48,695.60）｜"
           "<b>4h 中性</b>（U 52,551.714／L 45,435.086／ATR 1,186.1047）｜"
           "<b>1h 中性</b>（U 50,138.4129／L 47,495.3871／ATR 440.5043）"
           "<br><b>三框全中性＝無共振</b>；1d ATR(14) 另為 2,471.5763"),
    "scorecard": [
        {"factor": "DXY 美元", "read": f"<b style='color:{R}'>口徑已更正</b>：12/28 無收盤列；12/28 開盤跳空 +0.282%，真正升值在 12/29 亞盤（USDJPY +0.497%）", "score": "-1"},
        {"factor": "Fear &amp; Greed", "read": "<b>12（Extreme Fear）</b>｜12/28 ＝ 13、12/27 ＝ 16 ⇒ 連三日下降", "score": "+1（極端恐懼為反向指標，但本身不是驅動）"},
        {"factor": "Funding Rate", "read": ("近四次結算 <b>0.00002823／0.00002459／0.00003993／0.00005821</b>｜radar 報 0.0027%（近 120 期分位 41%）"
                                            f"<br><b style='color:{Y}'>★連續六期的 funding 語意 bug 本期自然消失：前六期之所以顯示「0.0100%＝分位 92%＝多頭偏熱」，"
                                            "是因為 premium≈0 時預估值被釘在 0.01% 的錨上；本期四次結算全部<b>低於</b>那個錨 ⇒ 這是真實的低正值，"
                                            "不擁擠的判讀本期首次有實據。</b>"), "score": "+1"},
        {"factor": "Open Interest", "read": ("現 118,186.311｜24h 含末根 +1.021%／去末根 <b>+0.451%</b>（兩算法同向為正）｜窗內 min 117,028.816 @12-28 02:00Z、max 119,874.731 @12-27 17:00Z"
                                             f"<br><b style='color:{R}'>★配對量（規則①，reviewer 補、我採納）：OI 增量只有 <b>+530.8 BTC</b>，"
                                             "僅覆蓋同窗 taker 淨買 +6,086.1 BTC 的 <b>8.7%</b> ⇒ 絕大部分主動買沒有變成新倉，"
                                             "加上 BTC 當日 UTC 日 K <b>-0.519%</b> ⇒ 誠實讀法是「<b>主動買被吸收（有人在對面承接/派發）</b>」，不是「建多倉」。</b>"), "score": "0（由 +1 降為 0）"},
        {"factor": "美股連動", "read": "^IXIC -0.383%／QQQ -0.319%；<b>而 BTC 的日內低點 47,616.20 落在 07:00Z ＝ 美股開盤前 7.5 小時 ⇒ 本期加密不是跟著美股走的</b>", "score": "0"},
        {"factor": "鏈上/事件", "read": (f"<b style='color:{Y}'>★reviewer 補上我漏掉的最強一項：Mt. Gox 關聯錢包移動 <b>34,358 BTC（約 16.6 億美元）</b>，"
                                       "最早印次 <b>The Block 12/28 07:01:42</b>——<b>比古巴的最早印次早約 12–16 分鐘</b>，"
                                       "而 BTC 的日內低點正是 07:00Z。</b>"
                                       "<b>回升端也有印次：unchainedcrypto 11:50:00「Shows No Sign of a Sale So Far」、"
                                       "Crypto Briefing 14:42:21「Bitcoin shakes off Mt. Gox transfers and Cuba strike news to climb near $49,000」、"
                                       "BeInCrypto 19:51:53「Where the 34,358 BTC Went」</b>"
                                       f"<br><b style='color:{R}'>★我上期把那一段跌幅歸給古巴（並已自行改寫為「跌幅在印次前就走完」），"
                                       "本期才知道那個「印次前」的時段裡有一個更早、機制更專一的印次。我查了古巴，沒查鏈上。</b>"), "score": "+1（恐慌未實現＝利空出盡）"},
    ],
    "bias_24h": (
        "<b>24h 預估區間 47,343.12 – 50,454.28</b>（凍結 <b>48,898.70</b> ± 1d ATR(300) 2,393.1975 × 0.65 ＝ ±1,555.58 ＝ <b>±3.181%</b>）"
        + BAND_WARN +
        "<br><b>方向：無方向（連續第八期）</b>——"
        f"<b style='color:{Y}'>偏多側（本期比上期強）</b>：funding 四次結算全低於錨（首次有實據的不擁擠）、F&amp;G 12 極端恐懼、"
        "Mt. Gox 恐慌未實現且有三個回升印次、taker 淨買 +6,086.1、OI 兩算法同向為正。"
        f"<b style='color:{R}'>偏空側</b>：radar 主劇本偏空（低信心 2.0 vs 4.5，結構 1d CVD 淨流出 -110,769＝派發為其權重最高項）、"
        "價在 VPVR POC 63,508.75 之下 <b>23.0%</b> 與成本簇 65,408.82 之下 <b>25.2%</b>、"
        "<b>OI 增量只覆蓋主動買的 8.7% ⇒ 主動買被吸收而非建倉</b>。"
        "<b>⇒ 兩側都有真實支柱，而本來要當偏多頭條的「OI 升＋淨買」被配對量降級 ⇒ 不給方向。</b>"
    ),
    "ops": [
        {"scenario": "區間上緣轉弱", "entry": "反彈至 50,454.28（帶寬上界）附近轉弱，或無法站上 51,861.75（LVN）",
         "stop": "站上 51,861.75 並守住", "target": "48,150.90（本期窗內低）→ 47,616.20（12/28 日內低）",
         "rr": "約 1 : 1.9"},
        {"scenario": "跌破 12/28 低點續弱", "entry": "跌破 47,616.20 且不收回",
         "stop": "48,996.60（12/28 收盤）", "target": "46,038.25（VPVR HVN）→ 45,000.00（182 根穿越 4 次）",
         "rr": "約 1 : 1.9"},
        {"scenario": "穿越 LVN 真空帶向上", "entry": "收盤站上 51,861.75（LVN 下緣）",
         "stop": "跌回 50,454.28 之下", "target": "53,026.45（次一 LVN）→ 55,355.85",
         "rr": "約 1 : 2.5（LVN 真空帶＝快穿結構，價格在其中不易停留，故目標與止損都要放在 LVN 之外）"},
    ],
    "scenarios_5d": [
        {"name": "區間（47,343–50,454）", "prob": "50%", "desc": "延續本期：三框中性、radar 低信心、兩側支柱相當；dashboard 自報日內大單邊 24%。"},
        {"name": "測 52,000（上方裁決線）", "prob": "20%", "desc": "52,000 在 182 根完整日收盤中穿越 1 次（最近 25 根前）、距現價 +6.3%、不等於任何歷史印次 ⇒ 合格裁決線。但依規則⑫，這個距離已達 1.3 個日 ATR，屬可裁決邊緣。"},
        {"name": "測 46,000–45,000", "prob": "25%", "desc": "46,038.25 是 VPVR HVN（距現價 -5.9%）、45,000 在 182 根穿越 4 次（7–11 根前）。觸發＝FOMC 紀要偏鷹，或 Mt. Gox 的 34,358 BTC 真的出現在交易所。"},
        {"name": "尾部：貫穿 43,000", "prob": "5%", "desc": "43,000 在 182 根完整日收盤中穿越 0 次、6 個月最低收盤 43,061.40、距現價 -12.1%。依規則⑫這個距離是 2.3 個日 ATR ⇒ 本期起不再把它列為事前宣稱門檻（它連續六期不裁決）。"},
    ],
    "radar_html": RADAR_BTC,
    "urpd_html": URPD_BTC,
    "extra": (
        "<b>■ 衍生品</b>：funding 近四次 0.00002823／0.00002459／0.00003993／0.00005821（全低於 0.0001 錨）｜"
        "OI 118,186.311（去末根 +0.451%）｜taker 去末根 25h 買 120,621.3／賣 114,535.2／淨 <b>+6,086.1 BTC</b>／ratio 1.0531｜"
        f"<b style='color:{R}'>清算熱力圖／鏈上真 URPD／CME Gap 連續無源（CoinGlass 500/401）。</b><br>"
        "<b>■ Deribit 選擇權（第八期，920 檔）</b>：最大到期 <b>26MAR27 OI 93,204／PCR 0.554／Max Pain 55,000</b>"
        "（topC 65,000 3,853.8／60,000 3,527.4；topP 40,000 4,117.1）；"
        "次大 <b>29JAN27 OI 84,796／PCR 0.819／Max Pain 52,000</b>（topC 60,000 4,878.1；topP 42,000 4,290.0）；"
        f"<b style='color:{Y}'>★近月關鍵：1JAN27（本週五＝MATCH Act 硬生效日）OI 17,809／<b>PCR 1.305</b>／Max Pain 48,000"
        "＝ 近月唯一 put 偏斜的到期（上期 1.308，兩期一致）</b>；另 26FEB27 OI 30,010／PCR 0.988、25JUN27 OI 39,201／PCR 0.845、24SEP27 OI 42,443／PCR 0.971。"
        "<b>DVOL 60.4（-3.2%，dashboard）。</b><br>"
        f"<b>■ ETF 流（嚴格 as-of 口徑，reviewer 補、我採納）</b>：<b style='color:{Y}'>12/24（Christmas Eve）BTC 現貨 ETF 淨流入 $281.7M</b>"
        "（WEEX 12/25 18:49:47 標題明寫「on Christmas Eve」、Cryptopolitan 12/25 23:08:19、Bitcoin Foundation 12/25 09:38:49、TradingView 12/25 06:11:00 ＝四源一致）；"
        "<b>整個假期週淨流入僅 +$7.6M</b>（NewsCord 12/25 10:20:54）；<b>年度為首次年度淨流出 -$74.5 億</b>（Cryptonews 12/26 16:29:50）。"
        f"<b style='color:{R}'>★12/28 當日的流量在報告時點尚未發布 ⇒ 依鐵則不給數字</b>（Pluang 14:06:50 的「約 $141M」無明標 as-of；"
        "BigGo 12/28 01:55 的「¥45.6B」換算即是同一筆 12/24 的 $281.5M，不是新數字）。"
        "<b>對照：Grayscale Zcash ETF 單週 $20.5M 超過 BTC＋ETH ETF 整個聖誕週</b>（CryptoSlate 12/28 23:00:15／bloomingbit 23:38:57）——與 BTC 週度 $7.6M 互相自洽。<br>"
        f"<b style='color:{Y}'>■ 關鍵洞察（本期）：BTC 日內低點 47,616.20 @07:00Z 的那一段，最早印次不是古巴而是 Mt. Gox。</b>"
        "<b>The Block 12/28 07:01:42 報 34,358 BTC（約 16.6 億美元）關聯錢包移動，比古巴的最早印次早約 12–16 分鐘。</b>"
        "<b>而整個回升段（+2.899% 到收盤）有三個具名印次都指向「恐慌未實現」。</b>"
        f"<b style='color:{R}'>我上期查了古巴、本期查了古巴，兩期都沒查鏈上——而這條腿的機制比古巴對 BTC 專一得多。</b><br>"
        f"<b>■ Polymarket（連續第十期 http=000，但本期有第三方轉述可引）</b>：shattered.io 12/28 15:53:58"
        "「Bitcoin Dip to $47,500 Hits <b>69%</b> on Polymarket After Cuba Strike and Mt. Gox Transfer」"
        f"<b style='color:{Y}'>（★這是轉述不是我端取得的盤口，標為第三方引用；而它同時獨立佐證了 Mt. Gox 與古巴被市場並列為當日兩個驅動）</b>。"
    ),
}

# ═══════════════════════ 6-D ETH ═══════════════════════
d["s6"]["eth"] = {
    "st": ("<b>1d 中性</b>（U 1,853.928／L 1,296.262／ATR(300) 92.9443／C 1,565.76）｜"
           "<b>4h 中性</b>（U 1,693.3443／L 1,456.8457／ATR 39.4164）｜"
           "<b>1h 中性</b>（U 1,616.1371／L 1,521.1929／ATR 15.8240）"
           "<br><b>三框全中性</b>；1d ATR(14) 另為 83.9782"),
    "scorecard": [
        {"factor": "BTC 方向", "read": "BTC 24h +0.218%／UTC 日 -0.519%；三框中性、radar 偏空低信心 ⇒ BTC 自己沒方向", "score": "0"},
        {"factor": "ETH/BTC ratio", "read": ("完整日 K：12/26 0.032003／12/27 0.032034／<b>12/28 0.032122</b>／12/29 進行中 0.032136"
                                            f"<br><b style='color:{Y}'>★事前宣稱②裁決：介於 0.031722 與 0.032504 之間 ⇒ 無裁決（第二期）。"
                                            "並揭露上期用「進行中 0.031714」描述「差 0.000008 就觸發」，與完整日 K 差 1.286%。</b>"), "score": "0"},
        {"factor": "Funding Rate", "read": "radar 報 <b>-0.0001%</b>（近 120 期分位 21%）＝輕微為負｜近四次結算 0.00005893／0.00002959／0.00002764／0.00004903", "score": "+1"},
        {"factor": "Open Interest", "read": ("現 2,784,261.054｜24h 含末根 -0.138%／去末根 <b>-0.640%</b>（兩算法同向為負）｜窗內 min 2,751,729.549 @12-28 08:00Z、max 2,834,915.563 @12-27 17:00Z"
                                             f"<br><b style='color:{Y}'>★配對量（reviewer 補、我採納）：ETH 的 taker 淨賣 -22,015.7 ETH 覆蓋了 OI 降幅約 17,934 ETH 的 <b>81.5%</b>"
                                             "⇒ <b>ETH 這一側才是結構自洽的去槓桿</b>（對比 BTC 只有 8.7%）。</b>"), "score": "-1"},
        {"factor": "催化劑", "read": (f"<b style='color:{R}'>★reviewer 補上我漏掉的具名驅動，而且它直指 ETH：Bitmine（BMNR）盤前 13:30:00Z（08:30 ET）PR Newswire 公告——"
                                   "ETH 持倉 6.117M 顆、回購 2,700 萬美元自家股票，<b>且 Tom Lee 宣告停止買進 ETH</b></b>"
                                   "（unchainedcrypto 15:00:00「Bitmine Buys Back $27 Million of Its Stock After Tom Lee Calls an End to ETH Purchases」／"
                                   "CoinGape 14:53:44／CryptoPotato 18:48:00／Benzinga 16:30:05）"
                                   f"<b style='color:{Y}'>⇒ 全球最大 ETH 金庫在盤前宣告停買，這是 ETH taker 淨賣與 OI 下降最強的候選驅動，而我原稿把 ETH 的籌碼寫成「驅動待查」。</b>"), "score": "-1"},
    ],
    "bias_24h": (
        "<b>24h 預估區間 1,510.62 – 1,631.44</b>（凍結 <b>1,571.03</b> ± 1d ATR(300) 92.9443 × 0.65 ＝ ±60.414 ＝ <b>±3.846%</b>）"
        + BAND_WARN +
        "<br><b>方向：無方向（連續第七期）</b>——radar 主劇本為「<b>區間/分歧</b>（多空加權相當 5.0 vs 4.5）」，與我一致。"
        f"<b style='color:{R}'>偏空側</b>：結構 1d CVD 淨流出 -2,388,099（派發，強度 3/3）、OI 兩算法同向為負且<b>淨賣覆蓋 OI 降幅 81.5% ＝ 自洽的去槓桿</b>、"
        "<b>Bitmine 宣告停買 ETH</b>。"
        f"<b style='color:{Y}'>偏多側</b>：funding -0.0001%（分位 21%，radar 給強度 3/3）、短線 CVD 後半轉流入、"
        "ETH 24h +0.411% 是四個標的裡最強、ETH/BTC 比值連三日微升。"
        "<b>⇒ 偏空側本期首度有具名驅動（上期是「驅動待查」），但價格與 funding 都站在另一邊 ⇒ 不給方向。</b>"
    ),
    "ops": [
        {"scenario": "VAH 壓力轉弱", "entry": "反彈至 1,615.98（VAH）之下轉弱",
         "stop": "站上 1,631.44（帶寬上界）", "target": "1,531.08（本期窗內低）→ 1,519.27（12/28 日內低）",
         "rr": "約 1 : 2.4"},
        {"scenario": "跌破 12/28 低點", "entry": "跌破 1,519.27 且不收回",
         "stop": "1,573.85（12/28 收盤）", "target": "1,510.62（帶寬下界）→ 1,434.80（radar POC）",
         "rr": "約 1 : 1.5"},
        {"scenario": "站上 VAH 轉強", "entry": "收盤站上 1,615.98（VAH）",
         "stop": "1,565.00（1h ST 下緣附近）", "target": "1,631.44（帶寬上界）→ 1,693.34（4h ST 上緣）",
         "rr": "約 1 : 1.5"},
    ],
    "scenarios_5d": [
        {"name": "區間（1,511–1,631）", "prob": "50%", "desc": "radar 自己就報「區間/分歧」；三框中性、兩側支柱相當。"},
        {"name": "跟 BTC 向下", "prob": "25%", "desc": "觸發＝FOMC 紀要偏鷹 ＋ BTC 跌破 47,616.20。ETH 的 OI/taker 結構比 BTC 弱（自洽的去槓桿），故在同一個宏觀衝擊下 ETH 較脆弱。"},
        {"name": "ETH/BTC 反轉（&gt;0.032504）", "prob": "15%", "desc": "這是我上期門檻的撤回線，距現在（0.032136）只有 +1.15% ⇒ 依規則⑫這是一個距離合理、可被裁決的門檻，本期沿用。"},
        {"name": "尾部：破 1,434.80（radar POC）", "prob": "10%", "desc": "需要 Bitmine 式的停買擴散到其他 ETH 金庫，或 HY+IG 齊飆（本期兩者皆無源）。"},
    ],
    "radar_html": RADAR_ETH,
    "extra": (
        "<b>■ 衍生品</b>：OI 2,784,261.054（去末根 -0.640%，含末根 -0.138%）｜"
        "taker 去末根 25h 買 2,059,832.5／賣 2,081,848.2／淨 <b>-22,015.7 ETH</b>／ratio 0.9894｜"
        "funding radar 報 -0.0001%（分位 21%）｜"
        f"<b style='color:{R}'>Deribit ETH 未單獨取得＝連續第八期；ETH DVOL 亦未取得。</b><br>"
        f"<b>■ ETH/BTC 分析</b>：完整日 K 比值 12/26 0.032003 → 12/27 0.032034 → 12/28 0.032122 → 12/29 進行中 0.032136 ＝ <b>連續三日微升</b>。"
        f"<b style='color:{Y}'>而籌碼方向與價格相反（OI 降、淨賣、金庫停買）⇒ 這正是「價格與籌碼背離」的教科書狀態，而我不把背離本身當方向訊號</b>"
        "（背離可以用任一方向解決，它只是提高了「其中一邊要讓步」的機率，不指明哪一邊）。<br>"
        f"<b>■ 本期 ETH 的一個乾淨對照（與 BTC 並列才看得出來）</b>：<b>BTC 的主動買只有 8.7% 變成新倉（被吸收）；"
        "ETH 的主動賣有 81.5% 對應到 OI 下降（真的在平倉）。</b>"
        f"<b style='color:{Y}'>⇒ 同樣是「OI 與 taker 同時看」，BTC 的解讀是「承接」、ETH 的解讀是「去槓桿」，兩者不可互相套用。</b>"
    ),
}

# ═══════════════════════ 6-E 美股 ═══════════════════════
d["s6"]["stocks"] = {
    "gainers": [
        {"sym": "CRML（Critical Metals）", "chg": "+19.388%",
         "analysis": (
             "<b>驅動（★依鐵則判為「無共識」而非三個並列）</b>：同一個 15 分鐘窗內落下三個互相矛盾的歸因——"
             "<b>①法案成法</b>（MT Newswires 12/28 <b>14:12:03Z</b>「Update: Shares of US Chipmakers Fall, <b>Rare Earth Stocks Rise</b> Premarket…」"
             "＝比我原稿引的 24/7 Wall St 14:13:00 早 1 分鐘且同時涵蓋兩腿、TipRanks 15:05:47）"
             "<b>②中國收緊</b>（TradingKey 10:31:10；<b>而這不是空話：MOFCOM 第 62/63 號令本來就排定 12/29 生效</b>）"
             "<b>③Greenland Mines 自家新聞稿</b>（GlobeNewswire 14:00:00＝發行人自己的通訊社稿）。"
             f"<b style='color:{Y}'>依我 12/25 寫死的「一手歸因互相矛盾 ⇒ 寫無共識」，這裡正確的寫法是無共識，不是三個並列當共同支撐。</b><br>"
             "<b>ST</b>：未跑（非追蹤庫主標的、非 3.8 五標的）｜<b>方向</b>：不報（單日 +19.4% 且驅動無共識）｜"
             "<b>客觀價位（對標的本身）</b>：日線 open 3.35（跳空 +13.946%）／收 3.51／當日 H 3.85 L 2.97；"
             "<b>12/24 收 2.94 是最近一個可用的回撤參考</b>｜<b>5 日情境</b>：細則公布前此類個股由消息面主導、技術位參考價值低，"
             f"<b style='color:{R}'>風控重點是它當日全距達 29.6%（(3.85−2.97)/2.97）⇒ 任何固定百分比停損都可能在日內被掃到。</b>"
         )},
        {"sym": "USAR（USA Rare Earth）", "chg": "+13.126%",
         "analysis": (
             "<b>驅動</b>：與 CRML 同一組無共識歸因｜<b>跳空 +10.336%／盤中 +2.528%</b>（兩段都正，是稀土四檔裡唯一如此者）｜"
             "<b>ST</b> 未跑｜<b>方向</b>：不報｜"
             "<b>客觀價位</b>：日線 open 6.725／收 6.895／H 7.15 L 6.19；12/24 收 6.095｜"
             "<b>5 日情境</b>：12/29 MOFCOM 62/63 號令生效是最近的排定印次；"
             f"<b style='color:{Y}'>反向檢查提醒：腿層級 REMX 只有 +0.381%，表示資金集中在少數個股而非整腿 ⇒ 若細則不如預期，個股的回撤也會是腿層級的數十倍。</b>"
         )},
        {"sym": "ASML（艾司摩爾）", "chg": "+4.282%",
         "analysis": (
             f"<b style='color:{Y}'>★本期最有結構意義的一檔：全場唯一「正跳空 +0.633% ＋ 強盤中 +3.626%」的大型股。</b><br>"
             "<b>驅動（PLAUSIBLE，兩個解釋在本期資料上無法分離，並陳）</b>："
             "<b>①Chip Law Relief</b>——最乾淨的印次是 <b>PrimeXBT 12/28 16:03:56「ASML's U.S. shares rally as Trump lets MATCH Act proceed without his signature」</b>"
             f"（reviewer 指出我原稿引的 TradingNEWS 21:13:26 是「Price Forecast／$1,590 Upside Target」<b>預測文不是新聞印次</b>，我接受並改引 PrimeXBT）；"
             "<b>②超賣反彈</b>——TIKR 12/25 15:20:56「Lam Research Is Down 10% in a Week」、AktienCheck 12/21「ASML Stock: US Export Law Costs Just Over 2 Percent」，"
             f"<b style='color:{R}'>而上期我自己就記錄過設備腿「連續兩日逆著自己的壞消息上漲」⇒ 超賣反彈與法案解脫在本期資料上無法分離。</b><br>"
             "<b>ST</b>：未跑（非 3.8 五標的）｜<b>方向</b>：不報，但<b>事前宣稱③已成立（設備腿超額 +3.807pp，連續第二日）</b>｜"
             "<b>客觀價位</b>：日線 open 1,353.05／收 1,402.11／H 1,406.77 L 1,352.51；12/24 收 1,344.54｜"
             "<b>5 日情境</b>：BIS 實施細則是唯一能改變這條腿相對強弱的事件（時點未定）；"
             "次要印次為 24/7 Wall St 12/28 22:56:00「China's Chip Equipment Boom Challenges U.S. Suppliers」（對設備腿為中長期利空、當日未定價）。"
         )},
    ],
    "losers": [
        {"sym": "MSTR（Strategy）", "chg": "-3.490%",
         "analysis": (
             f"<b style='color:{Y}'>★具名驅動（CONFIRMED，四管道）：Strategy 整週未買任何比特幣，改花 $242.6M 回購 STRC 優先股、另募 $300M。</b>"
             "（TradingView 12/28 16:08:15「Strategy buys no Bitcoin for a week, spends $242.6M on STRC buyback」／"
             "<b>FinanceFeeds 16:24:15 標題直接寫「MSTR Stock <b>Falls as</b> Strategy Skips Bitcoin, Buys STRC」</b>／"
             "Briefs Finance 21:22:00／BeInCrypto 21:00:00「Peter Schiff Sees a Disaster Brewing」）<br>"
             "<b>量級檢定通過</b>：MSTR -3.490% 而同日 BTC UTC 日 K 只有 -0.519% ⇒ <b>差距 2.97pp 需要一個公司特異的解釋，而這個解釋存在且有時戳</b>。<br>"
             "<b>ST</b>：1d 中（U 87.5479／L 41.0621／ATR 7.7476）／4h 中（U 72.0194／L 56.5906／ATR 2.5715）／1h 中（U 66.3739／L 61.7761／ATR 0.7663）｜"
             "<b>方向</b>：不報（三框中性、radar 偏空低信心 0.0 vs 3.5）｜"
             "<b>客觀價位（對標的本身，不針對任何持倉）</b>：跳空 -4.283%（open 63.0775）／盤中 +0.828%／收 63.60；"
             "<b>12/31 選擇權 Max Pain 61.00（-4.1%）、Put 牆 40.00（OI 61,126＝全場最大）、Call 牆 65.00（33,418）、VPVR POC 60.6621、VAL 51.74</b>｜"
             "<b>5 日情境</b>：12/31 選擇權到期（Max Pain 61.00）是最近的機械印次；"
             f"<b style='color:{R}'>若「停止買幣」持續，MSTR 與 BTC 的 beta 關係會進一步脫鉤 ⇒ 它不再是 BTC 的代理，而是一檔在定價自身資本結構的公司。</b>"
         )},
        {"sym": "SMCI（美超微）", "chg": "-3.432%",
         "analysis": (
             f"<b style='color:{R}'>驅動待查</b>——我在兩個管道都沒有查到 SMCI 專屬的 12/28 一手印次（依鐵則只能寫「暫未查到」不能寫「查無」）。<br>"
             "<b>可量測的是形狀：跳空 -4.436%（全場第二深）／盤中 +1.051%</b> ⇒ 與整個市場同形狀、幅度更大 ⇒ "
             "<b>這比較像「高 beta 被無差別拋售後部分回補」，而不是個股事件</b>（但這是推測，不是查證到的因果）。<br>"
             "<b>ST</b>：未跑（非 3.8 五標的）｜<b>方向</b>：不報｜"
             "<b>客觀價位</b>：日線 open 26.452／收 26.73／H 27.09 L 26.442；12/24 收 27.68｜"
             "<b>5 日情境</b>：無排定催化；<b>反向檢查</b>：若今天真是「AI 資本支出疑慮日」，CRWV 不該 +1.297%、IGV 也不該只跌 0.629% ⇒ 該框架本期不成立。"
         )},
        {"sym": "BMNR（Bitmine）", "chg": "-2.993%",
         "analysis": (
             f"<b style='color:{Y}'>★具名驅動（reviewer 補、我採納）：盤前 13:30:00Z（08:30 ET）PR Newswire 公告——ETH 持倉 6.117M 顆、"
             "回購 2,700 萬美元自家股票，<b>且 Tom Lee 宣告停止買進 ETH</b>。</b>"
             "（unchainedcrypto 15:00:00／CoinGape 14:53:44／CryptoPotato 18:48:00／Benzinga 16:30:05）<br>"
             "<b>★時序吻合：公告在 13:30:00Z ＝ 美股開盤前 1 小時，而 BMNR 的跳空是 -3.869%（跌幅的 129%）、盤中反而 +0.911%</b>"
             f"⇒ <b style='color:{Y}'>這是本期少數「印次在跳空窗之前、且跌幅確實全在跳空」的乾淨案例。</b><br>"
             "<b>而它同時是 6-D 那條 ETH taker 淨賣 -22,015.7 的最強候選驅動</b>——全球最大 ETH 金庫宣告停買。<br>"
             "<b>ST</b>：未跑（非 3.8 五標的、無幣安永續）｜<b>方向</b>：不報｜"
             "<b>客觀價位</b>：日線 open 13.17／收 13.29／H 13.62 L 13.12；12/24 收 13.70｜"
             "<b>5 日情境</b>：與 MSTR 同一族（加密金庫股），但驅動相反方向的細節不同——MSTR 是「把現金配置到自家資本結構」，BMNR 是「停止增持 ETH ＋ 回購」，"
             "<b>兩者同日同向下跌，而且都有具名公司行動 ⇒ 這一族本期的共同主題是「金庫股不再買幣」。</b>"
         )},
    ],
    "quick": [
        {"sym": "INTC", "price": "58.44", "chg": "+2.401%", "dir": "多（當日）",
         "levels": "open 55.955／H 58.74 L 55.91；12/24 收 57.07",
         "note": "<b>跳空 -1.954%／盤中 +4.441%</b>｜具名：TipRanks 12/28 19:47:12「Intel Stock Gains amid New Chip Export Law」｜<b>★幣安永續 24h +5.034% ＝本期閘門 (a) 觸發者</b>"},
        {"sym": "LRCX", "price": "185.93", "chg": "+3.843%", "dir": "多（當日）",
         "levels": "open 176.97／H 186.75 L 176.87", "note": "<b>全場最強盤中 +5.063%</b>｜設備腿；幣安永續 24h 榜獨立佐證 +3.8%"},
        {"sym": "AMAT", "price": "303.99", "chg": "+2.175%", "dir": "多（當日）",
         "levels": "open 294.55／H 306.30 L 293.915", "note": "跳空 -0.998%／盤中 +3.205%｜<b>★設備腿最弱的一檔，而它仍高於 INTC 以外的所有邏輯腿</b>"},
        {"sym": "KLAC", "price": "141.76", "chg": "+2.280%", "dir": "多（當日）",
         "levels": "open 137.06／H 142.40 L 136.24", "note": "跳空 -1.111%／盤中 +3.429%｜設備腿"},
        {"sym": "AVGO", "price": "404.12", "chg": "+1.441%", "dir": "多（當日）",
         "levels": "open 398.54／H 404.61 L 393.622", "note": "<b>大型晶片股中唯一跳空為正（+0.040%）</b>｜驅動待查"},
        {"sym": "CRWV", "price": "57.79", "chg": "+1.297%", "dir": "多（當日）",
         "levels": "open 54.91／H 57.95 L 54.41", "note": "<b>跳空 -3.751%／盤中 +5.245%（全場第二強）</b>｜<b>★信用腿反向檢查：若今天是信用壓力日，它不該收正</b>"},
      {"sym": "MP", "price": "42.09", "chg": "+1.275%", "dir": "多（當日）",
         "levels": "open 43.00／H 43.73 L 40.59", "note": "<b>跳空 +3.465%／盤中 -2.116% ⇒ 與同腿的 CRML/USAR 盤中方向相反</b>"},
        {"sym": "UUUU", "price": "7.14", "chg": "+5.778%", "dir": "多（當日）",
         "levels": "open 7.25／H 7.30 L 6.93", "note": "<b>跳空 +7.407%／盤中 -1.517% ⇒ 全日漲幅 100% 來自跳空、盤中在吐回</b>"},
        {"sym": "REMX", "price": "47.46", "chg": "+0.381%", "dir": "中性",
         "levels": "open 47.61／H 47.90 L 46.84", "note": f"<b style='color:{R}'>★稀土腿的真實量級：個股 +19.4%／+13.1%／+5.8% 而整腿只有 +0.381%</b>"},
        {"sym": "MU", "price": "746.26", "chg": "-1.832%", "dir": "空（當日）",
         "levels": "open 725.765／H 752.85 L 725.32", "note": "<b>大型晶片股最深跳空 -4.528%／盤中 +2.824%</b>｜具名：TIKR 15:29:05「Micron Falls 2% as Trump Lets China Chip Export Bill Become Law, Calling It 'Hostile and Insulting'」"},
        {"sym": "EWY", "price": "124.96", "chg": "-1.366%", "dir": "空（當日）",
         "levels": "open 123.42／H 125.25 L 123.36", "note": "具名：TIKR 16:21:25「<b>SK hynix's China Fabs Get No Reprieve</b>」⇒ 上期 VOA 報的「南韓在華工廠可能豁免」被明確否掉"},
        {"sym": "ANT", "price": "154.16", "chg": "-1.840%", "dir": "空（當日）",
         "levels": "open 157.685／H 157.685 L 152.41", "note": "<b>跳空 +0.404%／盤中 -2.235% ＝與市場形狀相反</b>｜候選驅動（PLAUSIBLE）：Direxion 13:53:22「January Unlocks Put a <b>Billion Shares</b> on the Calendar」"},
        {"sym": "TSLA", "price": "385.83", "chg": "-1.954%", "dir": "空（當日）",
         "levels": "open 388.907／H 391.25 L 379.78", "note": "<b>跳空 -1.172%／盤中 -0.791% ＝兩段都負</b>｜1/2 Q4 交車量是唯一排定催化"},
        {"sym": "CCL / RCL / NCLH（郵輪腿）", "price": "29.50 / 297.75 / 17.92（日線 open）", "chg": "跳空 -3.311% / -3.778% / -2.873%", "dir": "空（跳空口徑）",
         "note": f"<b style='color:{Y}'>★古巴事件機制最專一的腿，而我原稿整份沒有它</b>（WSJ 12/28 16:40:41「Cruise, Airline Stocks Fall After U.S. Strike Against Cuba」）｜"
                 f"<b style='color:{R}'>★口徑誠實標明：這三檔的收盤我未取得（Yahoo 12/28 列 close＝None 且我未補 5m），故只報跳空不報全日</b>",
         "levels": "12/24 收 30.51 / 309.44 / 18.45"},
        {"sym": "SOXL / SOXS（3× 費半，dashboard）", "price": "—", "chg": "+2.24% / -2.22%", "dir": "多（當日）",
         "levels": "—", "note": "<b>SOXX +0.600% 的 3 倍約為 +1.8%，實得 +2.24% ⇒ 槓桿 ETF 欄位讀作「當日」（上期已確立此口徑）</b>"},
        {"sym": "MSTU / MSTZ（2× MSTR，dashboard）", "price": "—", "chg": "-6.67% / +6.35%", "dir": "空（當日）",
         "levels": "—", "note": "<b>MSTR -3.490% 的 2 倍約為 -6.98%，實得 -6.67% ⇒ 同樣讀作「當日」，可作為 MSTR 當日跌幅的獨立交叉驗證</b>"},
    ],
}

json.dump(d, open(OUT + ".partd", "w", encoding="utf-8"), ensure_ascii=False)
print("part D (btc/eth/stocks) ok")
