#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-29-am Part E：targets_38 ＋ S7 ＋ S8 ＋ S9。"""
import json, os

OUT = os.path.join(os.path.dirname(__file__), "..", "data", "2026-12-29-am.json")
d = json.load(open(OUT + ".partd", encoding="utf-8"))

R = "#ff6b6b"
Y = "#f0b72f"


def frag(path):
    s = open(path, encoding="utf-8").read()
    i = s.find("<div")
    return s[i:].strip()


URPD_BTC = frag("/tmp/urpd_btc.html")
OPT_MSTR = frag("/tmp/opt_mstr.html")

SR_NOTE = ("<br><b>★S/R 鐵則：POC/HVN 是「成交量密集＝均值回歸磁吸」，只在平衡/區間盤穩健；本期五標的三框全中性＝趨勢閘門未開，故可用，"
           "但強趨勢一旦出現會直接棄守。『價格必走向密集區』是有條件傾向，不是定律。LVN 真空帶只用於風控（快穿），不當進場方向。</b>")

d["targets_38"] = {
    # ───────── XAU ─────────
    "XAU": {
        "patterns": ("<b>十字星（neutral）</b>（patterns.py 經 radar XAUUSDT --html，日線）"
                     "<br><b>方向 bias：中性</b>——十字星本身是「多空力量均衡」，在本期三框全中性的背景下不提供方向。"
                     f"<b style='color:{Y}'>★配對量：XAU 12/28 幣安 24h -0.272%、COMEX GCG27 +0.439%，兩個場所符號相反而量級都 &lt;0.5% "
                     "⇒ 與十字星的「均衡」判讀一致，這是型態與價格互相佐證的一次。</b>"),
        "supertrend": ("<b>1d 中性</b>（Upper 3,861.7539／Lower 3,360.8661／ATR(300) 83.4813／C 3,601.65）｜"
                       "<b>4h 中性</b>（U 3,698.6343／L 3,523.9157／ATR 29.1198）｜"
                       "<b>1h 中性</b>（U 3,633.8460／L 3,581.3340／ATR 8.7520）"
                       "<br><b>三框全中性＝無共振</b>；另附 1d ATR(14) ＝ 57.6433（兩個 ATR 口徑並列，不混用）"),
        "sr": ("<b>VPVR（vpvr.py，bins 自動）：POC 4,139.70｜VA(70%) 3,723.53–4,483.50</b><br>"
               "<b>壓力區（上）</b>：3,669.25(HVN)、3,723.53(VAL)、4,139.70(POC)、4,356.84(HVN)<br>"
               f"<b style='color:{R}'>支撐區（下）：sr_zones 回傳為空 ＝ 該視窗內現價下方沒有任何籌碼標籤</b><br>"
               "<b>真空帶 LVN（快穿）</b>：3,488.30、3,850.19、3,958.76、4,248.27、4,573.97<br>"
               "<b>現價 3,609.21 位於 VA 之下（偏空/支撐在 VAL）</b>"
               f"<b style='color:{Y}'>★兩層週期並報：波段層（上述日線視窗）＋週期層＝現價在 POC 之下 12.8%，這是一個「跌出整個價值區」的結構，"
               "意味著反彈時 VAL 3,723.53 會是第一道實質壓力（距現價 +3.2%）。</b>"
               "<br><b>裁決線（182 根完整日收盤重算，不沿用）</b>：下方 <b>3,500.00（穿越 0 次／182 根全在其上／-2.83%／不等於任何歷史印次）</b>、"
               "3,400.00（穿越 0 次／-5.61%）；上方 <b>3,750.00（穿越 3 次／最近 19 根前／+4.11%）</b>" + SR_NOTE),
        "bias": ("<b>條件式（不報死）</b>：<br>"
                 f"<b style='color:{R}'>偏空成立條件</b>：<b>日收跌破 3,590.00（本期窗內低）</b>且不收回 ⇒ 目標 3,548.94（182 根最低完整日收盤）→ 3,500.00（裁決線）；"
                 "強化條件＝FOMC 紀要偏鷹（Kalshi H25 ≥0.92）或實質利率恢復有源且走升。<br>"
                 f"<b style='color:{Y}'>偏多成立條件</b>：<b>日收站上 3,723.53（VAL ＝ 重回價值區）</b>並守住 ⇒ 目標 3,750.00（裁決線）→ 3,797.85；"
                 "強化條件＝紀要偏鴿（H25 ≤0.80）或古巴局勢出現<b>新的</b>實質升級印次（重複舊聲明不算）。<br>"
                 "<b>兩者皆未觸發前＝無方向（本期狀態，連續第八期）</b>：三框中性、radar 偏空但其支柱全在籌碼層、實質利率無源、DXY 口徑已更正且量級不足。"),
    },
    # ───────── XAG ─────────
    "XAG": {
        "patterns": ("<b>無明顯型態</b>（patterns.py 經 radar XAGUSDT --html，日線，detect_last 回空）"
                     "<br><b>方向 bias：無</b>——沒有型態就是沒有型態，不硬找。"
                     f"<b style='color:{Y}'>★但 radar 的 CVD 規則判讀給了一個非型態的描述：「健康下跌：價跌且資金流出／短線買盤轉弱、賣壓轉強／長短同向偏空」，"
                     "與其主劇本「偏空（高信心 0.0 vs 6.5）」一致。</b>"),
        "supertrend": ("<b>1d 中性</b>（U 49.9056／L 34.6644／ATR(300) 2.5402／C 42.00）｜"
                       "<b>4h 中性</b>（U 44.2439／L 40.3261／ATR 0.6530）｜"
                       "<b>1h 中性</b>（U 42.7810／L 41.5390／ATR 0.2070）"
                       "<br><b>三框全中性</b>；另附 1d ATR(14) ＝ 1.3171"),
        "sr": ("<b>VPVR（vpvr.py，bins 自動）：POC 42.4162｜VA(70%) 40.1294–61.1681</b><br>"
               "<b>壓力區（上）</b>：42.4162(POC)、57.9665(HVN)、61.1681(VAH)、65.2843(HVN)<br>"
               "<b>支撐區（下）</b>：40.1294(VAL)<br>"
               "<b>真空帶 LVN（快穿）</b>：39.6721、47.9046、50.6487、52.4782、55.2224、62.5401<br>"
               "<b>現價 42.2300 位於 VA 之內（區間，POC 為多空分界），且就在 POC 下方 0.27%</b>"
               f"<b style='color:{Y}'>★兩層週期並報：波段層如上；週期層＝從 POC 42.4162 往上到 HVN 57.9665 之間是連續 LVN 真空帶（47.90／50.65／52.48／55.22），"
               "意味著一旦站穩 POC，上方缺乏籌碼阻力——但同樣地，真空帶裡也沒有支撐，回落會一樣快。</b>"
               "<br><b>裁決線（182 根完整日收盤重算）</b>：下方 <b>40.00（穿越 0 次／182 根全在其上／-4.81%）</b>、38.00（穿越 0 次／-9.57%）；"
               "上方 <b>48.00（穿越 3 次／最近 43 根前／+14.23%）</b>"
               f"<b style='color:{R}'>★依本期新規則⑫，48.00 距現價 +14.2% ＝約 4.4 個日 ATR(300)，<b>過遠，不得作為事前宣稱門檻</b>；"
               "40.00 距現價 -4.81% ＝約 1.5 個 ATR，屬可用邊緣。</b>" + SR_NOTE),
        "bias": ("<b>條件式（不報死）</b>：<br>"
                 f"<b style='color:{R}'>偏空成立條件</b>：<b>日收跌破 40.1294（VAL）</b>且不收回 ⇒ 目標 40.00（裁決線）→ 39.6721（LVN，快穿）；"
                 "強化條件＝黃金同時跌破 3,590.00。<br>"
                 f"<b style='color:{Y}'>偏多成立條件</b>：<b>日收站上 42.4162（POC）</b>並守住兩日 ⇒ 目標 43.9511（帶寬上界）→ 47.9046（LVN 下緣）；"
                 "<b>強化條件（而非必要條件）</b>＝出現任何實體證據（LBMA／EFP／租賃利率本期全部無源）。<br>"
                 f"<b>兩者皆未觸發前＝無方向（連續第七期）</b>：<b style='color:{R}'>★並且必須標明「工業腿」不再是本期的判定依據</b>"
                 "——該檢定（銅對金 ≥0.5pp）已於 12/28-am 永久退役，要再用必須先寫出一個「15 分鐘內不會變號」的新定義。"),
    },
    # ───────── SOXX ─────────
    "SOXX": {
        "patterns": (f"<b style='color:{Y}'>★兩個方向相反的型態在同一根上同時觸發：<b>吞沒（bull，「今實體包昨實體＝反方反攻」）</b> ＋ "
                     "<b>鑷頂（bear，「兩根同高＋漲勢＝見頂」）</b></b>"
                     "（patterns.py，Yahoo 日線 12/28 OHLC ＝ O 139.30／H 143.425／L 138.805／C 142.61；"
                     "scan 回 {CDLENGULFING: +100, CDLTWEEZERTOP: -100}）<br>"
                     "<b>前一根完整（12/24）：紡錘線(bear) ＋ 母子(bear) ＋ 鑷頂(bear)＝三個全 bear</b>"
                     "<br><b>方向 bias：不給</b>——"
                     f"<b style='color:{R}'>兩個相反型態同根觸發，且量能只有前 20 日均的 58.7%（21,747,264 ÷ 37,057,010）⇒ 型態的續航力本來就存疑。</b>"
                     f"<b style='color:{Y}'>★口徑誠實標明：12/28 的 close 是 Yahoo chart meta 的 regularMarketPrice（142.61，已用 5m 末根逐位交叉驗證一致），"
                     "O/H/L 取自 12/28 日線列（close 欄為 None，open/high/low 皆有值）。</b>"),
        "supertrend": ("<b>1d 中性</b>（U 155.987／L 126.243／ATR(300) 4.957／C 142.61，Yahoo 2 年日線自算）｜"
                       "<b>4h 中性</b>（U 154.190／L 127.860／ATR 4.3883）｜"
                       "<b>1h 中性</b>（U 149.535／L 135.685／ATR 2.3085，Yahoo 730 日 1h，5,086 根）"
                       f"<br><b>三框全中性</b>｜<b style='color:{R}'>★誠實標明兩處限制：(1) SOXX 無幣安永續，4h 由 1h 每 4 根聚合（1,271 根），"
                       "<b>最後一組未完成</b>，其 C 141.93 落後實際收盤 142.61 ⇒ 該框方向僅為約略；"
                       "(2) 1d ATR(14) 另為 7.3156，與 ATR(300) 的 4.957 差距大（因 300 根回看期涵蓋較平靜的時段），兩者並列不混用。</b>"),
        "sr": ("<b>VPVR（Yahoo 日線餵 vpvr.vpvr → sr_zones，兩個視窗並報）</b><br>"
               "<b>① 180 根視窗：POC 170.508｜VA 139.111–197.719</b>——壓力 170.508(POC)、197.719(VAH)；"
               "<b>支撐 139.111(VAL)</b>；LVN 157.949、212.371<br>"
               "<b>② 90 根視窗：POC 143.378｜VA 128.259–171.936</b>——壓力 <b>143.378(POC，距現價僅 +0.54%)</b>、150.097(HVN)、171.936(VAH)；"
               "<b>支撐 128.259(VAL)</b>；LVN 146.738、153.457、160.177、180.335、193.774<br>"
               f"<b style='color:{Y}'>★兩個視窗給出完全不同的 POC（170.508 vs 143.378），這本身就是資訊：SOXX 在過去半年跌掉近一半，"
               "180 根的 POC 還留在高位、90 根的 POC 已經下移到現價附近 ⇒ 短週期籌碼已經重建在 143 附近，而長週期的 170 是一整片套牢區。</b><br>"
               "<b>裁決線（128 根視窗，與上期可比）</b>：上方 <b>150.00（穿越 3 次／above 94/128／+5.18%／不等於任何歷史印次）</b> ✅合格；"
               "<b>155.00 穿越 3 次但等於一個歷史收盤印次 ⇒ 直接排除</b>；145.00 穿越 7 次 ⇒ 不合格。"
               "下方 <b>127.50（穿越 2 次／above 127/128／-10.60%）</b> ✅合格；130.00 穿越 8 次 ⇒ 不合格。"
               f"<b style='color:{R}'>★視窗敏感度揭露：同樣的 150.00 在 182 根視窗是穿越 6 次（不合格）、在 128 根是 3 次（合格）"
               "⇒ 裁決線的「合格」與否對視窗長度敏感，本期沿用 128 根只為與上期可比，並同段印出 182 根的答案。</b>"
               "<br><b>6 個月（126 根）最低收盤 123.40、最高 213.587</b>" + SR_NOTE),
        "bias": ("<b>條件式（不報死）</b>：<br>"
                 f"<b style='color:{Y}'>偏多成立條件</b>：<b>日收站上 143.378（90 根 POC，+0.54%）並且量能回到 20 日均之上</b> ⇒ 目標 146.738(LVN)→150.00（上方裁決線，+5.18%）；"
                 "<b>基本面強化條件＝設備腿超額連續第三日 ≥+1.5pp（本期事前宣稱，見 footer）</b>。<br>"
                 f"<b style='color:{R}'>偏空成立條件</b>：<b>日收跌破 138.805（12/28 日內低）</b>且不收回 ⇒ 目標 135.00 → 128.259（90 根 VAL）→ 127.50（下方裁決線，-10.60%）；"
                 "強化條件＝BIS 實施細則公布且對設備商不利。<br>"
                 "<b>兩者皆未觸發前＝無方向</b>：兩個相反型態同根觸發、量能 58.7%、三框中性。"
                 f"<b style='color:{Y}'>★但本期有一條已成立的事實可寫進判讀：事前宣稱①已結算（收 142.61 &gt; 141.76 ⇒ 美國時段讀法勝），"
                 "且亞洲讀法的兩個半邊都失敗（REMX +0.381% 遠不及 +5%）⇒ 「12/28 的缺口是美國時段的事」這件事本身是確立的。</b>"),
    },
    # ───────── BTC ─────────
    "BTC": {
        "patterns": ("<b>無明顯型態</b>（patterns.py 經 radar BTCUSDT --html，日線，detect_last 回空）"
                     "<br><b>方向 bias：無</b>。radar 的 CVD 規則判讀：「健康下跌：價跌且資金流出／短線賣壓衰竭、買盤回歸（可能短彈或止穩）／長短同向偏多」"
                     f"<b style='color:{Y}'>★配對量：BTC 12/28 UTC 日 K 是 O 49,252.20 → C 48,996.60（-0.519%），"
                     "但日內走了 L 47,616.20 → 收 48,996.60 ＝ <b>自低點 +2.899%</b> ⇒ 「無型態」的另一種說法是「長下影但實體小」，"
                     "而 detect_last 沒有觸發錘子/紡錘線，表示下影的比例未達門檻。</b>"),
        "supertrend": ("<b>1d 中性</b>（U 56,172.9925／L 41,813.8075／ATR(300) 2,393.1975／C 48,695.60）｜"
                       "<b>4h 中性</b>（U 52,551.714／L 45,435.086／ATR 1,186.1047）｜"
                       "<b>1h 中性</b>（U 50,138.4129／L 47,495.3871／ATR 440.5043）"
                       "<br><b>三框全中性</b>；另附 1d ATR(14) ＝ 2,471.5763"),
        "sr": ("<b>VPVR（vpvr.py，bins 自動）：POC 63,508.75｜VA(70%) 40,797.10–78,067.50</b><br>"
               "<b>壓力區（上）</b>：63,508.75(POC)、78,067.50(VAH)、80,979.25(HVN)、83,308.65(HVN)<br>"
               "<b>支撐區（下）</b>：46,038.25(HVN)、40,797.10(VAL)<br>"
               "<b>真空帶 LVN（快穿）</b>：51,861.75、53,026.45、55,355.85、56,520.55、68,167.55、71,661.65<br>"
               "<b>現價 48,870.00 位於 VA 之內（區間，POC 為多空分界）；在 POC 之下 23.0%</b>"
               f"<b style='color:{R}'>★必須揭露的工具衝突：radar 內建的 POC 報 45,467.66、VA 43,761.92–54,754.48，與 vpvr.py 的 63,508.75／40,797.10–78,067.50 <b>完全不同</b>"
               "（視窗長度不同）。依 SOP「radar 內建僅為輔、不可取代 VPVR」，本期採 vpvr.py 的值，並同段印出 radar 的值供讀者自行判斷。</b>"
               f"<b style='color:{Y}'>★兩層週期並報：波段層如上；週期層用 urpd.py（見下方 URPD 欄）＝最大成本簇 65,408.82，現價在其下 25.2%。"
               "兩個工具一致指向「現價遠在主要籌碼/成本區之下」。</b>"
               "<br><b>裁決線（182 根完整日收盤重算）</b>：下方 <b>43,000.00（穿越 0 次／182 根全在其上／-11.76%／6 個月最低完整日收盤 43,061.40）</b>、"
               "42,000.00（穿越 0 次／-13.82%）；上方 <b>52,000.00（穿越 1 次／最近 25 根前／+6.71%）</b>、55,000.00（穿越 1 次／26 根前／+12.86%）。"
               f"<b style='color:{R}'>★依本期新規則⑫：43,000 距現價 2.3 個日 ATR、52,000 距 1.3 個 ATR ⇒ 43,000 本期起<b>不再作為事前宣稱門檻</b>（它連續六期不裁決），"
               "52,000 屬可裁決邊緣。</b>" + SR_NOTE),
        "bias": ("<b>條件式（不報死）</b>：<br>"
                 f"<b style='color:{Y}'>偏多成立條件</b>：<b>UTC 日 K 收盤站上 51,861.75（LVN 下緣）</b> ⇒ 目標 53,026.45(LVN)→55,355.85；"
                 "<b>籌碼強化條件＝OI 增量對 taker 淨買的覆蓋率回到 ≥30%</b>（本期僅 8.7% ＝主動買被吸收）。<br>"
                 f"<b style='color:{R}'>偏空成立條件</b>：<b>UTC 日 K 收盤跌破 47,616.20（12/28 日內低）</b> ⇒ 目標 46,038.25(HVN)→45,000.00；"
                 "強化條件＝Mt. Gox 的 34,358 BTC 出現在交易所流入（本期三個印次都說「未見出售跡象」）。<br>"
                 "<b>兩者皆未觸發前＝無方向（連續第八期）</b>：兩側都有真實支柱——"
                 "<b>偏多有 funding 四次結算全低於錨（首次有實據的不擁擠）、F&amp;G 12、Mt. Gox 恐慌未實現；"
                 "偏空有 radar 結構 CVD -110,769（派發）、價在 POC 與成本簇之下 23~25%、OI 只覆蓋主動買的 8.7%。</b>"),
        "urpd_html": URPD_BTC,
    },
    # ───────── MSTR ─────────
    "MSTR": {
        "patterns": ("<b>紡錘線（bear）</b>（patterns.py 經 radar MSTRUSDT --html，日線）——radar 註記「小實體＋長上下影＝動能衰竭（<b>非高檔，弱化</b>）」"
                     f"<br><b>方向 bias：弱 bear（radar 自己給強度 0/3）</b>——<b style='color:{Y}'>紡錘線在低檔的意義與在高檔相反，"
                     "radar 自己就把它弱化了。MSTR 現價 64.25 相對 182 根最高完整日收盤 169.59 已跌 62.1%，確實不在高檔。</b>"
                     f"<b style='color:{R}'>★而本期型態判讀必須讓位給具名事件：Strategy 整週未買比特幣、改花 $242.6M 回購 STRC（四管道，最早 TradingView 16:08:15）"
                     "——跌幅 -3.490% 中有 -4.283% 在跳空、盤中反而 +0.828% ⇒ 這是消息面定價不是型態演化。</b>"),
        "supertrend": ("<b>1d 中性</b>（U 87.5479／L 41.0621／ATR(300) 7.7476／C 63.86）｜"
                       "<b>4h 中性</b>（U 72.0194／L 56.5906／ATR 2.5715）｜"
                       "<b>1h 中性</b>（U 66.3739／L 61.7761／ATR 0.7663）"
                       f"<br><b>三框全中性</b>；另附 1d ATR(14) ＝ 4.8332"
                       f"<b style='color:{Y}'>★上期誠實標明「MSTR 的 4h／1h 只有方向沒有 U/L/ATR 數字、不補編」——本期已補齊："
                       "改用幣安 MSTRUSDT klines 自算 ST(300,3)，三框的 U/L/ATR 全部為實算值。</b>"),
        "sr": ("<b>VPVR（vpvr.py，bins 自動）：POC 60.6621｜VA(70%) 51.7400–130.25</b><br>"
               "<b>壓力區（上）</b>：82.0750(HVN)、96.3503(HVN)、130.25(VAH)、139.18(HVN)<br>"
               "<b>支撐區（下）</b>：60.6621(POC)、51.7400(VAL)<br>"
               "<b>真空帶 LVN（快穿）</b>：74.9374、89.2126、110.63、149.88、157.02<br>"
               "<b>現價 64.1800 位於 VA 之內（區間，POC 為多空分界）；在 POC 之上 5.8%</b>"
               f"<b style='color:{Y}'>★MSTR 是五標的中唯一「現價在 POC 之上」者 ⇒ POC 60.6621 是它的第一道籌碼支撐，而不是壓力。"
               "而選擇權的 12/31 Max Pain 61.00 與這個 POC 只差 0.56% ⇒ 兩個完全獨立的方法指向同一個價位，這是本期最乾淨的一次交叉驗證。</b>"
               "<br><b>裁決線（182 根完整日收盤重算）</b>：下方 <b>52.00（穿越 0 次／182 根全在其上／-18.62%）</b>、55.00（穿越 2 次／12 根前／-13.93%）；"
               "上方 <b>75.00（穿越 1 次／26 根前／+17.37%）</b>、70.00（穿越 3 次／19 根前／+9.55%）。"
               f"<b style='color:{R}'>★依規則⑫，52.00（-18.6% ＝ 3.9 個 ATR(14)）與 75.00（+17.4%）都過遠，不得作為事前宣稱門檻；"
               "可用的只有 70.00（+9.55% ＝ 2.0 個 ATR）與 55.00（-13.93%），而後者也在邊緣外。</b>" + SR_NOTE),
        "bias": ("<b>條件式（不報死）</b>：<br>"
                 f"<b style='color:{R}'>偏空成立條件</b>：<b>日收跌破 60.6621（VPVR POC）</b>且不收回 ⇒ 目標 55.00 → 51.74(VAL)；"
                 "<b>基本面強化條件＝Strategy 再公布一週未買幣</b>（本期已是第一週，若連續則 beta 脫鉤成立）。<br>"
                 f"<b style='color:{Y}'>偏多成立條件</b>：<b>日收站上 65.00（Call 牆 OI 33,418 ＋ γ 牆同價）</b>並守住 ⇒ 目標 70.00（上方裁決線）→ 74.9374(LVN)；"
                 "強化條件＝BTC 站上 51,861.75。<br>"
                 "<b>兩者皆未觸發前＝無方向</b>：三框中性、radar 偏空低信心（0.0 vs 3.5）、紡錘線在低檔被 radar 自己弱化。"
                 f"<b style='color:{Y}'>★而本期的主要判讀不在技術面：跌幅的 123% 在跳空、具名驅動是公司自身的資本配置決定 "
                 "⇒ 下一個可檢驗的是「這是一次性還是政策轉向」，而那要等下一份週報。</b>"),
        "options_html": OPT_MSTR,
    },
}

