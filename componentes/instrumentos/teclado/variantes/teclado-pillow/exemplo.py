from teclado import frame,estado

notes=[
    dict(start=0,duration=.5,midi=48,hand='left'),
    dict(start=.5,duration=.5,midi=48,hand='left'),
    dict(start=0,duration=1,midi=61,hand='right'),
    dict(start=0,duration=2,midi=67,hand='guide')
]
assert estado(notes,.49)==((48,0),(61,1))
assert estado(notes,.5)==((48,3),(61,1))
assert estado(notes,1)==()
assert frame(notes,.5).size==(1280,151)
if __name__=='__main__':
    frame(notes,.5).save('teclado.png')
