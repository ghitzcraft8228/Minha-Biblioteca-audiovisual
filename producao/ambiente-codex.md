# Ambiente audiovisual no Codex Cloud

## Preparar a partir da raiz do repositório

```bash
bash producao/preparar.sh codex
bash producao/verificar.sh codex
```

O perfil `codex` instala HTML/3D, inspeção no navegador, o exemplo de leitura de violão, MIDI/áudio e as fontes previstas pelos componentes. Os pacotes JS vêm dos lockfiles com `npm ci`. Os ambientes Python são sincronizados pelo `uv` com versões e hashes fixos. Os pacotes Python foram verificados em Linux x86-64 com CPython 3.12. As fontes vêm de uma revisão fixa do repositório Google Fonts, com os textos OFL preservados em `.ambientes/fontes`.

Em chats do Codex com acesso ao checkout e ao terminal, o [AGENTS.md](../AGENTS.md) orienta o agente a preparar e verificar o perfil ao iniciar trabalho audiovisual. Para executar a preparação também na inicialização de um ambiente Cloud salvo, use os dois comandos no **Install script** a partir da raiz do checkout. Em ambos os casos, o checkout deve conter esta configuração. Os diretórios `.ambientes/` e `node_modules/` são locais e podem ser recriados.

### Dependências do ambiente

- **Node.js ≥22.19 e npm** para o perfil visual. O núcleo continua compatível com Node.js 20+. O Cloud testado tinha Node.js 24.22.3 e npm 11.19.1.
- **Python 3.12 e uv** para áudio, fontes e Whisper. O instalador procura o interpretador local. A máquina testada tinha Python 3.12.14 e uv 0.13.9.
- **FFmpeg e FFprobe** no PATH. A montagem exige `libx264` e `aac`. Ambos estão presentes no FFmpeg 7.1.5 do Cloud.
- **Chromium/Chrome**. Para selecionar outro binário, use `CHROMIUM_PATH=/caminho/para/chromium` ao preparar e verificar. Sem binário de sistema, a preparação instala o Chromium do Playwright em `.ambientes/playwright`. As bibliotecas nativas do navegador precisam estar na imagem do sistema. O teste no Cloud usou Chromium 156 com WebGL2. A presença de WebGL2 não confirma aceleração por hardware.
- **Bibliotecas e recursos nativos**. Para as variantes de bateria de mesa e arpejos de violão, confirme FluidSynth 3, TimGM6mb em `/usr/share/sounds/sf2/TimGM6mb.sf2`, DejaVu Sans e Liberation Serif nos caminhos dos componentes. No Debian 13 do Cloud, os pacotes correspondentes são `libfluidsynth3`, `timgm6mb-soundfont`, `fonts-dejavu-core` e `fonts-liberation`. O perfil de áudio usa também SoundFile (libsndfile). Em outra imagem, declare os pacotes nativos na configuração da imagem. O script do repositório instala dependências apenas no checkout.
- **Rede na instalação**. npm, PyPI, arquivos públicos do Google Fonts no GitHub e, se necessário, o CDN do navegador do Playwright. Nenhuma chave de serviço é requerida.

Para que os componentes Python encontrem as fontes instaladas, execute da raiz e exporte caminhos absolutos antes de mudar de diretório.

```bash
export PIANO_FONTS="$PWD/.ambientes/fontes"
export FONTE_NORMAL="$PIANO_FONTS/inter/Inter_400Regular.ttf"
export FONTE_FORTE="$PIANO_FONTS/inter/Inter_700Bold.ttf"
```

### Perfis e inventário