# ═══════════════════════ S7 ═══════════════════════
d["s7_banks"] = {
    "rows": [
        {"src": "<b>Barclays（經 24/7 Wall St. 12/28 14:57:00 轉述）</b>",
         "view": "Anthropic（ANT）股價已<b>突破 Barclays 的目標價</b>，交易於約 <b>61 倍營收</b>",
         "impact": f"<b style='color:{Y}'>ANT 當日 -1.840%（跳空 +0.404%／盤中 -2.235%，與市場形狀相反）。"
                   "這是「估值壓力」的背景而非當日印次，故 ANT 的驅動本期標 PLAUSIBLE。</b>"},
        {"src": "<b>Barron's 12/28 15:06:00</b>",
         "view": "「Nvidia Stock Hobbles Into New Year on <b>Perfect Storm of Bad Omens</b>」",
         "impact": "NVDA 當日 +0.014%（跳空 -2.239%／盤中 +2.304%）⇒ 市場沒有照這個框架定價；且其量能僅 20 日均 53.1%。"},
        {"src": "<b>Dan Niles（經 Stocktwits 12/28 19:17:13）</b>",
         "view": "「AI Stocks Could Hit a <b>'Rough' Patch In Q1 2027</b> Before The Rebound」",
         "impact": f"<b style='color:{R}'>賣方偏誤提醒：這是對未來一季的看法，不是對 12/28 的解釋，不得用來解釋當日價格。</b>"},
        {"src": "<b>Mike Khouw（CNBC 12/28 16:59:21）</b>",
         "view": "「Nvidia may be a <b>coiled spring</b> — how Mike Khouw is trading it」（選擇權台）",
         "impact": "為選擇權結構的敘事，但本期我未取得 NVDA 的選擇權鏈 ⇒ 無法用資料檢驗這個說法，僅列出。"},
        {"src": "<b>TradingNEWS 12/28 21:13:26（★已降級）</b>",
         "view": "ASML「$1,590 Upside Target on Chip Law Relief and €15.2B Q4 Guide」",
         "impact": f"<b style='color:{R}'>★我原稿把它當成 ASML 當日上漲的一手印次，對抗驗證指出它是「Price Forecast」預測文不是新聞印次，"
                   "我接受並改引 PrimeXBT 12/28 16:03:56「ASML's U.S. shares rally as Trump lets MATCH Act proceed without his signature」。</b>"},
        {"src": "<b>24/7 Wall St. 12/28 22:56:00</b>",
         "view": "「China's Chip Equipment Boom <b>Challenges U.S. Suppliers</b>」",
         "impact": f"<b style='color:{Y}'>對設備腿是中長期利空，而它發布在收盤後 ⇒ 當日未定價；"
                   "它與本期「設備腿連兩日領先」的方向相反，是下一個值得觀察的矛盾。</b>"},
        {"src": "<b>Yahoo Finance 12/28 14:38:58（分析師評等匯總）</b>",
         "view": "「Commerce.com downgraded, Chagee upgraded: Wall Street's top analyst calls」",
         "impact": f"<b style='color:{R}'>★晶片腿本期<b>沒有任何個股評等異動</b> ⇒ 設備腿 +2.2~+4.3% 的漲幅不是賣方評等驅動的，"
                   "這排除了一個常見的候選解釋。</b>"},
    ],
    "options_structure": (
        "<b>■ BTC（Deribit，第八期，920 檔）</b>：最大到期 <b>26MAR27 OI 93,204／PCR 0.554／Max Pain 55,000</b>；"
        "次大 <b>29JAN27 OI 84,796／PCR 0.819／Max Pain 52,000</b>；"
        f"<b style='color:{Y}'>★近月關鍵：<b>1JAN27（本週五＝MATCH Act 硬生效日）OI 17,809／PCR 1.305／Max Pain 48,000 ＝ 近月唯一 put 偏斜的到期</b>"
        "（上期 1.308，兩期一致 ⇒ 不是雜訊）</b>；26FEB27 PCR 0.988、25JUN27 0.845、24SEP27 0.971。"
        "<b>DVOL 60.4（-3.2%）。</b><br>"
        "<b>■ MSTR（options_maxpain.py；CBOE 403 連續第十七期 → Yahoo v7 備援，gamma/delta 為 BS 自算近似）</b>："
        "現價 63.60｜<b>最近到期 2026-12-31 Max Pain 61.00（距現價 -4.3%）</b>｜跨 3 到期合算 Max Pain 64.00｜"
        "<b>Call 牆（壓力）71.00（OI 34,257）／65.00（33,418）／115.00（30,091）</b>｜"
        "<b>Put 牆（支撐）40.00（OI 61,126＝全場最大）／50.00（42,077）／45.00（41,336）</b>｜"
        "<b>PCR OI 0.69／Vol 0.47</b>｜Gamma 近似「正γ（壓波動/黏著）」，γ 牆 call 65.00 / put 60.00。"
        f"<b style='color:{R}'>★鐵則：CBOE 延遲、OI 為 T+1 結算 ＝ 結構底稿非即時訊號；Max Pain 是機械磁吸傾向非預測；"
        "GEX 符號繫於做市商持倉假設（此處假設 long call／short put），只當量級參考、方向無法驗證。</b><br>"
        f"<b style='color:{Y}'>■ 本期最乾淨的一次交叉驗證：MSTR 的 12/31 Max Pain 61.00 與 VPVR POC 60.6621 只差 0.56%</b>"
        "——兩個完全獨立的方法（選擇權未平倉痛點 vs 成交量分布密集點）指向同一個價位。<br>"
        f"<b>■ 股市波動率結構</b>：VIX 15.43（+4.116%，日內全距 12.119%）／VXN 21.02（+4.369%，收在當日最低）／MOVE 88.688（+7.202%，日內全距 1.848%）。"
        f"<b style='color:{R}'>VIX 期限結構與 SPX GEX 本期未取得（連續第 N 期盲區）。</b><br>"
        f"<b>■ 散戶 vs 機構代理</b>：F&amp;G 12（Extreme Fear，連三日下降 16→13→12）vs BTC funding 四次結算全低於 0.0001 錨"
        f"<b style='color:{Y}'>⇒ 情緒極度恐懼但槓桿不擁擠，這兩者本期不矛盾（恐慌的人已經離場，剩下的沒有在用槓桿賭方向）。</b>"
    ),
}

