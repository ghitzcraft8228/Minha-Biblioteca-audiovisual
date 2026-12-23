"""Teclado com pulso de ataque, v0.1.0 experimental."""
import math,bisect,functools,os
from PIL import Image,ImageDraw,ImageFont
cache=functools.lru_cache
W,H=1280,720
bg='#0a1220';ink='#f4f6fb';mut='#b4c5db';cyan='#7ee4ec';green='#22c55e';purple='#a855f7';orange='#f97316';col=[green,purple,orange];light=['#86f3b3','#d2acff','#ffb47e']
names='Dó Dó# Ré Ré# Mi Fá Fá# Sol Sol# Lá Sib Si'.split()
@cache(None)
def font(sz,b):
 return ImageFont.truetype(os.getenv("PIANO_FONT", "DejaVuSans-Bold.ttf"),sz)
@cache(2600)
def tag(s,z,c,b,limit):
 f=font(z,b)
 while f.getlength(s)>limit and z>10:z-=1;f=font(z,b)
 w=math.ceil(f.getlength(s))+8;a=Image.new('RGBA',(w,z*2));ImageDraw.Draw(a).text((w//2,z),s,c,font=f,anchor='mm');return a
def txt(im,x,y,s,z=24,c=ink,mid=False,b=True,L=1250):
 a=tag(str(s),z,c,b,L);im.paste(a,(int(x-a.width/2 if mid else x-4),int(y-a.height/2)),a)
def rect(im,x,y,w,h,c,r=0):
 if w<1 or h<1:return
 d=ImageDraw.Draw(im);box=(int(x),int(y),int(x+w-1),int(y+h-1))
 if r:d.rounded_rectangle(box,r,c)
 else:d.rectangle(box,c)
def black(n):return n%12 in (1,3,6,8,10)
@cache(10)
def layout(bounds):
 l,r=bounds
 whites=[n for n in range(l,r+1) if not black(n)];w=1224/len(whites)
 return {n:(round(28+w*(bisect.bisect_left(whites,n)+(0 if black(n) else .5))),round(w*(.60 if black(n) else 1))) for n in range(l,r+1)}
@cache(512)
def keys(bounds,active):
 im=Image.new('RGB',(W,151),bg);ac=dict(active)
 for bk in (False,True):
  for n,(x,w) in layout(bounds).items():
   if black(n)!=bk:continue
   y=89 if bk else 148;l=x-w//2;v=ac.get(n)
   rect(im,l,0,w-1,y,'#060a11' if bk else '#9faabb',4)
   rect(im,l+1,0,w-3,y-6,(('#202837' if bk else '#e6ebf3') if v==None else (light[v-3] if v>=3 else col[v])),3)
   rect(im,l+3,y-13,w-7,3,'#333e4e' if bk and v==None else '#ffffff',1)
   if not bk or v!=None:txt(im,x,y-31,names[n%12],17 if bk else 19,'#0a1120' if v==None or v!=1 else ink,True,L=w-5)
 return im
def estado(notes,t,pulse=.102):
    """A guia não aciona teclas. Códigos 3 e 4 indicam ataque."""
    active={}
    for note in sorted(notes,key=lambda x:x['start']):
        a,n,d,hand=(note[k] for k in ('start','midi','duration','hand'))
        if not (isinstance(n,int) and 0<=n<=127 and d>0 and hand in ('left','right','guide')):
            raise ValueError('Evento inválido')
        if hand!='guide' and a<=t<a+d:
            active[n]=int(hand=='right')+(3 if t-a<pulse else 0)
    return tuple(sorted(active.items()))

def frame(notes,t,bounds=(33,72),pulse=.102):
    if not 0<=bounds[0]<bounds[1]<=127 or any(black(n) for n in bounds):
        raise ValueError('Use extremos em teclas brancas')
    return keys(tuple(bounds),estado(notes,t,pulse)).copy()
