#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-30-am 報告：Part F — dashboard"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
OUT = os.path.join(REPO, "data", "2026-12-30-am.json")
R = "#ff6b6b"; Y = "#f0b72f"
def r(s): return f"<b style='color:{R}'>{s}</b>"
def y(s): return f"<b style='color:{Y}'>{s}</b>"

d = json.load(open(OUT, encoding="utf-8"))
p = json.load(open("/tmp/ecr1230/dashpay.json", encoding="utf-8"))

dash = {
    "summary": (
        p["summary"]
        + "<br>" + r("★本期必須揭露的三個工具口徑問題（否則讀者會被誤導）：")
        + "<b>①DXY 自報 +0.96%／+1.06%，而我直算 12/28 收 106.400 → 12/29 收 106.798 ＝ <b>+0.374%</b>"
        + r("（連續第九期同一個 bug）⇒ 以我直算為準。")
        + "<b>②NVDL（2x 多）-5.14% 與 NVD（空）-10.09% 同時為負</b>"
        + r("——同一標的的多空配對不可能同日同向，必為其中一欄的視窗/資料有誤 ⇒ <b>NVD 那一欄本期不採用</b>。")
        + "<b>③信用欄標 N/A</b>"
        + y("——那是 10:39 那次 FRED read timeout 造成的；我在 10:45 改用 20s timeout ＋ 簡單 UA 後六個序列全部成功 "
            "⇒ <b>實際值為 HY 3.52／IG 0.96（as-of 12/28），信用面並非無資料。</b>")
    ),
    "generated": p["generated"],
    "riskoff": p["riskoff"],
    "intraday": p["intraday"],
    "breadth": p["breadth"],
    "risk_rows": p["risk_rows"],
    "trend_rows": p["trend_rows"],
    "etf": p["etf"],
    "lights": p["lights"],
    "binance": p["binance"],
    "movers_up": p["movers_up"],
    "movers_dn": p["movers_dn"],
    "movers24_up": p["movers24_up"],
    "movers24_dn": p["movers24_dn"],
}
d["dashboard"] = dash
json.dump(d, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("Part F -> dashboard ok")