# ═══════════════════════ S8 ═══════════════════════
d["s8_calendar"] = {
    "events": [
        {"date": "<b>12/28（一）已過</b>", "event": (
            "<b>美股全日交易（21:00Z 收盤）</b>｜"
            f"<b style='color:{Y}'>★達拉斯聯準製造業（12 月）15:30Z（10:30 ET）＝ 總體企業活動 <b>-1.9</b>（前值 +6.8，轉負），"
            "但<b>生產分項 +20.2</b>（前值 +4.4）＝混合報告</b>"
            "（Newsquawk 15:50:00／investingLive 15:37:16／TradingView 15:32:00／Seeking Alpha 15:34:39／Dallas Fed 自家 21:24:32"
            "「Texas manufacturing activity accelerates despite weakening perceptions of general business activity」）"
            f"<b style='color:{R}'>★這是 reviewer 補上的——我原稿寫「12/28 沒有排定數據」，而它落在盤中回補窗內。</b>｜"
            "<b>$69B 兩年期 ＋ 五年期國債標售「需求低於平均」</b>（Nasdaq 18:09:00／TipRanks 18:10:07／AktienCheck 18:11:58）｜"
            "<b>Mt. Gox 關聯錢包移動 34,358 BTC</b>（The Block 07:01:42）｜<b>美軍空襲古巴</b>（最早印次 07:13:00Z，見下方口徑註）"),
        },
        {"date": "<b>12/29（二）今日</b>", "event": (
            f"<b style='color:{Y}'>★亞洲時段已發生（台北 08:3x–10:0x）</b>：Reuters 00:48:40「<b>Asia shares gain on hopes Cuba tensions will be brief</b>」、"
            "TradingKey 00:36:24「<b>Kospi Retakes 5,200, Nikkei 225 Reclaims 60,000 as SK Hynix Surges 3%, Kioxia Gains Over 2%</b>」"
            "（NDTV Profit 00:42:16／BusinessToday 01:27:33）"
            "<b>⇒ 與幣安鏡像同向：EWY +1.343%／INTC +5.034%／NVDA +2.207%／TSM +1.685%／台股 +1.449%</b>｜"
            "<b>中國 MOFCOM 第 62/63 號令生效</b>（機器人與 AI 軟體出口許可；NewsCord 11/30、Geopolitechs 11/30 兩源）｜"
            "<b>NGF27（Jan'27）天然氣合約到期</b>（美東 12/29）｜<b>美股 22:30 開盤（冬令）</b>"),
        },
        {"date": "<b>12/30（三）</b>", "event": (
            f"<b style='color:{Y}'>★FOMC 會議紀要</b>——多管道確認日期（Gotrade 12/28 04:20:00「FOMC Minutes Dec 30」、FXStreet 12/28 03:36:07、"
            "Bloomberg 12/27 20:00:00「US Bond Market Focus Turns to Fed Minutes in Last Week of Year」、TradingKey 12/27 12:05:48、"
            "Boston Globe 12/26 04:34:00、TradingView 12/27 13:03:31「Fed's December Minutes Land <b>Wednesday</b>」）。"
            f"<b style='color:{R}'>★發布時刻：慣例為美東 14:00（19:00Z）＝台北 12/31 03:00（冬令），但<b>我與 reviewer 都查不到任何來源明寫時刻</b>"
            "⇒ 依鐵則標為「慣例時間、未經來源確認」，不寫死。</b>｜"
            "<b>這是本週唯一能移動 Kalshi 那個 0.88–0.90 的排定印次（它已連續六個交易日一格未動）</b>"),
        },
        {"date": "<b>12/31（四）</b>", "event": (
            "<b>初領失業金</b>（Admirals 12/25 17:07:11「US Jobless Claims on 31 December 2026: Real Signal or Holiday Noise?」）｜"
            "<b>中國 12 月 PMI</b>（上期列入，本期無新印次）｜<b>北京關稅豁免期限</b>（上期列入）｜"
            "<b>MSTR 選擇權到期（Max Pain 61.00）</b>"
            f"<b style='color:{R}'>★Chicago PMI 與成屋待完成銷售：我與 reviewer 在兩個管道都查不到本週的排定印次 ⇒ 依鐵則寫「暫未查到」，不憑慣例填。</b>"),
        },
        {"date": "<b>2027/1/1（五）</b>", "event": (
            f"<b style='color:{R}'>★MATCH Act 硬生效</b>（川普不簽名但讓它成法；最早印次 <b>Reuters 12/27 21:39:00 GMT「Trump will not sign China AI chip bill but will let it become law」</b>／CNN 21:39:02、"
            "其後 NBC 22:03:34／NYT 22:19:55／CBS 22:22:00／CNBC 22:40:57／WaPo 22:48:13）｜"
            f"<b style='color:{Y}'>同日 Deribit 1JAN27 到期 OI 17,809／PCR 1.305／Max Pain 48,000 ＝ 近月唯一 put 偏斜</b>｜"
            "<b>約 1/1 五角大廈磁鐵禁令（雙向，上期列入）</b>"),
        },
        {"date": "<b>2027/1/2（六）</b>", "event": "<b>Tesla Q4 交車量</b>（TSLA 本期 -1.954% 的唯一排定催化）"},
        {"date": "<b>2027/1/27-28（三、四）</b>", "event": (
            "<b>FOMC 決議</b>｜<b>Kalshi 升息 25bp ＝ $0.89（12/29 01:18:41Z 最新一筆）／12/28 n=189 筆 mean $0.8874、區間 0.88–0.90</b>"
            f"<b style='color:{Y}'>⇒ 連續第六個交易日釘住，而同期三個波動率指標全部抬升 ＝ 本期最大不對稱</b>"),
        },
        {"date": "<b>2027/1/29（五）</b>", "event": "<b>Deribit 29JAN27 到期 OI 84,796／PCR 0.819／Max Pain 52,000</b>（★Max Pain 52,000 與我獨立算出的 BTC 上方裁決線同一個數，兩期一致）"},
        {"date": "<b>2027/3/26（五）</b>", "event": "<b>Deribit 26MAR27 到期 OI 93,204（已成最大到期）／PCR 0.554／Max Pain 55,000</b>"},
        {"date": "<b>2027/7/10（六）</b>", "event": "<b>美中休戰新到期日</b>"},
        {"date": "<b>時點未定</b>", "event": (
            f"<b style='color:{R}'>★BIS 實施細則（量級最大）</b>——本期新資訊：<b>橫斷面已經不等細則就開始重排了</b>"
            "（設備腿連兩日領先、超額 +3.437pp → +3.807pp）｜"
            "<b>古巴後續升級印次（落在 12/28 收盤後，明日才定價）</b>：WSJ 23:14:00「Trump Calls Cuba Strike <b>'Phase One'</b> as Officials Question the Drone Rationale」、"
            "OPB 23:02:22「major escalation leading to a <b>diplomatic rupture</b>」、AP 12/29 00:27:00「Trump calls Cuba 'a direct threat'」、"
            "USA Today 12/29 01:25:00「Global protests rise over Cuba attacks」"),
        },
    ],
    "ranking": (
        "<b>■ 關鍵排名（依「能移動價格的量級 × 時點確定性」）</b>：<br>"
        "<b>① 12/30 FOMC 紀要</b>（唯一排定、且是唯一能動那個六日不動的 0.88–0.90 的印次；而三個波動率指標同期全部抬升 ＝ 不對稱最大處）<br>"
        "<b>② BIS 實施細則</b>（量級最大、時點未定；本期已證明市場不等它就在排橫斷面）<br>"
        "<b>③ 2027/1/1 MATCH Act 硬生效 ＋ Deribit 1JAN27（唯一 put 偏斜近月到期）</b><br>"
        "<b>④ 古巴是否從「Phase One」真的進入第二階段</b>（四個收盤後印次，明日定價；而郵輪腿 CCL/RCL/NCLH 的跳空 -2.9~-3.8% 是最專一的量尺）<br>"
        "<b>⑤ 12/29 中國 MOFCOM 62/63 號令生效</b>（稀土/設備腿的第二個排定印次）<br>"
        "<b>⑥ 12/31 初領失業金 ＋ 中國 PMI ＋ MSTR 選擇權到期（Max Pain 61.00）</b><br>"
        "<b>⑦ 1/2 Tesla Q4 交車量 → 1/27-28 FOMC → 1/29 Deribit 84,796 口 → 3/26 Deribit 93,204 口 → 美中休戰 2027/7/10</b><br>"
        f"<b style='color:{R}'>★Calendar 星期已用 `TZ=Asia/Taipei date` 逐日核對</b>：12/28 一、12/29 二、12/30 三、12/31 四、2027/1/1 五、1/2 六、1/27 三、1/28 四、1/29 五、3/26 五、7/10 六。<br>"
        f"<b style='color:{Y}'>★古巴印次的口徑爭議（誠實並列）</b>：我沿用上期記錄的最早印次 <b>Yahoo 12/28 07:13:00 GMT「Explosions heard across Havana as Trump announces US strikes」</b>"
        "（上期由對抗驗證確立，並有 cedarnews 07:15:17／CNN 07:15:38／CNBC 07:16:04 遞補）；"
        "<b>本期的 reviewer 在兩個管道都無法重現 07:13:00，它取得的最早是 CBS 07:17:00。</b>"
        "<b>依鐵則「查不到 ≠ 不存在」，我維持 07:13:00 並同段標明 reviewer 未能重現；"
        "官方一手印次另有 U.S. Department of War 12/28 17:54:34「Trump: Precision Strike 'Successful' Against Cuban Drone Threat」。</b>"
    ),
}

