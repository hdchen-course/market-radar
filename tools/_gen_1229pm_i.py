#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-29-pm：Part I — schema 正規化（rank/leg_tag/severity/price/verdict enum）。已套用。"""
import json, re, os
p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "2026-12-29-pm.json")
d = json.load(open(p, encoding="utf-8"))
for i, row in enumerate(d["s4_matrix"]["rows"]):
    row["rank"] = str(row.get("rank") or i + 1)
    if not (row.get("leg_tag") or "").strip(): row["leg_tag"] = "—"
for x in d["s5_risk"]["risks"]: x["severity"] = int(str(x["severity"]))
for s in d["s5_risk"]["setups"]:
    if "price" in s: continue
    a = s["asset"]; m = re.match(r"^(.*?)\s+([0-9][0-9,\.]*)$", a)
    if m: s["asset"], s["price"] = m.group(1), m.group(2)
    else:
        m2 = re.match(r"^(.*?)（(.+?)）$", a)
        s["asset"], s["price"] = (m2.group(1), m2.group(2)) if m2 else (a, "—")
for v in d["adversarial"]["verdicts"]:
    full = v["verdict"]
    e = "REFUTED" if "REFUTED" in full else ("CONFIRMED" if "CONFIRMED" in full else "PLAUSIBLE")
    if full != e: v["note"] = "<b>裁決全文：" + full + "</b><br>" + v["note"]
    v["verdict"] = e
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("normalized")
