from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,math,json,fluidsynth as fs,subprocess,functools,wave,sys
B=int(sys.argv[1]);fast=B==139; title='Beat It' if fast else 'Sunflower';name='Beat_It' if fast else title
events=json.loads(open('beats.jsonl').readlines()[0 if fast else 1])
T=60/B;fps=30;W=720;H=1280
colors=['#ffa452','#54efd2','#ffda5e'];dark='#10131d';white='#fffafa'
pieces=['hihat','snare','kick'];labels=['CHIMBAL','CAIXA','BUMBO']
seq=[np.array([e['beat'] for e in events if e['piece']==piece]) for piece in pieces]
@functools.lru_cache(None)
def font(s):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
def text(x,y,v,z,col=white,a='mm'):d.text((x,y),str(v),font=font(z),anchor=a,fill=col)
def box(x,y,X,Y,r,col,edge=None,w=1):d.rounded_rectangle((x,y,X,Y),r,col,edge,w)
def oval(x,y,w,h,col,edge=None,b=1):d.ellipse((x-w,y-h,x+w,y+h),col,edge,b)
def ln(a,b,col,w):d.line((a,b),col,w)
def mix(a,b,p):return tuple(round(x*(1-p)+y*p) for x,y in zip(bytes.fromhex(a[1:]),bytes.fromhex(b[1:])))
Y,X=np.mgrid[:H,:W];glow=np.exp(-((Y-185)**2+(X-555)**2)/110000)
bg=Image.fromarray((np.array([10,12,20])+glow[:,:,None]*([48,16,34] if fast else [47,34,13])).astype('uint8'));d=ImageDraw.Draw(bg)
for k in range(4):
 d.arc((375+k*28,-85+k*28,875-k*28,415-k*28),110,340,'#68293e' if fast else '#694827',3)
text(40,77,'BATERIA DE MESA     /     0'+('1' if fast else '2'),21,colors[0] if fast else colors[2],'lm')
text(36,150,title,74,white,'lm')
text(675,144,str(B),42,white,'rm');text(672,184,'BPM',18,'#c8cbd6','rm')
pads=[(123,482),(182,590),(361,591),(184,374),(536,374),(599,482),(287,481),(433,481),(540,590)]
for off,color in [(12,'#030508'),(4,'#535968'),(0,'#292e38')]:
 box(153,254+off,567,496+off,62,color)
 box(87,320+off,633,659+off,75,color)
 box(37,404+off,683,552+off,74,color)
box(244,252,476,324,18,'#1d2129','#626774',2)
for i in range(8):oval(275+24*i,287,7,7,'#66e7d6' if i==0 else '#596174')
def pad(i,p=0):
 x,y=pads[i];col=colors[i] if i<3 else '#8991a4';edge=mix('#6e7583',col,.8 if i<3 else .12);fill=mix('#171b23',col,p*.83)
 if i in [0,3,4,5]:
  for dy,c in [(5,'#0c0e14'),(0,edge)]:
   pts=[(x,y-47+dy)]+[(x+73*math.cos(t),y-47+dy+91*math.sin(t)) for t in np.linspace(.45,2.69,44)]
   pts=[(x,y-47+dy)]+[(x+98*math.cos(t),y-47+dy+91*math.sin(t)) for t in np.linspace(.8,2.34,44)]
   d.polygon(pts,c)
  d.polygon([(x+(a-x)*.88,y+(b-y)*.87) for a,b in pts],fill)
  for k in [29,35,41]:d.arc((x-k,y-k,x+k,y+k),43,137,edge,2)
 else:
  oval(x,y+6,69,53,'#0c0e13');oval(x,y,68,52,fill,edge,6);oval(x,y,56,41,None,'#454b59',1)
 if i<3:text(x,y+4,labels[i],16,col if p<.57 else dark)
 elif i in [6,7,8]:oval(x,y,6,5,'#8a909a')
for i in range(9):pad(i)
box(24,804,696,1114,27,'#151a25','#2b3141',2)
for i,label in enumerate(labels):
 y=856+77*i;text(43,y,label,18,colors[i],'lm');ln((158,y),(674,y),'#393e50',2)
