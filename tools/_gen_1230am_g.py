#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-30-am 報告：Part G — 資安腿重大發現的補丁（gainers / s4 / s3 / theme）"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
OUT = os.path.join(REPO, "data", "2026-12-30-am.json")
R = "#ff6b6b"; Y = "#f0b72f"
def r(s): return f"<b style='color:{R}'>{s}</b>"
def y(s): return f"<b style='color:{Y}'>{s}</b>"

d = json.load(open(OUT, encoding="utf-8"))

CYBER = (
    "<b>■ 資安腿 12/29 的完整拆解（規則④-E：被寫進結論的腿，跳空/盤中兩個數字必填）</b><br>"
    "<table style='width:100%;border-collapse:collapse;font-size:.93em'>"
    "<tr style='border-bottom:1px solid #3a3a3a'><th style='text-align:left'>標的</th><th>前收</th><th>跳空</th><th>盤中</th><th>全日</th><th>超額 vs SPY</th><th>盤中佔比</th></tr>"
    "<tr><td><b>CIBR 資安 ETF（腿層級）</b></td><td>119.03</td><td>+0.7477%</td><td>+0.6004%</td><td><b>+1.3526%</b></td><td><b>+1.665pp</b></td><td>44.5%</td></tr>"
    "<tr><td><b>HACK 資安 ETF（腿層級）</b></td><td>153.42</td><td>+1.0429%</td><td>+0.7934%</td><td><b>+1.8446%</b></td><td><b>+2.157pp</b></td><td>43.2%</td></tr>"
    "<tr><td>S SentinelOne</td><td>34.83</td><td>+0.4881%</td><td>+4.5143%</td><td><b>+5.0244%</b></td><td>+5.337pp</td><td>90.2%</td></tr>"
    "<tr><td>OKTA</td><td>230.97</td><td>+1.5890%</td><td>+3.3498%</td><td><b>+4.9920%</b></td><td>+5.305pp</td><td>67.8%</td></tr>"
    "<tr><td>FTNT Fortinet</td><td>202.79</td><td>+0.5967%</td><td>+1.9657%</td><td>+2.5741%</td><td>+2.887pp</td><td>76.7%</td></tr>"
    "<tr><td>CHKP Check Point</td><td>186.31</td><td>+0.6334%</td><td>+1.1841%</td><td>+1.8249%</td><td>+2.138pp</td><td>65.2%</td></tr>"
    "<tr><td>PANW Palo Alto</td><td>500.11</td><td>+0.5679%</td><td>+0.9464%</td><td>+1.5197%</td><td>+1.832pp</td><td>62.5%</td></tr>"
    "<tr><td>CRWD CrowdStrike</td><td>259.28</td><td>+1.7876%</td><td>-0.2974%</td><td>+1.4849%</td><td>+1.798pp</td><td>14.3%</td></tr>"
    "<tr><td>ZS Zscaler</td><td>289.85</td><td>+1.5284%</td><td>-0.1937%</td><td>+1.3317%</td><td>+1.645pp</td><td>11.2%</td></tr>"
    "<tr style='border-top:1px solid #3a3a3a'><td><b>GOOGL（對照）</b></td><td>290.16</td><td>-0.2723%</td><td><b>-1.3201%</b></td><td><b>-1.5888%</b></td><td>-1.276pp</td><td><b>82.9%</b></td></tr>"
    "</table>"
    + y("<br><b>★這是本期最強的一個橫斷面：7 檔資安個股 7 檔全紅，而且腿層級的兩個 ETF 都有 +1.67pp／+2.16pp 的超額</b>"
        "——<b>與稀土腿恰好相反</b>（稀土腿個股橫跨 -6.30% 到 +19.09%，而腿層級 REMX 只有 -0.25% ⇒ 分化被完全吸收）。"
        "<b>腿層級有超額 ＝ 這是真的板塊輪動；腿層級沒超額 ＝ 那是個股故事。</b>這組對照是本期最乾淨的方法論示範。")
    + "<br>" + r("<b>★但時序對不上，我必須把它拆成兩半、只認其中一半：</b>")
    + "<b>我找到的最早一手印次是 Yahoo 12/29 18:57:00 GMT ＝ 13:57 ET</b>"
    "（其後 grafa.com 19:54:00／MobileSyrup 20:01:46／Decrypt 20:34:57／GBHackers 21:10:46／Gizmodo 21:30:28／"
    "<b>Reuters 22:13:28</b>／theoptimist.news 22:21:40 提到「Dec. 29 SEC 8-K, FBI Probe」／"
    "Nacionale 12/30 02:40:53「Why did Alphabet file an 8-K over the Gemini hack?」）。"
    + y("<b>13:57 ET 落在盤中（09:30–16:00 ET）⇒ 它可以解釋「盤中」那一半，解釋不了「跳空」那一半。</b>")
    + r("<br>⇒ <b>可歸因的部分：</b>GOOGL 的 -1.5888% 有 82.9% 來自盤中（-1.3201%）＝ 時序相容 ✔；"
        "S 的 +5.0244% 有 90.2% 來自盤中、FTNT 76.7%、OKTA 67.8%、PANW 62.5%、CHKP 65.2% ＝ 時序相容 ✔。")
    + r("<br>⇒ <b>不可歸因的部分：</b>腿層級的跳空（CIBR +0.7477%／HACK +1.0429% ＝ 全日的 44.5%／43.2%），"
        "以及 CRWD（跳空 +1.7876% 後盤中 -0.2974%，85.7% 來自跳空）與 ZS（跳空 +1.5284% 後盤中 -0.1937%，88.8% 來自跳空）。"
        "<b>這些跳空早於我能找到的任何一手印次 ⇒ 盤前驅動待查，我不把它算進 Gemini 的帳上。</b>")
    + y("<br>★反向檢查（我自己先做）：若「12/24 聖誕夜就發生、市場早就知道」，那 12/28 的資安腿應該已經動了 ⇒ "
        "<b>我查了：CIBR 12/28 收 119.03 vs 前收 119.20 ＝ -0.143%、HACK 12/28 +0.235% ⇒ 12/28 資安腿完全沒動。</b>"
        "所以 eu.36kr.com 12/30 01:53:48「Christmas Eve ... Triggers Cross-Board Surge」的框架與價格不符——"
        "事件可能發生在聖誕節，但<b>定價發生在 12/29，不是 12/24–12/28</b>。")
    + r("<br>★另一個我查到就必須列的衝突證據：OrcaRouter 12/30 01:05:55「Okta (OKTA) Looks 116% Overvalued: GuruFocus Stock Alert, "
        "<b>No Security Event</b>」——該則明說 OKTA 沒有資安事件 ⇒ "
        "<b>把 OKTA 的 +4.99% 歸給 Gemini 事件，至少有一個來源明確反對。兩者並列，我不替它裁決。</b>")
)

