# -*- coding: utf-8 -*-
import json
p2=json.load(open('/tmp/part2.json',encoding='utf-8'))
p3=json.load(open('/tmp/part3.json',encoding='utf-8'))
p4=json.load(open('/tmp/part4.json',encoding='utf-8'))
M=lambda r,a,c,s,d,t:{"rank":str(r),"asset":a,"chg":c,"st":s,"driver":d,"leg_tag":t}
rows=p2['s4_matrix']['rows']
# 插入新枚舉的標的（依 24h% 排序位置）
rows.insert(3,M(0,"★UVXY 1.5x 短期 VIX 期貨 永續","+10.920%","—","★<b>本期新枚舉（規則㊷）</b>：波動率在週末被買，成交 $7.93M；而 VIX 凍結在 12/31 的 17.69 完全看不到這件事","波動率/避險"))
rows.insert(4,M(0,"★OXY Occidental 永續","+9.325%","—","★<b>本期新枚舉·打掉我的「需求破壞」框架</b>：能源生產者獲利預期擴張 ＝ 需求<b>無彈性</b>的供給衝擊指紋，不是需求破壞","能源股/供給衝擊"))
rows.insert(6,M(0,"★XOM ExxonMobil 永續","+6.026%","—","同上；$1.40M","能源股/供給衝擊"))
rows.insert(7,M(0,"★XLE 能源股 ETF 永續","+5.642%","—","同上；$1.84M。12/31 側 XLE 現貨僅 +0.1117% ⇒ <b>隱含 1/4 跳空約 +5.5%</b>","能源股/供給衝擊"))
rows.insert(-2,M(0,"★TBT -2x 20年期公債 永續","+1.107%","—","★<b>清掉「公債腿失明」盲區</b>：隱含 TLT -0.554%，與 TMF 腿相差 0.02pp ⇒ 互相驗證","利率/配對量"))
rows.insert(-2,M(0,"★TMF 3x 20年期公債 永續","-1.723%","—","★隱含 TLT <b>-0.574%</b> ⇒ <b>長天期殖利率週末上行了幾個 bp</b>（簿子薄 $1.10M，只作方向不作量級）","利率"))
rows.insert(-2,M(0,"IWM 羅素2000 永續","-1.073%","—","小型股相對抗跌（優於 QQQ -1.875%）⇒ 本期不是「成長殺估值」單一故事","指數"))
rows.insert(-2,M(0,"GDX 金礦商 ETF 永續","-0.785%","—","與黃金同步小跌（12/31 GDX 現貨曾 +1.3229%）；簿子極薄 $0.05M ⇒ 僅列不解讀","貴金屬股"))
# 修 XAU 與 XPT 的 driver
for r in rows:
    if r['asset'].startswith('★XAU'):
        r['driver']=("★<b>避險腿第三個觀測，寫法已升級</b>：W2 窗 -0.0014%、W1 -0.6163%，<b>而同期 OI 口數 +6.067%、成交額 $472.91M、量能最大那小時 x21.70</b>"
          " ⇒ <b>有流量、沒價格反應</b>（不是「沒人看」）。<b style='color:#ff6b6b'>14:05Z 那根的 x10.04 低於黃金自己的 p99（13.29）、價格 -0.05%／OI -0.13% 皆在雜訊內 ⇒ 不作為「黃金被賣」的證據</b>")
    if r['asset'].startswith('★CL'):
        r['driver']=r['driver'].replace("（IRGC 打沙烏地/UAE，最早印次 11:57:57Z ＝ <b>價格領先 28 分鐘</b>）",
          "（<b style='color:#ff6b6b'>催化<b>未能證實</b>——我原指的 IRGC 打沙烏地/UAE 宣稱最早印次是 ClashReport 13:26:00（秒 :00 不作錨點）／Greek City Times 13:30:52Z ＝ 晚 116 分鐘，依規則㉙ 不能算歸因</b>）")
# 去重 rank
for i,r in enumerate(rows,1): r['rank']=str(i)
p2['s4_matrix']['rows']=rows

# ===== s5 風險改寫（funding 分位假象）=====
for r in p2['s5_risk']['risks']:
    if r['risk'].startswith('★原油多頭擁擠度'):
        r['risk']=("★原油多頭擁擠：<b>以絕對水位而非分位</b>——CLUSDT <b>01-02 12:00Z 結算 funding +0.143731% ＝ 500 期最大值</b>"
          "（<b style='color:#ff6b6b'>原稿的「98 分位」是統計假象已撤回：近 120 期 117 期 funding 恰為 0，分位只在說「≠0」</b>）")
    if r['risk'].startswith('★跨資產去槓桿脈衝再現'):
        r['risk']=("★14:05Z 型的全市場同步流量脈衝再現（本期那一根：20 檔同時爆量、19 跌 1 漲、5 檔 OI 口數跨 5 窗穩健收縮）"
          "<b style='color:#aaa'>　※注意：<b>全窗並非去槓桿</b>（OI 口數 11/18 上升），此風險僅限「脈衝型」事件</b>")
    if r['risk'].startswith('信用腿'):
        r['risk']=("信用腿<b>本期完全失明</b>（HY 3.56／IG 0.96 皆 as-of 12/30 ＝ 事件之前；12/31 值要等 1/4）"
          "<b style='color:#2ecc71'>　※但<b>利率腿不失明</b>：TMF -1.723%／TBT +1.107% ⇒ 隱含 TLT 約 -0.56% ＝ 長端殖利率週末上行</b>")
