"""Exemplo sintético curto, sem áudio. Executar como python -m fluxo.exemplo."""
from PIL import Image
from vozes.painel import base3, ink
from .painel import braco, faixa, janela

def grupo(t,*notas):
    return dict(start=t/2,beat=t,notes=[dict(string=s,fret=f,nome=n) for s,f,n in notas])

eventos=[
    grupo(0,(5,0,'A')),
    grupo(.5,(1,0,'E'),(2,1,'C'),(3,2,'A')),
    grupo(1,(2,1,'C'),(3,2,'A')),
    grupo(1.5,(4,2,'E')),
    grupo(2,(6,0,'E')),
]
cifras=['Am','Em']

if __name__=='__main__':
    strip=faixa(eventos,cifras)
    fundo=base3(Image.new('RGB',(1920,1080),ink))
    for i in range(4):
        im=fundo.copy()
        a,b=eventos[i:i+2]
        janela(im,strip,a['beat']+.25,a)
        braco(im,a['notes'],b['notes'],.5)
        im.save(f'fluxo-{i}.png')
