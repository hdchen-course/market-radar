# -*- coding: utf-8 -*-
import json,re,os
def grab(path, tag=None):
    t=open(path,encoding='utf-8',errors='replace').read()
    t=re.sub(r'^.*?(?=<div)','',t,flags=re.S)
    t=re.sub(r'\nrc=\d+\s*$','',t)
    # strip python warnings lines
    t="\n".join(l for l in t.split("\n") if not l.strip().startswith(('/Volumes','  l =','  expiry','Traceback','<string>')))
    return t.strip()
RAD_BTC=grab('/tmp/out_radar_btc.txt'); RAD_ETH=grab('/tmp/out_radar_eth.txt')
RAD_XAU=grab('/tmp/out_radar_xau.txt'); RAD_XAG=grab('/tmp/out_radar_xag.txt'); RAD_MSTR=grab('/tmp/out_radar_mstr.txt')
URPD=grab('/tmp/urpd.txt'); OPT=grab('/tmp/opt_mstr.txt')
VP={k:grab('/tmp/vp_%s.txt'%k) for k in ('btc','xau','xag','mstr')}
for k,v in list(VP.items())+[('radbtc',RAD_BTC),('urpd',URPD),('opt',OPT)]:
    assert v.startswith('<div'), (k, v[:80])
json.dump({"RAD_BTC":RAD_BTC,"RAD_ETH":RAD_ETH,"RAD_XAU":RAD_XAU,"RAD_XAG":RAD_XAG,"RAD_MSTR":RAD_MSTR,
           "URPD":URPD,"OPT":OPT,"VP":VP}, open('/tmp/tool_html.json','w'), ensure_ascii=False)
print("ok", {k:len(v) for k,v in VP.items()}, len(RAD_BTC), len(URPD), len(OPT))
print(OPT[:300])
