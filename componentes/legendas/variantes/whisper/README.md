# Whisper local · 0.1.0 experimental

Na raiz do projeto, com Python 3.12 e CPU, use um ambiente virtual.

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r componentes/legendas/variantes/whisper/requirements.txt
python componentes/legendas/variantes/whisper/transcrever.py narracao.mp3 --modelo small --idioma pt --saida /tmp/aula
```

O primeiro uso baixa o modelo multilíngue. Para uso offline, passe o caminho do modelo CTranslate2 já baixado em --modelo. A narração fica local. Use a voz isolada e preserve a mesma posição temporal na montagem.

A saída inclui narracao.srt por segmento e narracao.json com cues e words. Passe qualquer lista a captionsAt(lista, t) em componentes/legendas/index.js. Cada evento contém text, start e duration em segundos. Tempos são estimativas. Revise pausas, cifras, nomes de notas e quebras de linha. A ferramenta não detecta eventos MIDI nem altera vídeos. Não sobrescreve arquivos existentes.

Teste de conversão com Node 20+ e Python 3 sem modelo em `node --test tests/whisper.test.js`. Para testar reconhecimento, execute o exemplo acima em uma amostra autorizada e confira os dois arquivos.

Motor [faster-whisper](https://github.com/SYSTRAN/faster-whisper) e modelo [Whisper convertido](https://huggingface.co/Systran/faster-whisper-small). Sem áudio ou pesos incorporados. PyAV fixado para compatibilidade com metadata_errors.
