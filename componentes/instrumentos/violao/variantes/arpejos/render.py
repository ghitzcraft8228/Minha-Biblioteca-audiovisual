from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2 as c,fluidsynth as fs,json,wave,math,subprocess,functools
c.setNumThreads(3)
import sys
N=json.load(sys.stdin)
assert len(N)==32
s=fs.Synth(samplerate=48000.,gain=1.2)
s.program_select(0,s.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2'),0,24)
audio=[];last={}
for i,n in enumerate(N):
 if i%8==0:
  for m in last.values():s.noteoff(0,m)
  last={0:[43,48,41,50][i//8]};s.noteon(0,last[0],63)
 k=n['string']
 if k in last:s.noteoff(0,last[k])
 last[k]=n['midi'];s.noteon(0,n['midi'],100 if i%4==0 else 90);audio.append(s.get_samples(16000))
a=np.concatenate(audio).astype(float);a[-30000:]*=np.linspace(1,0,30000);a=(a*27000/abs(a).max()).astype('<i2')
with wave.open('arpejos.wav','wb') as w:w.setparams((2,2,48000,0,'NONE','NONE'));w.writeframes(a.tobytes())
rng=np.random.default_rng(224)
@functools.lru_cache(None)
def font(z,b=0):return ImageFont.truetype('/usr/share/fonts/truetype/'+['dejavu/DejaVuSans-Bold.ttf','liberation/LiberationSerif-Bold.ttf','liberation/LiberationSerif-Italic.ttf'][b],z)
def txt(d,x,y,t,z,col='#fff6e2',b=0,anchor='mm'):d.text((x,y),str(t),font=font(z,b),fill=col,anchor=anchor)
def fret(k):return 350+3020*(1-2**(-k/12))
def mid(k):return (fret(k)+fret(k-1))/2
def cord(k):return 39*(k-3.5)
# horizontal texture with acoustic body
w,h=4200,1980
G=Image.new('RGBA',(w,h));d=ImageDraw.Draw(G)
X=round(fret(14))
pts=[]
for i in range(1650):
 r=math.sqrt(max(0,1-((i-825)/825)**2))*(950-310*math.exp(-((i-680)/235)**2))
 pts.append((X+i,int(r)))
P=[(x,990-y) for x,y in pts]+[(x,990+y) for x,y in pts[::-1]]
d.polygon([(x,y+75) for x,y in P],'#360e09');d.polygon(P,'#eab56d',outline='#ffe6a8',width=12)
side=G.copy()
for i in range(1800):
 y=rng.integers(90,1890);d.line((X,y,X+1660,y),fill=(int(rng.integers(211,247)),int(rng.integers(155,196)),99),width=1)
mask=Image.new('L',G.size);ImageDraw.Draw(mask).polygon(P,255)
G=Image.composite(G,side,mask);d=ImageDraw.Draw(G)
d=ImageDraw.Draw(G)
for r,col in [(316,'#4b2311'),(312,'#ffda95'),(300,'#401c0a'),(293,'#d89556'),(282,'#ffeec5'),(271,'#5c2415'),(266,'#200c07'),(239,'#100704')]:d.ellipse((X+570-r,990-r,X+570+r,990+r),col)
d.rectangle((X+1250,650,X+1350,1330),'#29100b')
d.polygon([(5,815),(280,834),(350,870),(350,1110),(280,1146),(5,1165)],'#351712')
for x in [70,166,265]:
 for j in [-1,1]:
  y=990+j*195;d.rounded_rectangle((x-33,y-30,x+33,y+30),12,'#c4bbae');d.ellipse((x-19,990+j*91-19,x+19,990+j*91+19),'#e6dac9')
d.rectangle((350,852,fret(20),1143),'#26100c')
for y in range(870,1111):
 v=int(rng.integers(-7,8));d.line((350,y,fret(20),y),(51+v,22+v,16+v))
for y in [866,1114]:d.line((350,y,fret(20),y),'#eacfa8',6)
for k in range(21):
 x=fret(k)
 for dx,col,sz in [(1,'#120909',9),(0,'#998579',6),(-2,'#fff4d8',2)]:d.line((x+dx,864,x+dx,1116),col,sz)
 if k in [3,5,7,9,12,15,17,19]:
  for y in ([932,1048] if k==12 else [990]):d.ellipse((mid(k)-10,y-10,mid(k)+10,y+10),'#f6e5c9')
for k in range(1,7):
 y=990+cord(k)
 for dy,col,sz in [(3,'#180905',k+1),(0,'#b6774b' if k>=4 else '#aea49f',k),(-1,'#ffe6ba',1)]:d.line((350,y+dy,X+1310,y+dy),col,sz)
G=np.asarray(G)
bg=np.zeros((1280,720,3),np.uint8)+[14,12,9];bg=bg.astype('uint8')
for x,y,r,color in [(410,90,335,(236,218,177)),(357,452,122,(233,201,124)),(70,615,105,(95,42,12)),(620,568,119,(103,55,17)),(200,1130,96,(45,24,13))]:c.circle(bg,(x,y),r,color,-1)
bg=c.resize(c.GaussianBlur(c.resize(bg,(72,128)),(37,37),6),(720,1280))
def ease(t):t=min(1,max(0,t));return t*t*(3-2*t)
def frame(f):
 t=f/15;i=f//10;p=f%10/10;idx=i//8
 z=ease((t-.35)/2.15)*(1-ease((t-18.9)/2.2));scale=.335+.74*z
 center=11.65-1.45*ease((t-9.7)/1.4)
 rot=np.array([[.706,-.82],[.708,.56]])*scale
 def pos(u,v):return rot@np.array([u-mid(center),v])+[366,618]
 def at(j):return pos(mid(N[j]['fret']),cord(N[j]['string']))
 M=np.column_stack((rot,pos(0,-990)))
 arr=bg.copy();c.warpAffine(rgb,M,(720,1280),dst=arr,borderMode=c.BORDER_TRANSPARENT)
 # composite by alpha
 alpha=c.warpAffine(aa,M,(720,1280));arr[alpha<128]=bg[alpha<128]
 im=Image.fromarray(arr);d=ImageDraw.Draw(im,'RGBA')
 for k in range(1,21):
  x,y=pos(mid(k),148+13/scale);on=k==N[i]['fret']
  if k<=14 and 320<y<1230 and 15<x<694:txt(d,x,y,k,27 if on else 19,'#ffde87' if on else '#d5c9b8')
 def marker(j,on):
  x,y=at(j);r=round(13+10*z)
  stamp=Image.new('RGBA',(80,80));q=ImageDraw.Draw(stamp)
  q.ellipse((40-r,40-r,40+r,40+r),'#ffd782' if on else (19,12,9,185),'#fff0c4',2)
  txt(q,40,40,N[j]['fret'],round(r*.89),'#361d0c' if on else '#ffefd9')
  stamp=stamp.rotate(-44,resample=3).resize((80,60));im.paste(stamp,(round(x)-40,round(y)-30),stamp)
 for j in reversed(range(i+1,min(i+4,len(N)))):
  if at(j).tolist()!=at(i).tolist():marker(j,False)
 x,y=at(i)
 halo=Image.new('RGBA',(200,200));q=ImageDraw.Draw(halo);q.ellipse((61,61,139,139),(255,158,38,215));halo=halo.filter(ImageFilter.GaussianBlur(20));im.paste(halo,(int(x)-100,int(y)-100),halo)
 for a in [0,.44]:
  l=(p+a)%1;r=(22+z*9)+l*32;d.ellipse((x-r,y-r*.7,x+r,y+r*.7),(255,224,149,int(245*(1-l))),4)
 marker(i,True)
 if i+1<len(N):
  dest=at(i+1)
  def jump(u):return np.array([x,y])+(dest-[x,y])*u+np.array([-11,-(48+35*z)])*4*u*(1-u)
  if p>.05:
   for j in range(13):
    u=max(0,(p-.06)/.94-(12-j)*.019);a,b=jump(u);r=1+j*1.12
    d.ellipse((a-r,b-r,a+r,b+r),(255,255,248,75+15*j))
 d.rectangle((0,0,720,100),(26,18,10,160));d.rectangle((0,100,720,312),(15,12,12,218));txt(d,360,55,'Estudo  /  01',33,'#fff7e6',2)
 for k,l in enumerate('eBGDAE'):
  b=151+k*25;txt(d,34,b,l,14,'#dfc09a');d.line((51,b,706,b),(255,216,164,95),1+k//3)
 for j,m in enumerate(N):
  a=200+(j-i-p)*72;b=151+(m['string']-1)*25
  if 58<a<702:
   if j%8==0:d.line((a-31,134,a-31,294),(216,186,149,120),2)
   d.rectangle((a-17,b-11,a+17,b+11),'#241d18');txt(d,a,b,m['fret'],19,'#ffe098' if j==i else '#fff5db')
 d.line((200,120,200,296),'white',3);d.rounded_rectangle((193,118,207,126),2,'white')
 d.rounded_rectangle((455,340,700,455),12,(14,9,6,217));txt(d,475,368,'acorde',21,'#ebca92',2,'lm');txt(d,475,413,['Gm7','C7','Fmaj7','Dm'][idx],41,'#fff7df',1,'lm')
 for k in range(6):d.line((609+k*14,368,609+k*14,440),'#a48967',1)
 for k in range(5):d.line((609,368+k*18,679,368+k*18),'#a48967',1)
 txt(d,594,377,10,13)
 for k,v in enumerate([[None,10,12,10,11,13],[None,None,10,12,11,12],[None,None,10,10,10,12],[10,None,12,10,10,10]][idx]):
  a=609+k*14
  if v:
   b=377+18*(v-10);d.ellipse((a-5,b-5,a+5,b+5),'#ffce70')
  else:txt(d,a,357,'×',12)
 if t<3 or t>19:
  txt(d,47,891,'Violão',38,'#f5d796',2,'lm');txt(d,45,960,'Arpejos',76,'#fff7e6',1,'lm')
 return im
rgb=G[:,:,:3].copy();aa=G[:,:,3].copy()
import sys
if '--frames' in sys.argv:
 for f in [3,46,83,178]:frame(f).resize((360,640)).save('p%d.jpg'%f)
else:
 out=subprocess.Popen('ffmpeg -v error -n -f rawvideo -pix_fmt rgb24 -s 720x1280 -r 30 -i - -i arpejos.wav -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -c:a aac -movflags faststart Arpejos.mp4'.split(),stdin=subprocess.PIPE)
 for f in range(320):out.stdin.write(frame(f).tobytes())
 out.stdin.close();assert out.wait()==0