# 1) 改 gainers（12/29 漲幅前三，依美股收盤口徑）
g = d["s6"]["stocks"]["gainers"]
mp_row = g[2]
new_s = {
    "sym": "S SentinelOne", "chg": "+5.0244%（12/29 收盤；O 35.00／H 36.61／L 34.82／C 36.58，前收 34.83）",
    "analysis": (
        y("<b>驅動：Google Gemini 模型原始碼遭竊 → 資安腿重定價（時序相容、腿層級有超額）。</b>")
        + "<b>這是本期我自己查出來、且最乾淨的一個因果</b>：一手印次 Yahoo 12/29 18:57:00 GMT ＝ 13:57 ET（盤中），"
        "而 S 的 +5.0244% 有 <b>90.2% 來自盤中</b>（跳空僅 +0.4881%／盤中 +4.5143%）⇒ "
        + y("<b>時序完全相容，而且它是 7 檔資安股裡盤中佔比最高的一檔。</b>")
        + "<br><b>反向檢查（腿層級）</b>：CIBR +1.3526%／HACK +1.8446%（對 SPY -0.3128% 的超額為 +1.665pp／+2.157pp）"
        + y("⇒ <b>腿層級有超額 ＝ 真的板塊輪動，不是個股故事</b>（對照組：稀土腿的 REMX 只有 -0.25%）。")
        + "<br><b>ST：n/a</b>（幣安無 S 永續）。<b>型態</b>：O 35.00 → H 36.61 → C 36.58 ⇒ <b>收在當日最高下方 0.08%，幾乎無上影 ＝ 收盤強勢</b>。"
        + y("<br><b>方向：條件式</b>——站穩 36.61（12/29 高）＝ 延續；跌破 35.00（12/29 開）＝ 盤中漲幅全數回補。")
        + r("<br><b>5 日情境</b>：① 若 Gemini 事件被定價為持續性的「AI 模型可被竊」風險類別，資安腿的超額會延續（已寫成事前宣稱①）"
            "② 若只是一次性新聞，依歷史經驗資安腿的事件溢價通常在數日內消退 ③ 我沒有該腿的估值面資料（CIBR 2026 年漲近 85%，"
            "The Economic Times 12/09 08:00:00 ⇒ <b>該腿本來就在高位，事件溢價疊在高基期上</b>）。")
        + "<br><b>為何被選中</b>：12/29 美股收盤口徑漲幅第二、|%| ≥ 5 ⇒ 觸發 STEP 3.5 閘門 (a)。"),
}
d["s6"]["stocks"]["gainers"] = [g[0], new_s, g[1]]

