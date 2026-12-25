"""Harness wire count, length and gauge: as listed vs D-149 (README section 6.1).

Reads final/v1/cad/harness-cut-list.csv. Mass per metre and the
temperature rises (single lead in still air, 15 W/m2K) are estimates."""
import csv,re,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
G={16:(1.31,13.2,16.),18:(.82,21,11.),20:(.52,33.3,7.5),22:(.33,53,5.),24:(.2,84,3.3),26:(.13,134,2.4),28:(.08,213,1.6)}  # mm2, mohm/m, g/m insulated (E)
rows=[]
for r in csv.DictReader(open(ROOT/'final/v1/cad/harness-cut-list.csv')):
    L=r['label']; 
    if 'LAP_JOINT' in L or 'HDMI' in L: continue
    g=re.search(r'AWG(\d+)',L); g=int(g[1]) if g else None
    n=re.search(r'_(\d)XAWG',L); n=int(n[1]) if n else 1
    c=re.search(r'GH(\d+)_CABLE',L)
    if c: g,n=28,int(c[1])
    if 'MOTOR_' in L and 'CABLE_' in L: g=22
    if 'W47_LEAD' in L: g,n=28,2
    if g is None: print('??',L); continue
    rows.append((r['harness'],L,float(r['cad_mm']),int(r['cut_mm_E']),n,g,r['partial']))
def new(L,g,n):
    if re.match(r'W05t|W04',L): return 20,n
    if re.match(r'W1[37]_',L): return 22,n
    if g==18: return 20,n
    if L.startswith('W27'): return 28,5
    return g,n
for name,f in(('now',lambda L,g,n:(g,n)),('new',new)):
    m=collections.Counter(); ms=0;cnt=0
    for h,L,cad,cut,n,g,p in rows:
        g2,n2=f(L,g,n); m[g2]+=cut*n2/1000; cnt+=n2
    print(name,cnt,'wires',{k:round(v,2) for k,v in sorted(m.items())},'total m',round(sum(m.values()),1),'mass g',round(sum(v*G[k][2] for k,v in m.items()),0))
ch=[r for r in rows if r[0]=='chassis']; print('chassis conductors',sum(r[4] for r in ch),'m',round(sum(r[3]*r[4] for r in ch)/1000,2))
print('allowance share',round(sum((r[3]-r[2])*r[4] for r in rows)/sum(r[3]*r[4] for r in rows),2))
for r in rows:
    if r[5] in(16,18,20) : print(r[1],r[2],r[3],r[4],r[5],'->',new(r[1],r[5],r[4])[0])
# drops at peak
def d(mm,g,i): return round(mm/1000*G[g][1]*1.16*i,1)
print('driver R loop mV @2.4A', [d(179+98,g,2.4) for g in(16,20,22)],'L',[d(49+132,g,2.4) for g in(16,20,22)])
print('M3 in @4.93', [d(65+159,g,4.93) for g in(18,20,22)],'M2 in @2.85',[d(55+129,g,2.85) for g in(18,20,22)])
print('W13 @2.4',[d(2*(73+167),g,2.4) for g in(20,22)],'W17 @2.4',[d(2*(73+257),g,2.4) for g in(20,22)])
print('adiabatic I2t PVC to 160C', {k:round((115*v[0])**2) for k,v in G.items()})
import math
for g,od in((16,2.8),(20,2.0),(22,1.6)):
    for i in(2.4,5,15): print(g,i,'A dT~',round(i*i*G[g][1]*1.16/1000/(math.pi*od/1000*15),1))
