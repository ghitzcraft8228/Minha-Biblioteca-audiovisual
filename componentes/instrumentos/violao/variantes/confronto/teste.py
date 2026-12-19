"""Execute python -m confronto.teste no diretório que contém conexoes e confronto."""
from PIL import Image,ImageDraw
from .painel import mini,mapa
def exemplo(b=14):
    im=Image.new('RGB',(1920,1080),'#10151e')
    d=ImageDraw.Draw(im)
    def evento(par,role):
        return dict(role=role,notes=[dict(string=s,fret=f,nome=n) for s,f,n in par])
    c=evento([(5,3,'Dó')],'root')
    g=evento([(6,3,'Sol')],'root')
    si=evento([(5,2,'Si')],'walk')
    ag=evento([(3,0,'Sol'),(2,1,'Dó'),(1,0,'Mi')],'chord')
    data={k:dict(attacks=[c]*12+[c,x,g]) for k,x in [('simples',ag),('desce',si)]}
    mini(d,data,list(data),[7],1,1)
    assert im.getbbox() and len(im.getcolors(99999))>8
    yield im
    im=Image.new('RGB',(1920,1080),'#10151e')
    mapa(ImageDraw.Draw(im),[dict(key='C' if i<7 or i==15 else 'G7') for i in range(16)],b)
    yield im
if __name__=='__main__':
    import sys
    a,b=exemplo()
    assert list(exemplo(13))[1].tobytes()!=b.tobytes()
    if '--png' in sys.argv:
        a.save('comparacao.png');b.save('mapa.png')
    print('OK • recortes e troca de compasso')
