import numpy as np, soundfile as sf
from pathlib import Path
def gerar(destino):
    sr=24000
    y=[np.zeros(sr//2)]
    for n in [60,64,67,65,64,62,60]:
        t=np.arange(18000)/sr
        f=440*2**((n-69)/12)
        p=2*np.pi*np.cumsum(f*(1+.007*np.sin(2*np.pi*5*t)))/sr
        sinal=sum(np.sin(k*p)*(.25+sum(np.exp(-((k*f-c)/130)**2) for c in [750,1250,2500]))/k for k in range(1,14))
        y.append(.45*sinal*np.clip(np.minimum(t,.7-t)*15,0,1))
    sf.write(destino,np.concatenate(y+[np.zeros(sr//2)]),sr)
if __name__=='__main__': gerar('vogais.wav')

def acompanhar(fonte,destino):
    y,sr=sf.read(fonte)
    t=np.arange(len(y))/sr
    for n in [36,48,52,55]:
        y+=.085*np.sin(2*np.pi*440*2**((n-69)/12)*t)*np.exp(-3*(t%.75))
    sf.write(destino,y,sr)
