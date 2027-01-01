import csv,math,statistics as st
# separate code: no pandas, no statsmodels; Newey-West (4 lags, n/(n-1) off and on) with a normal and a t reading
V={'Category '+c:c for c in 'ABCDE'}; p={}
for r in csv.DictReader(open('raw.csv',encoding='utf-8-sig')): p[V[r['vehicle_class']],r['month'],int(r['bidding_no'])]=float(r['premium'].replace(',',''))
def gaps(c,a='2010-01',z='2026-12'): return [(m,100*math.log(p[c,m,2]/p[c,m,1])) for (k,m,b) in sorted(p) if k==c and b==1 and (c,m,2) in p and a<=m<=z]
def nw(x,L=4):
    n=len(x); mu=st.mean(x); e=[v-mu for v in x]; g=lambda k:sum(e[i]*e[i-k] for i in range(k,n))/n
    s=g(0)+2*sum((1-k/(L+1))*g(k) for k in range(1,L+1)); se=math.sqrt(s/n); return mu,se,math.erfc(abs(mu/se)/math.sqrt(2))
for c in 'ABCDE':
    for z in('2026-07','2026-12'):
        x=[v for _,v in gaps(c,z=z)]; mu,se,q=nw(x); print(c,z,len(x),f'{mu:+.3f} p={q:.4f}',end=' | ')
    d=[m for (k,m,b) in p if k==c and b==1 and (c,m,2) in p and m>='2019-01']; f=sum(p[c,m,1]<p[c,m,2] for m in d); s=sum(p[c,m,1]>p[c,m,2] for m in d); print('from 2019:',len(d),'first cheaper',f,round(100*f/len(d),1),'second',s)
for c in 'ABE': print(c,[(m[5:],round(v,1),f'{100*(math.exp(v/100)-1):+.1f}%') for m,v in gaps(c,a='2026-08')])
x=[v for m,v in gaps('B')]; old=[v for m,v in gaps('B',z='2026-07')]; print('B mean, 200 months to November',round(st.mean(x[:-1]),3),'| B biggest falls',sorted(gaps('B'),key=lambda t:t[1])[:3],'E',sorted(gaps('E'),key=lambda t:t[1])[:2])
for a in('2010-01','2023-01'):
    P=[(p['A',m,1],p['A',m,2]) for (k,m,b) in p if k=='A' and b==1 and ('A',m,2) in p and m>=a]; av=st.mean(sum(q)/2 for q in P); mn=st.mean(min(q) for q in P); print('A perfect vs random',a,len(P),round(100*(1-mn/av),2),'$',round(av-mn), 'monthly %',round(100*st.mean(1-min(q)/(sum(q)/2) for q in P),2))
for c in 'ABE':
    x=[v for m,v in gaps(c,a='2014-01',z='2019-12')]; 
print('A gap abs mean',round(st.mean(abs(v) for _,v in gaps('A')),2))