| Perfil ou variante | Ferramentas e estado |
| --- | --- |
| `base` | Diagnóstico de Node, FFmpeg, FFprobe, Python e Git. O verificador roda a suíte Node, valida e planeja um manifesto existente e testa FFmpeg/FFprobe por pipe com WAV silencioso. |
| `visual` | HyperFrames 0.10.82, Three.js 0.188.0, Playwright 1.62.1 e esbuild 0.28.2. Exemplo de violão com alphaTab 1.9.0, VexFlow 5.11.0 e SVGuitar 2.11.1. O verificador do perfil `codex` roda o lint do HyperFrames, o teste WebGL2 em memória e os testes do exemplo. |
| `audio` e `fontes` | Mido, pretty_midi, NumPy, Pillow, pyFluidSynth, OpenCV headless, SoundFile e FontTools. O teste percorre leitura/escrita de MIDI e WAV em memória, carga de SoundFont, processamento de imagem e abertura das fontes quando instaladas. |
| `remotion` | Remotion, Remotion Player e CLI 4.0.552, React/React DOM 19.2.7. O ONNX mantém os binários empacotados e pula o download opcional de bibliotecas CUDA. O teste confere as versões e navega até um quadro no Player. |
| `whisper` | Faster Whisper 1.2.1 e PyAV 16.0.1, com dependências transitivas travadas. Verifica imports e conversão de eventos de legenda em teste de fixture. O reconhecimento de fala depende de pesos escolhidos para a produção. |
| Qwen3-TTS | Variante local separada. Python 3.12, qwen-tts 0.1.1, PyTorch/torchaudio CPU 2.6.0, SoundFile, Qwen3-TTS-12Hz-1.7B-Base e caminhos privados da referência e transcrição autorizadas. Dependências e modelo ficam fora dos perfis padrão. |
| Transcrição musical e ROSVOT | Perfis próprios com Python 3.11, FFmpeg, PyTorch/torchaudio CPU e vários GB de dependências e pesos. A transcrição inclui Demucs, Basic Pitch, TensorFlow, librosa, CREPE/torchcrepe, ONNX Runtime e music21. ROSVOT inclui pyworld, compilador C++, curl, unzip e sha256sum, além do código e pesos verificados pelo seu instalador. A lista declarada da transcrição resolveu para Python 3.11, mas esse interpretador não estava no PATH do Cloud. Instalação completa e inferência seguem pendentes de uma tarefa que precise dos pesos. |
| Outras opções do catálogo | Anime.js 4.2.2 está incorporado ao demo HTML. Blender 4.3.2 está disponível no Cloud para as variantes que pedem Blender 4.3. Motion Canvas, MIDIVisualizer e Manim são opções por produção sem verificação funcional nesta configuração. ElevenLabs depende de autorização e acesso ao serviço. |

O pacote HyperFrames contém as skills upstream `hyperframes`, `hyperframes-cli` e `media-use` em `producao/visual/node_modules/hyperframes/dist/skills/`. Elas ficam disponíveis para consulta após a instalação. Para descoberta no Codex, o repositório precisaria publicar skills revisadas em `.agents/skills/`. O fluxo deste repositório está descrito em [AGENTS.md](../AGENTS.md) e no [catálogo](../catalogo.json). Os verificadores desativam a telemetria do HyperFrames e usam somente os comandos locais de versão e lint.

### Remotion e Whisper sob demanda

Para avaliar Remotion localmente, ou usar quando elegível pela [licença do Remotion](https://www.remotion.dev/docs/license), prepare primeiro o perfil visual. Para reconhecimento de fala, o perfil Whisper instala os pacotes sem baixar pesos.

```bash
bash producao/preparar.sh visual
bash producao/preparar.sh remotion
bash producao/verificar.sh remotion

bash producao/preparar.sh whisper
bash producao/verificar.sh whisper
```

A verificação cobre instalação, importação, regras de composição e execução de amostras mínimas. A montagem MP4, exportações dos motores, qualidade visual final e inferência dos modelos seguem sem teste de ponta a ponta. Renderização de vídeo, inclusive prévia em arquivo, exige aprovação explícita para a produção. Serviços pagos ficam fora da configuração.

### Atualizar os locks

Para mudar uma dependência, atualize o manifesto do perfil e regenere seu lockfile. Para áudio e Whisper, os arquivos de entrada são `producao/audio.in` e o `requirements.txt` da variante, respectivamente.

```bash
uv pip compile producao/audio.in --python-version 3.12 --generate-hashes -o producao/audio.txt
uv pip compile componentes/legendas/variantes/whisper/requirements.txt --python-version 3.12 --generate-hashes -o producao/whisper.txt
```

Após atualizar, prepare e verifique o perfil correspondente antes de versionar o novo lockfile.