# ═══════════════════════ S9 ═══════════════════════
d["s9_scenarios"] = {
    "prediction_market": [
        {"item": "<b>Kalshi：2027/1 FOMC 升息 25bp（KXFEDDECISION-27JAN-H25）</b>",
         "prob": "<b>$0.89</b>（12/29 01:18:41Z 最新成交）",
         "note": "12/28 n=189 筆 mean $0.8874、區間 0.88–0.90｜<b>連續第六個交易日釘住</b>｜"
                 f"<b style='color:{Y}'>reviewer 用 trades 端點獨立重現，最新一筆連毫秒都一致（01:18:41.712131Z／$0.8900）</b>｜"
                 f"<b style='color:{R}'>★API 欄位名已從 yes_price 改為 yes_price_dollars（本期發現）；candlesticks 端點 http=200 但所有價格欄位全為 null ⇒ 僅 trades 端點可用；open_interest 仍為盲區（連續第二期）</b>"},
        {"item": "<b>Polymarket：BTC 跌到 $47,500</b>",
         "prob": "<b>69%</b>（12/28 15:53:58 第三方轉述）",
         "note": f"<b style='color:{R}'>★我端連續第十期 http=000（已確認為來源問題）。此數字來自 shattered.io 12/28 15:53:58"
                 "「Bitcoin Dip to $47,500 Hits 69% on Polymarket After Cuba Strike and Mt. Gox Transfer」"
                 "＝<b>第三方轉述不是我端取得的盤口</b>，標明以免被當成我驗證過的數字。</b>"
                 f"<b style='color:{Y}'>而它獨立佐證了 Mt. Gox 與古巴被市場並列為當日兩個驅動——這正是我原稿漏掉 Mt. Gox 的反證。</b>"},
        {"item": "<b>Manifold：BTC 2026 年底前站上 $55k</b>", "prob": "<b>4%</b>（shattered.io 12/28 15:23:57）",
         "note": "低流動性預測市場，僅列為情緒參考；與 Deribit 26MAR27 的 Max Pain 55,000 是同一個價位但不同時間框架。"},
        {"item": "<b>CME FedWatch</b>", "prob": "<b>不可達</b>", "note": "連續第 N 期盲區。"},
        {"item": "<b>加密 Fear &amp; Greed</b>", "prob": "<b>12（Extreme Fear）</b>", "note": "12/28 ＝ 13、12/27 ＝ 16 ⇒ 連續三日下降；與 funding 不擁擠並存（見 S7 末段）。"},
    ],
    "base": {"prob": "50%", "desc": (
        "<b>紀要無新資訊、震盪延續</b>。"
        "依據：strategic_dashboard 自報<b>日內大單邊僅 24%（震盪 76%）</b>、五標的三框全中性、"
        "Kalshi 連續六日釘在 0.88–0.90、信用代理幾乎不動（HYG -0.105%／JNK -0.109%）。<br>"
        "<b>可量測的預期</b>：BTC 47,343–50,454、ETH 1,511–1,631、XAU 3,558–3,667、XAG 40.65–43.95 之內；"
        "SOXX 在 138.805–143.378 之間；MSTR 在 60.66（POC）–65.00（Call 牆）之間。<br>"
        f"<b style='color:{R}'>★但這個情境的「命中」幾乎不含資訊——S0 已證明帶寬過寬、IN/OUT 由中心點決定。</b>"
    )},
    "bull": {"prob": "20%", "desc": (
        "<b>紀要偏鴿（Kalshi H25 ≤0.80）＋ 設備腿分化延續第三日</b>。"
        "<b>觸發指標</b>：Kalshi H25 跌破 0.80（目前 0.89，需要 -10pp 的重定價）；"
        "設備腿對邏輯腿超額連續第三日 ≥+1.5pp（本期 +3.807pp）。<br>"
        "<b>路徑</b>：SOXX 站上 143.378（90 根 POC）→ 146.738(LVN) → 150.00（上方裁決線，+5.18%）；"
        "BTC 站上 51,861.75(LVN) → 53,026.45；XAU 站回 3,723.53(VAL) → 3,750.00。<br>"
        f"<b style='color:{Y}'>★本情境最可檢驗的部分：設備腿超額已連續兩期成立，它是本系列唯一通過規則⑧自測且連兩期被乾淨裁決的宣稱。</b>"
    )},
    "bear": {"prob": "25%", "desc": (
        "<b>紀要偏鷹（Kalshi H25 ≥0.92）＋ 古巴真的進入「Phase One」之後</b>。"
        "<b>觸發指標</b>：Kalshi H25 站上 0.92；或郵輪腿（CCL/RCL/NCLH）再現 ≥3% 的跳空；或 MOVE 續升至 95 以上。<br>"
        "<b>路徑</b>：SOXX 跌破 138.805 → 135.00 → 128.259(90 根 VAL)；"
        "BTC 跌破 47,616.20 → 46,038.25(HVN) → 45,000.00；XAU 跌破 3,590.00 → 3,548.94 → 3,500.00（裁決線）；"
        "XAG 跌破 40.1294(VAL) → 40.00（裁決線）。<br>"
        f"<b style='color:{R}'>★本情境的早期警訊是 MOVE 而不是 VIX</b>——12/28 已經示範過：VIX 把跳空全吐回，MOVE 沒有。"
    )},
    "tail": {"prob": "5%", "desc": (
        "<b>信用壓力外溢成系統性 risk-off</b>。"
        f"<b style='color:{R}'>★本期完全無法定價這個情境</b>：FRED HY OAS 與 IG OAS 四個序列<b>我端與 reviewer 端同時 http=000</b>"
        "（這是本系列少見的兩端同時失敗），唯一的代理是 HYG -0.105%／JNK -0.109%／CRWV +1.297% ＝ 幾乎不動甚至上漲。<br>"
        "<b>觸發的客觀定義（沿用）</b>：<b>HY OAS 單日 +10bps 或破 4%，且 IG 同步走闊</b> ⇒ 此時金/加密會從承接變被拖下水。<br>"
        "<b>次要尾部</b>：① Mt. Gox 的 34,358 BTC 真的流入交易所（本期三個印次都說「未見出售跡象」）；"
        "② 日本長債 bond rout（<b>連續第九期無源</b>，最新一手仍是 12/24「Japan bond yields steady」）；"
        "③ 加密金庫股的「停止買幣」擴散（本期 MSTR 與 BMNR 同日各自宣告，是這一族的第一個共同訊號）。"
    )},
}

json.dump(d, open(OUT + ".parte", "w", encoding="utf-8"), ensure_ascii=False)
print("part E ok; targets_38 keys:", list(d["targets_38"].keys()))