# MP 移到 quick
d["s6"]["stocks"]["quick"].insert(0, {
    "sym": "MP Materials", "price": "42.77", "chg": "+1.6156%", "dir": "稀土腿·量級最小",
    "levels": "12/29 H 44.7295／L 42.17",
    "note": "上影佔全距 76.5%（三檔稀土股中最高）；市值最大卻漲最少 ⇒ 定價的是流通量/空頭集中度不是政策 beta",
})
for extra in [
    {"sym": "CIBR／HACK 資安 ETF", "price": "120.64／156.25", "chg": "+1.3526%／+1.8446%", "dir": y("腿層級有超額"),
     "levels": "—", "note": "超額 vs SPY ＝ +1.665pp／+2.157pp；跳空佔 44.5%／43.2%（早於我找到的最早印次 13:57 ET ⇒ 那一半待查）"},
    {"sym": "OKTA", "price": "242.50", "chg": "+4.9920%", "dir": "資安腿",
     "levels": "12/29 H 243.50", "note": r("跳空 +1.589%／盤中 +3.350%；但 OrcaRouter 12/30 01:05:55 明說「No Security Event」⇒ 歸因有來源反對")},
    {"sym": "FTNT Fortinet", "price": "208.01", "chg": "+2.5741%", "dir": "資安腿",
     "levels": "12/29 H 209.69", "note": "跳空 +0.597%／盤中 +1.966%；Crypto Briefing 12/29 23:36:24 直接把它歸給 Gemini 揭露"},
    {"sym": "CRWD／ZS", "price": "263.13／293.71", "chg": "+1.4849%／+1.3317%", "dir": r("跳空型·盤中轉負"),
     "levels": "—", "note": r("CRWD 跳空 +1.788% 後盤中 -0.297%／ZS 跳空 +1.528% 後盤中 -0.194% ⇒ 這兩檔的漲幅 85.7%／88.8% 來自跳空，早於任何已知印次 ⇒ 待查")},
    {"sym": "PANW／CHKP", "price": "507.71／189.71", "chg": "+1.5197%／+1.8249%", "dir": "資安腿",
     "levels": "—", "note": "盤中佔比 62.5%／65.2%，時序與 13:57 ET 印次相容"},
]:
    d["s6"]["stocks"]["quick"].append(extra)