p2['s5_risk']['setups'].append({"asset":"XLE / OXY / XOM","price":"66.47 / 58.27 / 174.01","pattern":"能源股單邊上行（本期新枚舉）","basis":"+5.642% / +9.325% / +6.026%；12/31 XLE 現貨僅 +0.1117% ⇒ 隱含 1/4 跳空約 +5.5%；這是「需求無彈性」的指紋"})
p2['s5_risk']['setups'].append({"asset":"TMF / TBT","price":"25.10 / 42.03","pattern":"長端殖利率週末上行","basis":"-1.723% / +1.107% ⇒ 隱含 TLT -0.574% / -0.554%（兩腿差 0.02pp）；簿子薄（$1.10M/$0.41M）只作方向"})
p2['s5_risk']['setups'].append({"asset":"UVXY","price":"18.69","pattern":"波動率被買","basis":"+10.920%（$7.93M）；VIX 凍結 17.69 看不到；1.5x 短期 VIX 期貨 ⇒ 隱含 VIX 期貨約 +7%"})

# ===== s6 BTC/ETH：DVOL 更正 + ETH span-match =====
b=p3['s6']['btc']
b['extra']=b['extra'].replace(
 "<b>Deribit DVOL 62.72（14Z 高 63.06）</b>，相對 12/31 20–23Z 的 60.05–60.52 為<b>上升</b> ⇒ 與 1/1 那次「隱波幾乎沒動」不同，<b>本期加密選擇權確實在加價</b>；ETH DVOL 67.55（14Z 高 68.02）。",
 "<b>Deribit DVOL：BTC 60.38（12/31 20Z）→ <b>63.14</b>（01-02 15Z）＝ <b>+2.76 點，確實上升</b>；ETH 68.28 → <b>68.63</b> ＝ <b>+0.35 點，幾乎持平</b></b>。"
 "<b style='color:#ff6b6b'>　★<b>原稿把 BTC 的基準（60.05–60.52）套到 ETH 頭上</b>——ETH 12/31 20–23Z 的真值是 <b>67.79–68.47</b>。「加密隱波在加價」只對 BTC 成立。</b>"
 "<b style='color:#2ecc71'><br>★而更正後的讀法<b>反而支持主軸</b>：兩條序列的高點都在 <b>01-01 23Z–01-02 00Z</b>（BTC 高 64.52、ETH 12/31 21Z 高 68.47）＝ 對應「最高領袖可能被擊斃」的傳聞；"
 "<b>今日的三件升級（撤護航／Ras Laffan／IRGC 打沙烏地）沒有把隱波推上新高，BTC 現值仍低於 00Z 高點 ⇒ 沒有人在為今天的升級搶買保護。</b></b>")
b['extra']=b['extra'].replace("★跨窗長 OI 口數符號（規則㊶）",
 "★事件窗（01-01 16Z→01-02 14Z）BTC OI 口數 <b>+1.297%</b>（全市場 11/18 上升 ⇒ <b>全窗是部位擴張不是去槓桿</b>）。★跨窗長 OI 口數符號（規則㊶）")
e=p3['s6']['eth']
e['extra']=e['extra'].replace("<b>DVOL 67.55（14Z 高 68.02，上升）</b>",
 "<b>DVOL 68.63（01-02 15Z）vs 12/31 20Z 的 68.28 ＝ <b>+0.35 點、幾乎持平</b></b><b style='color:#ff6b6b'>（原稿誤用 BTC 基準寫成「上升 +2.2 點」，已更正）</b>")
e['extra']+=("<b style='color:#ff6b6b'><br>★<b>reviewer 另指出一個跨度不一致（規則㉔ 在新位置復發），我接受</b>：OI 是「開盤瞬時快照」的端點差（23Z→14Z ＝ 39 小時），"
 "而價格是 open→close（23Z→15Z ＝ 40 小時）、taker 是 40 根加總。把 OI 也對齊到 15Z 後：<b>BTC +3.7785%（與 +3.6882% 差異無關緊要）、而 ETH 由 +1.6887% 降為 +0.6101%（縮小 64%）</b>"
 " ⇒ <b>ETH 的 OI 本來就已依窗起分位與跨窗長檢驗作廢，這一條只是第三個獨立理由。</b></b>")
for s in e['scorecard']:
    if s['factor']=='OI 與主動方':
        s['read']=s['read'].replace("亦作廢。</b>","亦作廢；<b>再加上跨度對齊（OI 端點須與價格同為 15Z）後由 +1.6887% 降為 +0.6101%、縮小 64% ＝ 第三個獨立作廢理由</b>。</b>")
json.dump(p2,open('/tmp/part2.json','w'),ensure_ascii=False)
json.dump(p3,open('/tmp/part3.json','w'),ensure_ascii=False)
print('s4 rows=',len(p2['s4_matrix']['rows']),'setups=',len(p2['s5_risk']['setups']))
