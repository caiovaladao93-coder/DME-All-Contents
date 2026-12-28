"""Trilha original de 9 s a 120 BPM com pops, whooshes e ding nos eventos do vídeo. python3 scripts/trilha.py"""
import numpy as np, wave, os
SR=44100; D=9.5; n=int(SR*D); t=np.arange(n)/SR; y=np.zeros(n)
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def add(sig,at):
    i=int(at*SR); j=min(n,i+len(sig)); y[i:j]+=sig[:j-i]
def env(d,a=.005,r=None):
    m=int(d*SR); e=np.ones(m); k=int(a*SR); e[:k]=np.linspace(0,1,k); e*=np.exp(-np.arange(m)/SR/(r or d/4)); return e
beat=0.5
for b in range(int(D/beat)):
    at=b*beat
    if at>8.9: break
    kk=np.sin(2*np.pi*np.cumsum(np.linspace(140,50,int(.18*SR)))/SR)*env(.18,.002,.05); add(kk*.55,at)
    if b%2: add(np.random.default_rng(b).normal(0,1,int(.12*SR))*env(.12,.001,.03)*.12,at)
    add(np.random.default_rng(100+b).normal(0,1,int(.04*SR))*env(.04,.001,.01)*.05,at+beat/2)
prog=[(0,[262,330,392]),(2,[220,262,330]),(4,[175,220,262]),(6,[196,247,294]),(8,[262,330,392])]
for s,ch in prog:
    for k in range(8):
        f=ch[k%3]*2; at=s+k*0.25
        if at>9.1: break
        tt=np.arange(int(.22*SR))/SR; add(np.sin(2*np.pi*f*tt)*(1+.3*np.sin(2*np.pi*3*f*tt))*env(.22,.003,.06)*.10,at)
    tt=np.arange(int(2*SR))/SR; add(sum(np.sin(2*np.pi*f/2*tt) for f in ch)*np.minimum(1,tt/.05)*np.exp(-tt/1.2)*.05,s)
EV=[(0.1,'pop'),(1.7,'whoosh'),(1.9,'whoosh'),(2.1,'whoosh'),(2.3,'whoosh'),(3.93,'pop'),(4.23,'pop'),(4.71,'pop'),(5.09,'pop'),(5.5,'swap'),(6.23,'ding'),(6.7,'pop')]
for at,k in EV:
    if k=='pop':
        tt=np.arange(int(.09*SR))/SR; add(np.sin(2*np.pi*np.cumsum(np.linspace(500,1100,len(tt)))/SR)*env(.09,.002,.03)*.35,at)
    elif k=='whoosh':
        m=int(.3*SR); nz=np.random.default_rng(int(at*10)).normal(0,1,m); nz=np.convolve(nz,np.ones(12)/12,'same'); add(nz*np.sin(np.linspace(0,np.pi,m))*.25,at-.1)
    elif k=='swap':
        m=int(.45*SR); nz=np.random.default_rng(7).normal(0,1,m); add(nz*np.sin(np.linspace(0,np.pi,m))**2*.18,at-.25)
    else:
        for f,g in [(1320,.25),(1760,.18)]:
            tt=np.arange(int(1.2*SR))/SR; add(np.sin(2*np.pi*f*tt)*np.exp(-tt/.35)*g,at)
fade=np.ones(n); fo=int(.6*SR); fade[-fo:]=np.linspace(1,0,fo); y*=fade
y=y/np.max(np.abs(y))*.8; s=(np.stack([y,y],1)*32767).astype(np.int16)
w=wave.open(f'{ROOT}/out/trilha.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(s.tobytes()); w.close()
