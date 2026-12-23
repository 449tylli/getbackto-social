"""Bande-son originale du Reel 002 : nappe tendue, notifications, puis rythme à 120 bpm (coupes calées dessus)."""
import sys, wave, numpy as np
SR, D = 48000, 14.0; n = int(SR*D); L = np.zeros(n); R = np.zeros(n); rng = np.random.default_rng(3)
def add(x, t, g=1, pan=0):
    i = int(t*SR); x = x[:n-i]; L[i:i+len(x)] += x*g*(1-max(pan,0)); R[i:i+len(x)] += x*g*(1+min(pan,0))
T = lambda d: np.arange(int(SR*d))/SR
def kick(): t=T(.35); return np.sin(2*np.pi*(48*t+ (120/28)*(1-np.exp(-28*t))))*np.exp(-9*t)
def clap(): t=T(.2); x=np.diff(rng.standard_normal(len(t)+1)); return x*np.exp(-26*t)*.5
def hat(): t=T(.06); x=np.diff(rng.standard_normal(len(t)+2),2); return x*np.exp(-80*t)*.25
def note(f,d,dec=4): t=T(d); return sum(np.sin(2*np.pi*f*k*t)/k**2 for k in(1,2,3))*np.exp(-dec*t)*np.minimum(t*200,1)
def ping(a,b): t=T(.5); return np.concatenate([note(a,.1,6),note(b,.45,7)])
t=T(4.0); pad=sum(np.sin(2*np.pi*f*t+p) for f,p in((110,0),(110.7,1),(130.8,2),(164.8,3)))*np.minimum(t/1.5,1)*np.minimum((4-t)*40,1); add(pad*(.6+.4*t/4),0,.05)
for i,x in enumerate((.5,1.5,2.5,3.0)): add(ping(784,988),x,.22,(-.3,.3)[i%2])
t=T(1); add(np.convolve(rng.standard_normal(len(t)),np.ones(12)/12,'same')*t**3,3.0,.35)
roots=[55,65.4,73.4,82.4]
for b in range(20):
    x=4+b*.5
    if x>=12.5: break
    add(kick(),x,.6)
    if b%2: add(clap(),x,.35)
    add(hat(),x+.25,.5,.3); add(hat(),x+.125,.2,-.3)
    r=roots[(b//4)%4]; add(note(r*2,.3,7),x,.22); add(note(r*2,.2,9),x+.375,.14)
    for k,m in enumerate((4,4.757,5.993)): add(note(r*m,.25,10),x+(.25 if k%2 else 0),.06,(-.4,0,.4)[k])
add(note(1400,.05,60),9.1,.25); add(note(1100,.05,60),9.7,.25); add(ping(1047,1568),10,.34)
for f in(220,261.6,329.6,440): add(note(f,2.4,1.6),11.5,.09)
m=np.stack([L,R],1); m[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR))[:,None]; m=np.tanh(m*1.3); m*=.8/np.abs(m).max()
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype('<i2').tobytes()); w.close()
