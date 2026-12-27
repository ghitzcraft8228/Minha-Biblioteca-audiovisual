from teclado import quadro,lanes,events

if __name__ == '__main__':
    cfg = dict(h='012', view='roll', fade=True, reps=4, n=1,
               seq=[[(0,1,48,64)],[(1,1,64,60)],[]])
    assert [lanes(cfg,j) for j in range(4)] == [('012','roll'),('02','roll'),('2','roll'),('2','free')]
    assert [e[0] for e in events(cfg)] == [0,1,4,5,8,9,12,13]
    assert [e[-1] for e in events(cfg)] == [True,True,True,False,False,False,False,False]
    for left,right in [([48],[48]),([],[61])]:
        try:
            quadro('Teste',left,right,0,'')
        except ValueError:
            continue
        raise AssertionError('Entrada inválida aceita')
    frame = quadro('Dois apoios', [48], [60,64,67], 0, 'Verde para a esquerda. Roxo para a direita.')
    assert frame.size == (1280,720)
    frame.save('exemplo.png')
