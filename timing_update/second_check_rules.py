import csv,math,statistics as st
p={}
for r in csv.DictReader(open('raw.csv',encoding='utf-8-sig')): p[r['vehicle_class'][-1],r['month'],int(r['bidding_no'])]=float(r['premium'].replace(',',''))
def nw(x,L=4):
    n=len(x); mu=st.mean(x); e=[v-mu for v in x]; g=lambda k:sum(e[i]*e[i-k] for i in range(k,n))/n
    se=math.sqrt((g(0)+2*sum((1-k/(L+1))*g(k) for k in range(1,L+1)))/n); return round(mu,2),round(math.erfc(abs(mu/se)/math.sqrt(2)),4)
def ms(c,a='2010-01',z='2026-12'): return [m for (k,m,b) in sorted(p) if k==c and b==1 and (c,m,2) in p and a<=m<=z]
g=lambda c,m:100*math.log(p[c,m,2]/p[c,m,1])
for c in 'BE':
    M=ms(c)
    for z in('2026-07','2026-12'):
        N=[m for m in M if m<=z]
        for cut in('2018-01','2018-02','2018-03','2018-04','2018-05'):
            print(c,z,cut,sum(m<cut for m in N),nw([g(c,m) for m in N if m<cut]),nw([g(c,m) for m in N if m>=cut]))
    d=[g(c,M[i])-100*math.log(p[c,M[i+1],1]/p[c,M[i],2]) for i in range(len(M)-1)]; print(c,'drift diff',nw(d),len(d))
for c,s in zip('ABCDE',(1,1,2,2,1)):
    for z in('2026-07','2026-12'):
        M=ms(c,'2019-01',z); av=st.mean((p[c,m,1]+p[c,m,2])/2 for m in M); pay=st.mean(p[c,m,s] for m in M); print(c,z,len(M),'saved',round(av-pay),round(100*(pay/av-1),2),'ties',[m for m in M if p[c,m,1]==p[c,m,2]])
for z in('2026-07','2026-12'):
    M=ms('A','2023-01',z); print('A 2023-',z,round(st.mean(p['A',m,2]-p['A',m,1] for m in M)),round(st.mean(abs(p['A',m,2]-p['A',m,1])/2 for m in M)))
