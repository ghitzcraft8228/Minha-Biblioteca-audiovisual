from PIL import Image,ImageDraw,ImageFont
import math,functools,os
ink='#172936';paper='#FFF9EC';cor='#C7442C';vio='#6946AA';teal='#007768';light='#DAD7C9';gray='#526572';peach='#FFD7B9';lav='#DFD4FF';mint='#B1E7CF';gold='#F3BD46'
F={'d':'dm-sans/DMSans_700Bold','r':'dm-sans/DMSans_400Regular','f':'fraunces/Fraunces_700Bold','h':'caveat/Caveat_700Bold'}
@functools.lru_cache(None)
def font(sz,f):return ImageFont.truetype(os.path.join(os.getenv('PIANO_FONTS','/usr/share/fonts/truetype/artifacts'),F[f]+'.ttf'),sz)
@functools.lru_cache(1100)
def label(s,sz,k,f):
 ft=font(sz,f);w=math.ceil(ft.getlength(s))+9
 z=Image.new('RGBA',(w,sz*2));ImageDraw.Draw(z).text((w/2,sz),s,font=ft,fill=k,anchor='mm')
 return z
def txt(x,y,s,sz=26,k=ink,f='d',a='m',w=1170):
 z=label(str(s),sz,k,f)
 if z.width>w:z=label(str(s),int(sz*(w-6)/z.width),k,f)
 im.paste(z,(round(x-{'m':.5,'l':0,'r':1}[a]*z.width),round(y-z.height/2)),z)
def box(x,y,X,Y,k,r=6):
 if X>x and Y>y:dr.rounded_rectangle((x,y,X,Y),r,fill=k)
def line(x,y,X,Y,k=light,w=2):dr.line((x,y,X,Y),fill=k,width=w)
def dot(x,y,r,k):dr.ellipse((x-r,y-r,x+r,y+r),fill=k)
def ball(x,y,s,k=vio,r=29):
 dot(x,y,r,k);txt(x,y,s,24,paper)
def arr(x,y,X,Y,frac=1,h=43):
 pts=[(x+(X-x)*a/40,y+(Y-y)*a/40-h*math.sin(math.pi*a/40)) for a in range(1+int(40*min(1,max(0,frac))))]
 if len(pts)<2:return
 dr.line(pts,fill=cor,width=4)
 a,b=pts[-1];ang=math.atan2(b-pts[-2][1],a-pts[-2][0])
 for d in [-.55,.55]:line(a,b,a-16*math.cos(ang+d),b-16*math.sin(ang+d),cor,4)
def base(ch,title,mode):
 global im,dr
 im=Image.new('RGB',(1280,720),paper);dr=ImageDraw.Draw(im)
 txt(58,39,'PIANO    /    '+ch.upper(),20,teal,'d','l',790)
 txt(1220,39,mode,19,gray,'d','r',360);line(62,72,1218,72)
 txt(58,121,title,45,ink,'f','l',915)
def foot(s):
 line(60,609,1220,609)
 if s:
  for j,z in enumerate(s.split('\n')):txt(640,664 if '\n' not in s else 642+j*36,z,28,ink,'d')
def name(p):return ['Dó','','Ré','','Mi','Fá','','Sol','','Lá','','Si'][p%12]
def keys(active,top=362,lo=36,hi=69,x=60,w=1160,ht=211):
 ns=[p for p in range(lo,hi+1) if name(p)];width=w/len(ns);xs={p:x+(j+.5)*width for j,p in enumerate(ns)}
 box(x-7,top-7,x+w+7,top+ht+7,ink,11)
 for p,xx in xs.items():
  a=xx-width/2+1;b=xx+width/2-1;col=active.get(p)
  box(a,top,b,top+ht,'#9DABB6',6);box(a,top,b,top+ht-(3 if col else 10),col or '#FFFEF8',5)
  if col or p==60:txt(xx,top+ht-32,name(p),min(24,int(width*.4)),ink if col else gray)
  if col:dot(xx,top+ht-62,7,teal if col==mint else vio if col==lav else cor)
 for p,xx in list(xs.items())[:-1]:
  if p+1 not in xs:
   box(xx+width*.22,top,xx+width*.78,top+ht*.56,ink,4);box(xx+width*.3,top+ht*.49,xx+width*.7,top+ht*.53,'#435562',2)
 return xs
def lanes(s,j):
 h=s['h'];v=s['view']
 if s['fade']:
  if j==1 and s['reps']>2 and h=='012':h='02'
  if j>=2:h='2' if '2' in h else '0' if s['title']=='Complete a direita' else ''
  if j==s['reps']-1:v='free'
 return h,v
def events(s):
 ev=[]
 for j in range(s['reps']):
  h,v=lanes(s,j)
  for k,part in enumerate(s['seq']):
   for t,d,p,vel in part:
    a=t+j*4*s['n'];ev.append((a,a+d,p,k,vel,str(k) in h))
 return sorted(ev)
def pulse(x,y,u,dx=68,sub=True):
 for j in range(8 if sub else 4):
  active=int(math.floor(u*(2 if sub else 1)))%(8 if sub else 4)==j;xx=x+j*dx
  if active:dot(xx,y,24,ink)
  txt(xx,y,'e' if sub and j%2 else str(j//2+1 if sub else j+1),25,paper if active else gray if j%2 and sub else ink)

def quadro(titulo, esquerda, direita, pulso, legenda):
    if set(esquerda) & set(direita):
        raise ValueError('Revise a atribuição da tecla compartilhada.')
    notas = list(esquerda) + list(direita)
    if any(not 36 <= p <= 69 or not name(p) for p in notas):
        raise ValueError('Esta variante mostra apenas teclas brancas de C2 a A4.')
    base('Acompanhamento', titulo, 'ESTUDO')
    pulse(397, 239, pulso, 69)
    keys({**{p:mint for p in esquerda}, **{p:lav for p in direita}})
    foot(legenda)
    return im.copy()
