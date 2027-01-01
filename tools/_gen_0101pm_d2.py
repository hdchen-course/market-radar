#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2027-01-01-pm Part D2：補兩條本期新發現（Waystone 事件條件式結算 ＋ 銅的上影線回撤）。"""
import json, os
OUT = os.path.join(os.path.dirname(__file__), "..", "data", "2027-01-01-pm.json")
d = json.load(open(OUT + ".partd", encoding="utf-8"))

g = lambda s: f"<b style='color:#2ecc71'>{s}</b>"
r = lambda s: f"<b style='color:#ff6b6b'>{s}</b>"
y = lambda s: f"<b style='color:#f0b72f'>{s}</b>"
b = lambda s: f"<b style='color:#58c3ff'>{s}</b>"
a = lambda s: f"<b style='color:#aaa'>{s}</b>"

# 追加兩條 s0 結算列
d["s0_backtest"]["rows"].append({
    "sym": "⑩【補結算】12/31-am 的 BTC「事件條件式」（我上期為了補寬帶被盤後消息貫穿的洞而加的）",
    "pred_range": "若 Waystone 共識出現<b>破裂/延後</b>的一手印次 ⇒ 判準帶作廢，改以「退回 <b>49,075.86</b> 以下」結算；"
                  "若出現<b>共識擴大/實作時程（BIP 編號）</b>的一手印次 ⇒ 以「站穩 <b>52,644.54</b> 以上」結算",
    "pred_dir": "—（事件條件式）",
    "actual": g("★哪一支被觸發，查證結果是明確的：共識<b>沒有破裂，反而推進</b>。")
              + "一手印次三條：<b>Bitbo 12/31 07:00:00Z「Bitcoin Devs Publish <b>3 Waystone BIPs</b>, Urge Stronger Signatures」</b>"
              + r("（＝判準裡指名的「BIP 編號」條件成立）")
              + "、Bitcoin Magazine 1/1 10:41:11Z「Waystone Compromise Brings Bitcoin Developers Closer to Post-Quantum Upgrade」、"
              "Gizmodo 12/31 19:23:17Z「Bitcoin Closes in on Waystone/Hashstone Cryptography Upgrade Resolution」。"
              + "<br>⇒ 依判準應以「站穩 52,644.54 以上」結算：實際 BTC 現價 <b>49,107</b>，"
              + r("<b>290 根 5m 收盤中有 0 根 ≥52,644.54</b>（窗內最高收盤僅 50,475.3，距門檻 -4.12%）。")
              + "<br>★而另一支（本不該被觸發的）門檻反而被貫穿了：290 根 5m 收盤中 <b>14 根 &lt; 49,075.86</b>、"
              + r("<b>最長連續 9 根</b>（≥3 ⇒ 依規則㉓構成貫穿），窗內最低收盤 48,763.4、最低價 48,522.0。"),
    "result": r("<b>Bull 支結算＝明確不成立（0/290 根）。</b>")
              + g("　而這是本期最有資訊的一條，因為它是一個<b>乾淨的反向實驗</b>：")
              + "催化劑<b>改善了</b>（3 個 BIP 已發布、達成 compromise、「closes in on resolution」），"
              + r("價格卻從 12/30 的 +5.6% 完整退回，甚至貫穿了我指定給「共識破裂」情境的那條退回線。")
              + y("<br>　⇒ 推論（標為推論）：12/30 那根 +5.6% 所定價的，<b>不是</b> Waystone 的治理進展——"
                  "因為進展真的發生了而價格反向。更可能的解釋是「盤後薄量下的消息型脈衝」，"
                  "它不需要消息被否證就會自行衰減。")
              + b("<br>　方法論收穫：事件條件式判準的價值不在「猜對哪一支」，在於<b>它能讓「利多兌現而價格反向」這件事變成可裁決的事實</b>，"
                  "否則我今天只會寫「BTC 回吐，驅動待查」。"),
})

d["s0_backtest"]["rows"].append({
    "sym": "⑪【補結算】規則㉟的自我檢驗（跳空佔比不得用來證明「漲勢守住」）",
    "pred_range": "凡標的在隔夜已有交易（期貨/永續/倫敦盤），必須先印出<b>隔夜峰值與回撤比例</b>再談持續性",
    "pred_dir": "—（規則檢驗）",
    "actual": "COMEX 銅 HG=F 12/31 日 K：O 5.5930／<b>H 6.2960</b>／L 5.5930／C 5.9815（Yahoo）、本場結算 @HG.1 <b>6.026</b>。"
              + "<br>・<b>日高相對前收（5.4795，同合約 HGH27）＝ +14.9009%</b>；收盤 +9.9735%（@HG.1 口徑）／+10.1058%（Yahoo 口徑）"
              + "<br>・<b>上影線佔全日區間 44.7%</b>" + a("（lenses.py 的 L3 獨立回報 45.0%，兩路一致）")
              + "<br>・<b>自高點回撤幅度 ＝ 33.1%</b>（以 @HG.1 6.026 計）／<b>38.5%</b>（以 Yahoo 5.9815 計）"
              + a("<br>・揭露一個來源瑕疵：Yahoo 對 HG=F 的 volume 欄 12/30 與 12/31 <b>同為 3,995</b>（重複值）⇒ 該量能欄本期不採用；"
                  "lenses 的 L3「量能 3.93×」來自其自身口徑，與此不同源。"),
    "result": g("<b>規則㉟本期主動執行、並改變了結論的寫法。</b>")
              + "若只看收盤 +9.97%，會寫成「銅強勢收高」；印出隔夜/盤中峰值後真相是"
              + y("<b>「日內見過 +14.90%，收盤把其中三分之一還了回去，且留下 44.7% 的上影線」</b>")
              + "⇒ 正確敘事是「關稅定價已大致完成、延伸動能在當日稍晚即耗盡」，"
              + "這也與 SCCO 盤中 -1.5584% 的倒扣<b>互相佐證</b>（兩個獨立標的、同一個形狀）。"
              + a("　1/1 假日鏡像 COPPERUSDT -0.463% ＝ 小幅續吐，與此一致。"),
})

json.dump(d, open(OUT + ".partd2", "w", encoding="utf-8"), ensure_ascii=False)
print("part D2 ok; s0 rows =", len(d["s0_backtest"]["rows"]))
