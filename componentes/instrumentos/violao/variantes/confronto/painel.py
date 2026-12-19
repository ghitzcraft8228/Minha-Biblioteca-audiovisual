"""Mapa de 16 compassos e comparações cumulativas de recortes binários."""
from conexoes.braco import txt,dot,colors,mint,cream,muted,ink,purple,gold
def mapa(d,grid,b=None):
 assert len(grid)==16
 for j,row in enumerate(grid):
  x=115+(j%8)*214;y=324+(j//8)*237
  troca= j>0 and grid[j-1]['key']!=row['key']
  active=b is not None and int(b//2)==j
  color=mint if active or troca else cream
  d.rounded_rectangle((x,y,x+196,y+158),16,'#213b38' if active else '#192130',color if active or troca else '#303947',4 if active else 2)
  txt(d,x+27,y+29,f"{j+1:02}",23,muted)
  if troca:txt(d,x+124,y+29,'TROCA',21,mint)
  txt(d,x+98,y+93,row['key'],59,color)
  if active:
   d.line((x+10,y+146,x+10+176*(b%2)/2,y+146),mint,6)
def mini(d,arr,rows,which,focus,step):
 for k,bar in enumerate(which):
  x=428+710*k if len(which)==2 else 665
  w=615 if len(which)==2 else 910
  txt(d,x+w/2,246,('07    C    →    08    G7' if bar==7 else '15    G7    →    16    C'),37,mint)
  for j,path in enumerate(rows):
   active=j==focus
   y=340+231*j+(3-len(rows))*93
   if k==0:
    txt(d,108,y+43,chr(65+j) if len(rows)>1 else 'TAB',44,mint if active else muted,1,'lm')
    txt(d,108,y+106,dict(mista='Duas ligações',sobe='Subindo',desce='Descendo',simples='Sem ligação',escolha='Só na ida')[path],31,cream if active else muted,1,'lm')
   g=arr[path]['attacks'][bar*2-2:bar*2+1]
   for s in range(6):
    yy=y+s*28
    d.line((x,yy,x+w,yy),'#728196' if active else '#485267',2)
    txt(d,x-25,yy,s+1,19,muted)
   d.line((x+w*.68,y,x+w*.68,y+140),mint,3)
   for i,e in enumerate(g):
    xx=x+w*(.145+.345*i)
    col=colors[e['role']] if active else muted
    if active and i==step:d.rounded_rectangle((xx-43,y-14,xx+43,y+154),13,'#2c3646',col,2)
    for n in e['notes']:
     yy=y+28*(n['string']-1)
     d.rounded_rectangle((xx-23,yy-14,xx+23,yy+14),7,col if active else ink)
     txt(d,xx,yy,n['fret'],25,ink if active else muted)
    txt(d,xx,y+181,e['notes'][0]['nome'] if len(e['notes'])==1 else 'Agudos',26,col)
