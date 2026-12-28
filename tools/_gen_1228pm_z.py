# -*- coding: utf-8 -*-
import json,os,sys,subprocess
REPO="/Volumes/workplace/EnglishTraining/market-radar"
D={}
for p in ("a","b","c","d","e","f","g"):
    D.update(json.load(open("/tmp/part_%s.json"%p)))
dash=json.load(open("/tmp/dashpayload.json"))
keep=("summary","generated","riskoff","intraday","breadth","risk_rows","trend_rows","etf","lights","binance","movers_up","movers_dn")
dash={k:v for k,v in dash.items() if k in keep}
dash["summary"]=("Risk-Off <b>51/100</b>（🟡 中性偏謹慎，股市壓力旗標 ON）｜日內大單邊 <b>65%</b>（🚀 大單邊行情）｜📉 全面下殺（多頭 ETF 0 漲 / 5 跌）"
 "<br><b style='color:#ff6b6b'>★本期必須同段揭露的五件工具口徑（否則讀者會誤讀這個面板）</b>："
 "<br><b>① DXY 自報 +0.83%，我直算 +0.338%（Yahoo DX-Y.NYB 106.06→106.419）</b> ⇒ <b style='color:#f0b72f'>連續第十期同一個 bug；型態與上期相同（方向相同、量級 2.5 倍）。以我直算的為準。</b>獨立佐證 UUP +0.371%。"
 "<br><b>② Risk-Off 分數與日內機率在兩次執行間自己變了</b>：23:12 的那次是 <b>54/100 與 55%</b>，23:14 的那次是 <b>51/100 與 65%</b>（相隔兩分鐘）⇒ <b style='color:#ff6b6b'>這兩個數字對取樣時點高度敏感，不應被當成穩定讀數；本期採 23:14 的那組並標明。</b>"
 "<br><b>③ 槓桿 ETF 的「昨漲跌」欄標籤是錯的，值其實是當日即時</b>——<b>可驗證：MSTU -7.56% ÷ 2 ＝ -3.78%，約等於 MSTR 當日的 -4.16%／-4.46%；而 12/24 的 MSTR 是 +7.31%，其 2× 應為 +14.6%（上期面板確實顯示 MSTU +14.21%）。</b>⇒ 本期這一欄讀作「當日」。"
 "<br><b>④ 信用欄為 N/A</b>：工具內部呼叫 FRED 兩序列連續 read timeout，而<b>我手動 curl 同來源兩序列皆 HTTP 200（HY 3.55／IG 0.96，末筆皆 12/23）</b> ⇒ <b style='color:#f0b72f'>同來源兩種呼叫結果相反，本系列第四期。面板的 N/A 不代表資料不存在。</b>"
 "<br><b>⑤ Deribit 在工具內回 HTTP 400、而我手動 curl 同來源成功（984 檔全取）</b> ⇒ <b>同樣是同來源兩種呼叫結果相反（連續第四期）。面板的 DVOL 64 與我取得的 64.19 一致，故不影響結論。</b>"
 "<br><b>★面板裡本期最有資訊量的一欄是 F2（幣安美股永續全 196 檔 24h 榜）</b>：漲幅前六有三檔設備/測試股（<b>TER +3.6%／ASML +2.9%／LRCX +2.8%</b>），"
 "<b style='color:#f0b72f'>這是獨立於 Yahoo 的第二個資料源，與我在 S3/6-E 的腿間分化結論同向。</b>跌幅榜則為 USDEX -9.3%／MSTU -8.9%／DJT -8.5%／MRNA -6.5%／SKUU -5.9%／KORU -5.7%。")
