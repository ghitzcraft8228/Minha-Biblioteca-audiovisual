# ROSVOT para canto • 0.1.0 experimental

Use esta variante para estimar uma única melodia cantada. O Basic Pitch continua na variante transcricao-musical para material polifônico. Não sobrescreva uma transcrição validada. Confirme a fonte, as alturas, o ritmo e a harmonia antes de usar o resultado em aula.

## Preparação e exemplo

Linux x86-64 com CPU, Python 3.11 com venv ou uv, FFmpeg, unzip, curl, sha256sum e compilador C++ para pyworld. Reserve vários GB. Nesta pasta:

```bash
bash instalar.sh
py="$HOME/.local/share/rosvot-0.1.0/venv/bin/python"
"$py" testar.py
"$py" canto.py /caminho/gravacao.mp4 /caminho/saida-nova
```

ROSVOT_HOME permite trocar a pasta de instalação. Exporte o caminho absoluto e ajuste py. A instalação verifica os hashes dos arquivos baixados e aplica uma adaptação local para CPU. Se o download do Drive exigir confirmação manual, use o link oficial abaixo e coloque o ZIP intacto em ROSVOT_HOME com o nome pesos.zip. Não é necessário enviar o áudio para um serviço de transcrição.

O FFmpeg converte a entrada em mono a 24 kHz. A saída contém voz.mid, voz.musicxml e notas.json com notes e campos midi, start e duration em segundos. Para gravação com banda, experimente também a faixa vocals.wav gerada pelo Demucs na outra variante. O modelo pode trocar de cantor ou de oitava e perder pausas. O XML usa a grade provisória da conversão MIDI. Revise andamento, métrica, ligaduras, anacruse e duração das notas. Arquivos longos usam blocos de 60 s com 2 s de contexto nas bordas. Revise as emendas, pois pode haver cortes ou duplicações. Para PDF, abra a versão revisada em um editor de partituras.

## Evidência e limites

Teste com vogais sintetizadas em sete alturas, sem e com quatro notas graves em acompanhamento. A sequência MIDI esperada foi 60, 64, 67, 65, 64, 62, 60. O teste verifica alturas, desvio de ataque inferior a 120 ms, MIDI e MusicXML, unindo notas ligadas. Na primeira execução local os desvios máximos foram 45 e 50 ms, respectivamente. O Basic Pitch detectou 8 e 43 eventos nos mesmos áudios, incluindo notas de acompanhamento. Isso não mede a precisão em gravações comerciais. Não foram validados coros, gravações longas ou vozes humanas em português.

## Fontes

[ROSVOT de Ruiqi Li](https://github.com/RickyL-2000/ROSVOT/tree/3c8332bf43adae35f6e4d64971862f2f6139b310), código MIT com licença original preservada na instalação. [Pesos indicados pelo projeto](https://drive.google.com/file/d/1JNtNT37KiLq9uFQqHk7JFs-3trxd3bRh/view) para ROSVOT, RWBD e RMVPE. Consulte as condições de uso dos modelos e das gravações. Nenhum peso ou áudio pessoal é incluído no Git. A amostra de teste é gerada por síntese local.
