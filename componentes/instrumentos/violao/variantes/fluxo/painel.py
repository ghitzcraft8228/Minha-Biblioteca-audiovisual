"""Tablatura contínua em 2/4 com projeção em vozes 0.1.0."""
from PIL import Image, ImageDraw
from vozes.painel import voo, xy, marker3, txt, mint, purple, cream, ink, muted
from bisect import bisect_right

def pares(a,b):
    """Preserva a ordem das cordas ao abrir ou reunir grupos desiguais."""
    if not a or not b:
        raise ValueError('Ataque vazio')
    n=max(len(a),len(b))
    def expand(g):
        return [g[round(i*(len(g)-1)/max(1,n-1))] for i in range(n)]
    return expand(a),expand(b)

def papel(n):
    return 'root' if n['string']>=4 else 'chord'

def posicoes(group):
    return [(x-40,y) for x,y in map(xy,group)]

def braco(im,agora,depois,p):
    d=ImageDraw.Draw(im)
    for n in depois:
        if xy(n) not in set(map(xy,agora)):
            marker3(d,n,papel(n),False,0)
    for n in agora:
        marker3(d,n,papel(n),True,p)
    if depois:
        voo(im,*pares(posicoes(agora),posicoes(depois)),min(1,max(0,p)))

def faixa(events,chords,step=320):
    """Uma cifra por compasso. Use | para uma troca no segundo pulso."""
    im=Image.new('RGB',((len(chords)*2+6)*step,338),'#171f2c')
    d=ImageDraw.Draw(im)
    for k in range(6):
        y=76+k*42
        d.line((2*step-40,y,(2+2*len(chords))*step-40,y),'#68798d',1+k//3)
    for i,ch in enumerate(chords):
        x=(2+i*2)*step-40
        d.line((x,20,x,300),'#96a4b5',3)
        d.line((x+step,62,x+step,300),'#374658',2)
        for j,s in enumerate(ch.split('|')):
            txt(d,x+22+step*j,28,s,34,cream,1,'lm')
        for j in range(2):
            txt(d,x+40+j*step,316,j+1,25,muted)
            txt(d,x+40+j*step+step//2,316,'e',21,muted,0)
    for e in events:
        x=round((2+e['beat'])*step)
        for n in e['notes']:
            y=76+(n['string']-1)*42
            d.rounded_rectangle((x-21,y-19,x+21,y+19),8,'#171f2c')
            txt(d,x,y,n['fret'],34,mint if papel(n)=='root' else purple)
    return im

def borda():
    mask=Image.new('L',(1420,1))
    mask.putdata([min(255, i*3,(1419-i)*3) for i in range(1420)])
    return mask.resize((1420,338))
mask=borda()

def janela(im,strip,beat,event=None,step=320):
    x=704
    left=round((beat+2)*step)-x+434
    part=strip.crop((left,0,left+1420,338))
    im.paste(part,(434,107),mask)
    d=ImageDraw.Draw(im)
    for k in range(5):
        y=183+42*k
        d.line((x,y+13,x,y+29),cream,3)
    d.polygon([(x-10,157),(x+10,157),(x,169)],cream)
    if event:
        xx=round(x+(event['beat']-beat)*step)
        if xx>462:
            for n in event['notes']:
                y=183+42*(n['string']-1)
                d.rounded_rectangle((xx-23,y-20,xx+23,y+20),11,mint if papel(n)=='root' else purple)
                txt(d,xx,y,n['fret'],35,ink)