def frame(f):
 global d
 q=f/fps/T;bar=int(q/4);im=bg.copy();d=ImageDraw.Draw(im)
 for j in range(8):
  x=40+j*81;box(x,31,x+72,37,3,'#464452')
  if q>j*4:box(x,31,x+72*min(1,q/4-j),37,3,white)
 stage=min(bar,5)
 text(360,224,['OUÇA A LEVADA','PREPARE-SE','01   /   BUMBO','02   /   + CAIXA','03   /   + CHIMBAL','TOQUE JUNTO'][stage],23)
 for i,S in enumerate(seq):
  dist=float(min(abs(S-q)));p=max(0,1-dist*T/.145)
  if p>0:pad(i,p)
  if i==2:continue
  if bar in [1,2] or (bar==3 and i==0):continue
  x,y=pads[i];h=math.sin(min(1,dist/.25)*math.pi/2)**2
  tip=(x+12*h+(29 if i==0 else -30),y-16-62*h);end=(x+(223 if i==0 else -92)+23*h,751-12*h)
  ln(end,tip,'#090c10',14);ln(end,tip,'#c38a56',9);ln(end,tip,'#f9d6a2',5);oval(*tip,7,9,'#ffe3b4')
  cx=end[0]*.87+tip[0]*.13;cy=end[1]*.87+tip[1]*.13
  oval(cx,cy,23,23,colors[i],dark,3);text(cx,cy,'E' if i else 'D',21,dark)
 if bar==1:
  oval(360,473,101,101,'#111725',white,4);text(360,473,int(q%4)+1,110)
 oval(493,730,24,24,colors[2] if min(abs(seq[2]-q))*T<.13 else dark,colors[2],3);text(493,730,'P',19,dark if min(abs(seq[2]-q))*T<.13 else colors[2]);text(658,730,'PÉ DIREITO',19,colors[2],'rm')
 for k in range(math.floor(q*2)-2,math.ceil(q*2)+12):
  x=260+(k/2-q)*116
  if 167<x<663:
   if k%2==0:ln((x,828),(x,1041),'#353b4a',1)
   text(x,1072,str(k//2%4+1) if k%2==0 else 'e',23 if k%2==0 else 18,white if k%2==0 else '#929aaa')
 for i,S in enumerate(seq):
  for a in S:
   x=260+(a-q)*116;y=856+77*i
   if 171<x<660:
    col=colors[i] if a>=q-.12 else mix('#151a25',colors[i],.31)
    r=14+6*max(0,1-abs(a-q)*6)
    if i==0:
     for sign in [-1,1]:ln((x-r,y-sign*r),(x+r,y+sign*r),col,6)
    else:oval(x,y,r,r,col)
 ln((260,821),(260,1045),white,3);d.polygon([(251,818),(269,818),(260,830)],white)
 text(360,1166,['Escute antes de tocar','Conte quatro tempos','Pé no 1 e no 3' if fast else 'Pé no 1 e no “e” do 2','Caixa no 2 e no 4','Chimbal em colcheias','Mantenha a pulsação'][stage],30)
 text(360,1226,'4/4     •     '+str(bar+1)+' DE 8 COMPASSOS',20,'#a6afc5')
 return im
if len(sys.argv)>2:frame(round(T*24*fps)).resize((360,640)).save(name+'.jpg');exit()
s=fs.Synth(samplerate=48000.,gain=.8)
s.program_select(9,s.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2'),128,0)
audio=[]
for k in range(64):
 for i,S in enumerate(seq):
  if k/2 in S:s.noteon(9,[42,38,36][i],[89 if k%2==0 else 65,108,118][i])
 if k in (8,10,12,14):s.noteon(9,76 if k==8 else 77,109)
 audio.append(s.get_samples(round((k+1)*24000*T)-round(k*24000*T)))
a=np.concatenate(audio).astype(float);a[-6000:]*=np.linspace(1,0,6000);assert abs(a).max()>40
a=(a*26000/abs(a).max()).astype('<i2')
with wave.open(name+'.wav','wb') as w:w.setparams((2,2,48000,0,'NONE','NONE'));w.writeframes(a.tobytes())
out=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 720x1280 -r 30 -i - -i {name}.wav -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -c:a aac -movflags faststart {name}.mp4'.split(),stdin=subprocess.PIPE)
for f in range(math.ceil(32*T*fps)):out.stdin.write(frame(f).tobytes())
out.stdin.close();assert out.wait()==0
