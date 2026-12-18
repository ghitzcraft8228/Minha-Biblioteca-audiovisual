from transcrever import processar
from pathlib import Path
import tempfile, numpy as np, soundfile as sf, json
from music21 import converter
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    t=np.arange(16000)/16000
    y=np.concatenate([np.r_[.5*np.sin(2*np.pi*f*t)*np.minimum(1,30*np.minimum(t,1-t)),np.zeros(4000)] for f in [440,523.251,659.255]])
    sf.write(root/'teste.wav',y,16000)
    dest=root/'saida'
    notes=processar(root/'teste.wav',dest,altura=True)
    print(notes)
    assert [n['midi'] for n in notes]==[69,72,76]
    assert json.loads((dest/'notas.json').read_text())['notes']==notes
    for ext in ['mid','musicxml']:
        assert [p.midi for p in converter.parse(str(dest/('rascunho.'+ext))).stripTies().pitches]==[69,72,76]
    h=np.loadtxt(dest/'altura.csv',delimiter=',',skiprows=1)
    for i,f in enumerate([440,523.251,659.255]):
        hz=np.median(h[(h[:,0]>1.25*i+.15)&(h[:,0]<1.25*i+.85),1])
        print(f,hz)
        assert abs(hz/f-1)<.02