D["dashboard"]=dash
D["footer"]=("<b>■ STEP 3.5 對抗式驗證閘門（逐條查證後回答，不憑印象）</b>："
 "<br><b style='color:#ff6b6b'>(a) 追蹤資產庫任一標的 |24h%| ≥ 5.0 ？【是】</b>——<b>MSTR 幣安永續 -5.067%</b>（庫外另有 CRML +5.799%／USAR +7.793%／UUUU +6.519%／SOXS +2.975%）。"
 "<br><b>(b) Calendar 當日或 Google News RSS 當日查到 FOMC／CPI／PCE／非農／Fed 官員談話／關稅或地緣突發 ？【是】</b>——"
 "<b>①美軍空襲古巴（地緣突發，十五家以上一手印次，最早 Yahoo 07:13:00 GMT）②MATCH Act 無簽名成法（政策，NBC 12/27 22:03:34 起）③11 月商品貿易逆差創紀錄（數據，13:30:00 GMT）④新加坡刑事起訴 Megaspeed（執法，最早 06:00:00）⑤中國新出口管制提案（09:12:21）</b>。"
 "<b>※ 已先查 Calendar 與 RSS 後才回答；並經查證確認 12/28 無任何 Fed 官員談話（查證後的「沒有」）。</b>"
 "<br><b>(c) 本 session 對話出現進場/出場/加碼/減碼/賭反彈等持倉動作詞 ？【否】</b>——使用者本期僅下 `/dailyecreport`，無持倉動作詞。"
 "<br><b style='color:#ff6b6b'>⇒ (a)(b) 皆為【是】＝ 已開獨立 general-purpose subagent 跑對抗式驗證（並已先跑 lenses.py 鏡頭層取機械紅旗當彈藥，NVDA／SI=F／GC=F 三個標的，rc=0）。</b>"
 "本期送審 15 條宣稱，<b>reviewer 攻破 5 條、降級 3 條、確認 7 條，另補 8 項我漏掉的事實與 2 項「它查了又否證」的誠實回報</b>；"
 "<b>我對 5 條被攻破的逐條獨立重跑（WTI 5 分鐘、COMEX GCG27 5 分鐘、BTC OI 破位窗、RSP−SPY 126 日分位、taker 明確區間）後全部接受。裁決全文見 Section 「對抗式驗證裁決」（共 27 條）。</b>"
 "<br><br><b>■ 工具狀態（STEP 3.6／3.7／3.8，每個二擇一、不得留白）</b>："
 "<b>lenses.py ✅ 已跑</b>（NVDA／SI=F／GC=F；NVDA L3 紅旗＝量能僅 20 日均 13%＝破位無量；L4 無紅旗）"
 "｜<b>silver_daily.py ✅ 已跑 rc=0</b>（6-B 含 tilt +2／COT 20,607 口／三尺度 88.0%・94.1%・33.6%／26 週全距 13,423）"
 "｜<b>radar.py ✅ BTC＋ETH 兩個 --html 已跑 rc=0</b>（另加跑 XAU／XAG／MSTR 共五個）"
 "｜<b>vpvr.py ✅ 五標的已跑</b>（BTC／XAU／XAG／MSTR 走幣安；SOXX 走 Yahoo 日線餵 vpvr.vpvr→sr_zones，兩個視窗 180/90 根）"
 "｜<b>patterns.py ✅ SOXX 已跑</b>（detect_last 兩組並印：進行中末根＋前一根完整）"
 "｜<b>urpd.py ✅ 已跑</b>｜<b>options_maxpain.py ✅ 已跑</b>（CBOE 403 連十六期→Yahoo v7 備援成功）"
 "｜<b>strategic_dashboard.py ✅ 已跑</b>（口徑五項已揭露）"
 "<br><br><b>■ STEP 3.8 五標的四件（XAU／XAG／SOXX／BTC／MSTR）全數齊備</b>，另含 BTC URPD ⑥ 與 MSTR 選擇權籌碼 ⑤。"
 "<b style='color:#f0b72f'>★誠實標明兩處「未跑而非編造」：(1) MSTR 的 4h／1h SuperTrend 只有方向（radar 所報的全中性）沒有 U/L/ATR 數字，我不補編；(2) SOXX 的 4h 由 1h 每 4 根聚合、最後一組未完成，其 c143.01 落後現價，該框方向僅為約略。</b>"
 "<br><br><b>■ 本期新增/變更的盲區</b>：<b style='color:#ff6b6b'>CNBC @XX.1 整條 Access Denied（Akamai，兩種端點皆然）＝ 新增盲區，12/24 訂的規則②失效、由本期規則⑦取代</b>；"
 "<b>日本 10Y/30Y JGB 連續第八期無源</b>（Yahoo 四代號全 Not Found；RSS 最新一手為 The Economic Times 12/24 05:37:38「Japan bond yields <b>steady</b>」⇒ 只能說 12/24 無 bond rout）；"
 "<b>德國 10Y Bund 連續第五期無源</b>（^GDBR10 Not Found）；<b>Polymarket http=000 連續第十期（已確認為來源問題）</b>；<b>CME FedWatch 不可達</b>；"
 "<b>CoinGlass 500/401 ⇒ 清算熱力圖／鏈上真 URPD／CME Gap 皆未取得</b>；<b>LBMA／EFP／租賃利率無源 ＝ 白銀實體證據完全空白</b>；"
 "<b>ETH DVOL 未單獨取得</b>；<b>VIX 期限結構與 SPX GEX 未取得</b>；<b>12/29–12/31 當週完整美國數據清單建立不起來</b>；<b>REMX 成分與權重兩端皆查不到</b>；"
 "<b>Kalshi 的 OI/volume 在對抗驗證端回 null、未能重現</b>；<b>南非幣的精確日變動本期未取得（只引三家來源的宣稱，不自編數字）</b>；"
 "<b>本期未取得任何投行正式研究 ⇒ S7 第七列誠實寫「我沒有」</b>。"
 "<br><br><b>■ 本期寫死的新規則（五條，全部源於本期被打掉的宣稱）</b>："
 "<b>⑦商品百分比必須報「明確月份的單一合約代號」＋該合約自身的前收，且優先採成交量最大的月份</b>（本期 Brent 活躍月為 Mar'27 BZH27，量 15,343 vs Feb'27 的 3,604）；連續代號只准當交叉檢查。"
 "<b>⑧任何事前宣稱寫下前，必須先通過「它在相反情境下會不會也被滿足」的自測</b>（ETH 的「OI ≤-1% 且價跌」在任何去槓桿日都成立 ＝ 描述不是檢驗）。"
 "<b>⑨事前宣稱若以「收盤」為規格，不得在盤中期（pm）裁決</b>。"
 "<b>⑩任何「某事件造成某資產變動」的宣稱，必須用該資產在事件時點的分鐘級資料檢驗，禁用全日變動代表之——而且這條在「否證」方向同樣適用</b>（本期我在否證方向犯了它：用全日油價去否證一個 07:13Z 的事件）。"
 "<b>⑪廣度/分化類指標（等權 vs 市值權、板塊價差）必須同段印出自己的歷史分布分位，否則不得寫進結論</b>（RSP−SPY 今日 +0.351pp ＝ 第 43 百分位，中位數 0.398pp）。"
 "<br><br><b>■ 下期（12/29 二）必須結算的事前宣稱（每一條都附可證偽門檻，且每一條都已通過規則⑧的自測）</b>："
 "<br><b>① 順延自本期（規則⑨）：12/28 美股<b>收盤</b>（21:00Z）後結算晶片腿二選一</b>——"
 "<b>若 SOXX 收盤 > 141.76（12/24 收）＝ 美國時段讀法勝；若 SOXX 收盤 < 139.30（今日 open ＝ 缺口下緣）＝ 亞洲時段讀法勝；介於兩者 ＝ 無裁決。</b>"
 "<b style='color:#f0b72f'>※ 本期補定義：稀土那一半改以腿層級（REMX）為準，不用 4 檔中 3 檔的模糊規則。</b>"
 "<br><b>② 順延自本期（規則⑨）：ETH/BTC 比值（以 12/28 完整日 K 相除）</b>——<b>&lt; 0.031722 ＝「相對走弱」成立／&gt; 0.032504 ＝ 該腿反轉、我撤回</b>（進行中 0.031714，差 0.000008）。"
 "<br><b style='color:#ff6b6b'>③ 新增（本期最強的可檢驗結構，且通過規則⑧自測——它是相對量，下跌日不會自動滿足）</b>：<b>設備腿（ASML／LRCX／AMAT／KLAC 等權平均）對邏輯/記憶/光通訊腿（NVDA／MU／AMD／TSM／COHR 等權平均）的日報酬超額</b>。"
 "本期 ＝ <b>+1.518% −（-1.919%）＝ +3.437pp</b>。<b>門檻：次一交易日 ≥ +1.5pp ＝ 分化延續（「法案落地後按曝險重排」成立）／≤ -1.5pp ＝ 反轉（我撤回該框架）／介於 ±1.5pp ＝ 無資訊。</b>"
 "<br><b>④ 新增（天然氣，乾淨二元、兩個分支都不會自動滿足）</b>：<b>Jan'27（NGF27）12/29 到期後，Feb'27（NGG27）相對今日收盤</b>——"
 "<b>反彈 ≥ +5% ＝ 今日的跌幅有顯著的到期機制成分／再跌 ≥ 5% ＝ 暖冬基本面定價為主、到期機制可忽略／介於 ±5% ＝ 無裁決。</b>"
 "<br><b>⑤ 新增（.MOVE 的兩個候選來源，本期無法裁決、設計成下期可裁決）</b>：<b>若 .MOVE 續升而 10Y 日變動仍在 ±3bp 內 ＝ 供給/波動率故事（標售）；若 10Y 單日變動 &gt; 5bp ＝ 水平重定價（政策）。</b>"
 "<br><b>⑥ 沿用：12/30 FOMC 紀要後 Kalshi H25 ≥0.92 ＝ 鷹派確認／≤0.80 ＝ 路徑鬆動／0.85–0.91 ＝ 無資訊</b>（今日 0.88，五日未動）。"
 "<b style='color:#f0b72f'>★並且下期必須重新嘗試取得 Kalshi 的 open_interest 時序（本期我端有、對方端全 null），或明確記為持續盲區。</b>"
 "<br><br><b>■ 關鍵（依「能移動價格的量級 × 時點確定性」）</b>："
 "<b>BIS 實施細則</b>（量級最大、時點未定；本期新資訊 ＝ 橫斷面已經不等細則就開始重排）→ "
 "<b>12/28 21:00Z 收盤（本期兩條順延宣稱的結算點）</b>→ "
 "<b>12/29 @NGF27 到期 ＋ 中國 MOFCOM 62/63 號令生效</b>→ "
 "<b>12/30 FOMC 紀要</b>（唯一能動 Kalshi 0.88 的排定印次，而今天那 0.88 穿過三個頭條一格未動）→ "
 "<b>12/31 中國 PMI ＋ 北京關稅豁免期限 ＋ MSTR 選擇權到期（Max Pain 61.00）</b>→ "
 "<b style='color:#ff6b6b'>2027/1/1 MATCH Act 硬生效（而 Deribit 1JAN27 是近月唯一 put 偏斜的到期，PCR 1.308）</b>→ "
 "<b>約 1/1 五角大廈磁鐵禁令（雙向）</b>→ <b>1/2 Tesla Q4 交車量（TSLA 今日驅動待查的唯一解）</b>→ "
 "<b>1/27-28 FOMC</b>→ <b>1/29 Deribit 84,424 口到期</b>→ <b>3/26 Deribit 92,755 口（已成最大到期）</b>→ <b>美中休戰 2027/7/10</b>。"
 "<br><br><b>■ 驗證紀錄</b>：schema VALID ＋ <b>Gate E 四個工件皆新鮮（tpe_date 2026-12-28：radar／silver／urpd／options）</b> ＋ 零簡體掃描通過 ＋ "
 "<b>除息掃描 12/26–12/28 全追蹤庫（39 檔，含新增的設備腿與稀土腿）零命中</b> ＋ "
 "<b>Calendar 星期已用 `TZ=Asia/Taipei date` 逐日核對（12/28 一、12/29 二、12/30 三、12/31 四、2027/1/1 五、1/2 六、1/27 三、1/28 四、1/29 五、3/26 五、7/10 六）</b>。"
 "<br>※ 免責：本報告為量化觀察與結構底稿，<b>非投資建議</b>；所有 S/R 為籌碼磁吸傾向而非定律，強趨勢盤會直接棄守；"
 "操作表中的進場／止損／目標皆為對標的本身的通用客觀價位，<b>不針對任何特定持倉</b>。")
out=os.path.join(REPO,"data","2026-12-28-pm.json")
json.dump(D,open(out,"w"),ensure_ascii=False,indent=1)
print("written",out,os.path.getsize(out),"bytes")
print("top keys:",list(D.keys()))
r=subprocess.run([sys.executable,os.path.join(REPO,"tools","validate_report.py"),out],capture_output=True,text=True)
print("VALIDATE rc=",r.returncode); print(r.stdout[-3000:]); print(r.stderr[-2000:])
