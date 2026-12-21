import unittest
from PIL import Image
from .painel import pares, faixa, janela, braco
from .exemplo import eventos,cifras
from vozes.painel import rotas

class Teste(unittest.TestCase):
    def test_grupos(self):
        for a in range(1,7):
            for b in range(1,7):
                x=[(5,i*50) for i in range(a)]
                y=[(9,i*65) for i in range(b)]
                p,q=pares(x,y)
                self.assertEqual(len(p),max(a,b))
                self.assertEqual(rotas(p,q,0),x)
                self.assertEqual(rotas(p,q,1),y)
        with self.assertRaises(ValueError):
            pares([],[(0,0)])

    def test_rolagem(self):
        strip=faixa(eventos,cifras)
        im=Image.new('RGB',(1920,1080))
        for i,e in enumerate(eventos):
            janela(im,strip,e['beat'],e)
            for n in e['notes']:
                self.assertNotEqual(im.getpixel((688,183+42*(n['string']-1))),(23,31,44))
            braco(im,e['notes'],eventos[(i+1)%len(eventos)]['notes'],.5)

if __name__=='__main__':
    unittest.main()