# 2) s4 加入資安腿列（插在對應名次）
cyber_rows = [
    {"rank": "2*", "asset": "S SentinelOne <span style='opacity:.7'>(12/29收)</span>", "chg": "+5.0244%", "st": "n/a",
     "driver": y("Gemini 竊碼 → 資安腿重定價；盤中佔比 90.2%（跳空 +0.488%／盤中 +4.514%）＝ 與 13:57 ET 一手印次時序相容 ✔"), "leg_tag": "資安·事件溢價"},
    {"rank": "2**", "asset": "OKTA <span style='opacity:.7'>(12/29收)</span>", "chg": "+4.9920%", "st": "n/a",
     "driver": "同上（跳空 +1.589%／盤中 +3.350%）" + r("；但 OrcaRouter 12/30 01:05:55 明說「No Security Event」⇒ 歸因有來源反對"), "leg_tag": "資安·事件溢價"},
    {"rank": "3*", "asset": "FTNT Fortinet <span style='opacity:.7'>(12/29收)</span>", "chg": "+2.5741%", "st": "n/a",
     "driver": "Crypto Briefing 12/29 23:36:24「Fortinet stock rises 2.6% after Google discloses Gemini AI code theft」（與我量到的 +2.57% 相符）", "leg_tag": "資安·事件溢價"},
    {"rank": "3**", "asset": "HACK 資安 ETF <span style='opacity:.7'>(12/29收)</span>", "chg": "+1.8446%", "st": "n/a",
     "driver": y("★腿層級超額 +2.157pp ⇒ 這是真的板塊輪動（對照：稀土腿 REMX 只有 -0.25%）"), "leg_tag": "資安·腿層級"},
    {"rank": "3***", "asset": "CHKP Check Point <span style='opacity:.7'>(12/29收)</span>", "chg": "+1.8249%", "st": "n/a",
     "driver": "資安腿（盤中佔比 65.2%）", "leg_tag": "資安·事件溢價"},
    {"rank": "3****", "asset": "PANW Palo Alto <span style='opacity:.7'>(12/29收)</span>", "chg": "+1.5197%", "st": "n/a",
     "driver": "資安腿（盤中佔比 62.5%）", "leg_tag": "資安·事件溢價"},
    {"rank": "3*****", "asset": "CRWD CrowdStrike <span style='opacity:.7'>(12/29收)</span>", "chg": "+1.4849%", "st": "n/a",
     "driver": r("★跳空 +1.788% 後盤中 -0.297% ⇒ 85.7% 來自跳空、早於任何已知印次 ⇒ 盤前驅動待查，不計入 Gemini 帳上"), "leg_tag": "資安·待查"},
    {"rank": "3******", "asset": "CIBR 資安 ETF <span style='opacity:.7'>(12/29收)</span>", "chg": "+1.3526%", "st": "n/a",
     "driver": y("腿層級超額 +1.665pp；跳空佔 44.5%（待查）＋ 盤中佔 55.5%（相容）"), "leg_tag": "資安·腿層級"},
    {"rank": "4*", "asset": "ZS Zscaler <span style='opacity:.7'>(12/29收)</span>", "chg": "+1.3317%", "st": "n/a",
     "driver": r("★跳空 +1.528% 後盤中 -0.194% ⇒ 88.8% 來自跳空 ⇒ 同 CRWD，待查"), "leg_tag": "資安·待查"},
]
rows = d["s4_matrix"]["rows"]
d["s4_matrix"]["rows"] = rows[:2] + cyber_rows + rows[2:]

# 3) s3 的 Gemini 列改寫（原本寫「待查」，本期已查到）
for row in d["s3_consensus"]["rows"]:
    if "Gemini 竊碼" in row["theme"]:
        row["actual"] = (y("<b>7 檔資安個股 7 檔全紅、腿層級兩個 ETF 都有超額：CIBR +1.3526%（超額 +1.665pp）／HACK +1.8446%（+2.157pp）</b>")
                         + "；個股 S +5.0244%／OKTA +4.9920%／FTNT +2.5741%／CHKP +1.8249%／PANW +1.5197%／CRWD +1.4849%／ZS +1.3317%，對照 GOOGL -1.5888%")
        row["mispricing"] = (y("<b>跨公司定價確實發生了 ⇒ 我上一版寫的「待查」本期自行推翻。</b>")
                             + r("但只有一半可歸因：腿層級有 43–45% 的漲幅來自跳空，而跳空早於我找到的最早一手印次（13:57 ET）⇒ 那一半待查。")
                             + "<b>詳細拆解見 S7 的資安腿表。</b>")
d["s3_consensus"]["alert"] = d["s3_consensus"]["alert"] + "<br><br>" + CYBER

json.dump(d, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("Part G ok — s4 rows:", len(d["s4_matrix"]["rows"]), "quick:", len(d["s6"]["stocks"]["quick"]))
