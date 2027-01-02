import json,datetime
kl=json.load(open('/tmp/kl_0102.json'))
def closeat(rows,stamp):
    for r in rows:
        t=datetime.datetime.fromtimestamp(r[0]/1000,datetime.UTC).strftime('%m-%d %HZ')
        if t==stamp: return float(r[4])
    return None
def last(rows): return float(rows[-1][4])
A='01-01 16Z'; B='01-02 02Z'
print('%-12s %10s %10s %10s  W1(16Z->now)  W2(02Z->now)'%('sym','@16Z','@02Z','now'))
res=[]
for s,rows in kl.items():
    a=closeat(rows,A); b=closeat(rows,B); c=last(rows)
    if a and b:
        w1=(c/a-1)*100; w2=(c/b-1)*100
        res.append((s,a,b,c,w1,w2))
for r in sorted(res,key=lambda x:-x[4]):
    print('%-12s %10.4f %10.4f %10.4f  %+9.4f%%  %+9.4f%%'%r)
print()
print('--- 01-02 單根量能倍數（相對前 12 根中位數）, 取最新 18 根')
import statistics
for s in ['CLUSDT','BZUSDT','NATGASUSDT','XAUUSDT','BTCUSDT','SOXLUSDT','SPYUSDT']:
    rows=kl[s]; vols=[float(r[5]) for r in rows]
    print('==',s)
    for i in range(len(rows)-18,len(rows)):
        med=statistics.median(vols[max(0,i-12):i]) or 1
        t=datetime.datetime.fromtimestamp(rows[i][0]/1000,datetime.UTC).strftime('%m-%d %HZ')
        print('   %s  C=%s  vol x%.2f'%(t,rows[i][4],vols[i]/med))
