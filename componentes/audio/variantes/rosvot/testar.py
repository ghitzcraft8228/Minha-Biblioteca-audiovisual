from canto import transcrever, converter, Path, tempfile
from amostra import gerar, acompanhar
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)
    gerar(p/'solo.wav')
    acompanhar(p/'solo.wav',p/'mix.wav')
    for versao in ['solo','mix']:
        destino=p/versao
        ev=transcrever(p/(versao+'.wav'),destino)
        esperado=[60,64,67,65,64,62,60]
        assert [n['midi'] for n in ev]==esperado, ev
        erro=max(abs(n['start']-(.5+i*.75)) for i,n in enumerate(ev))
        assert erro<.12,erro
        for ext in ['mid','musicxml']:
            score=converter.parse(str(destino/('voz.'+ext))).stripTies()
            assert [n.midi for n in score.pitches]==esperado
        print(versao,esperado,'desvio máximo de ataque',round(erro,3),flush=True)
