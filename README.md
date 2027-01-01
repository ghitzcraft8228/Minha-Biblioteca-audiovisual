# Biblioteca audiovisual — v0.1.0

Biblioteca reutilizável de componentes para produzir animações e videoaulas com ChatGPT e Codex. **A organização é pela função, nunca pelo estilo.** Teclado, bateria e violão podem receber versões 2D, 2.5D, 3D ou outras aparências conforme cada projeto.

## O que já existe
- [Ícones financeiros ilustrados](componentes/elementos-financeiros/variantes/ilustrados): nove SVGs aprovados, transparentes e personalizáveis para explicações e animações de dinheiro, reserva, instituições e patrimônio.
- [Narração PT-BR com clonagem local no Qwen3-TTS Base](componentes/audio/variantes/qwen-clonagem-pt-br): A versão A (calma) é a voz padrão de todas as videoaulas narradas, inclusive piano, violão e bateria de mesa. Usar Qwen3-TTS-12Hz-1.7B-Base local em ICL com a gravação original autorizada da versão A e a transcrição fiel. Revisar cada trecho antes de sincronizar. Mantenha a referência e os áudios privados; revise interpretação e pronúncia antes de sincronizar.
- No curso de piano, use exclusivamente Qwen3-TTS-12Hz-1.7B-Base local em ICL com a referência A (calma) autorizada e transcrição fiel. Se indisponível ou reprovado na revisão, informe a pendência e preserve a montagem. Não use outra voz, nem provisoriamente.
- Um núcleo de tempo e eventos sincronizáveis com vídeo e áudio.
- Comportamento básico reutilizável de teclado (notas), bateria (peças/batidas) e violão (cordas/casas).
- [Curvas de movimento e presets automáticos](docs/movimentos.md), transições e legendas. A sincronização musical permanece independente da suavização.
- [Direção de arte e acabamento](docs/direcao-de-arte.md): perfis visuais, contraste de cores, consistência semântica e esquemas de comparação.
- [Animação aplicada ao ensino](docs/animacao-didatica.md): repertório flexível de demonstrações, metáforas, revelação progressiva e redução de sobrecarga.
- [Direção, revisão e aperfeiçoamento contínuo](docs/revisao-de-producao.md): planejar pelo objetivo da cena, prototipar, comparar técnicas quando útil, revisar, corrigir, exportar e registrar aprendizados reutilizáveis sem engessar estilos.
- Catálogo, instruções de uso para agentes, critérios de qualidade, exemplo e testes automatizados.

**Importante:** a versão inicial contém a lógica dos componentes, não modelos 3D, imagens finais, motor integrado de animação de cenas ou biblioteca de sons. A aparência deverá ser criada e aprovada antes de virar um recurso visual definitivo. As categorias marcadas como planejadas são espaços organizados para futuras contribuições.

## Usar no Codex
1. Abra este repositório como projeto.
2. Peça que o agente leia `AGENTS.md` e `catalogo.json` antes de produzir.
3. No roteiro, diga quais recursos deseja reutilizar. Ex.: “Use o componente teclado, programe a progressão C–Am–F–G a 80 BPM e me apresente opções visuais antes de renderizar.”
4. Se faltar uma aparência ou função, peça para criar uma variante sem apagar o que já está aprovado.
5. Valide amostras críticas, revise a produção e confira o arquivo final conforme [o processo de revisão](docs/revisao-de-producao.md). Corrija antes da entrega e registre aprendizados recorrentes no histórico.
6. Após aprovação, registre a nova versão no catálogo, preserve os testes e salve a mudança no Git.

## Infraestrutura de produção (experimental)

Consulte [producao/README.md](producao/README.md). Diagnóstico de ambiente, criação de projeto, manifesto de cenas, planejamento e preflight sem gerar vídeo. A montagem local de clipes prontos via FFmpeg é opcional e exige aprovação específica para renderização. A infraestrutura é compartilhada; direção de arte, estratégias didáticas e renderizadores são escolhidos por cena, não impostos pelo sistema.

```sh
npm run producao -- doctor
npm run producao -- planejar exemplos/producao
npm run producao -- novo projetos/meu-projeto
```

## Testes locais
Requer Node.js 20+ para a lógica; não precisa instalar pacotes.
```sh
npm test
npm run demo
node exemplos/movimentos.js
```
Os exemplos geram dados de animação; a integração com HyperFrames, Remotion, Three.js, FFmpeg ou outros renderizadores será feita conforme as necessidades reais de produção. O catálogo é um repertório de opções, não uma lista de ferramentas obrigatórias por vídeo. O status `referenciado` registra uma opção identificada; não comprova instalação ou teste da ferramenta no ambiente atual. Um SDK ou repositório de código não garante acesso a um serviço hospedado. Preserve os resultados visuais aprovados, escolhendo a implementação mais adequada e econômica.

## Estrutura
```
componentes/
  instrumentos/
    teclado/
    bateria/
    violao/
  motion-graphics/
  elementos-financeiros/
  direcao-de-arte/
  transicoes/
  legendas/
  cenarios/
  iluminacao/
  audio/
  modelos-de-video/
nucleo/
producao/
recursos/vozes/
exemplos/
tests/
docs/
catalogo.json
AGENTS.md
```

Cada categoria pode crescer com variantes, recursos visuais, demonstrações, documentação e testes. Nenhuma variante é automaticamente o padrão. Consulte [o catálogo](catalogo.json), [a especificação de componentes](docs/contrato.md), e [as instruções para o Projeto do ChatGPT](docs/projeto-chatgpt.md).

## Política para recursos
Não guardar chaves de API, credenciais, arquivos pessoais, narrações privadas nem vídeos brutos sem necessidade. Registre origem e autorização de uso de todo recurso de terceiros. O repositório foi publicado, mas nenhuma licença aberta foi definida. Não presuma que o código ou recursos de terceiros possam ser reutilizados por terceiros sem autorização.

## Transcrição local
A variante experimental [Whisper](componentes/legendas/variantes/whisper) gera SRT e JSON com tempos por palavra a partir da narração final. Requer Python e instalação opcional. Revise o texto e os tempos antes de renderizar.

## Transcrição musical
[Instalador e teste](componentes/audio/variantes/transcricao-musical) para extração experimental de notas, MIDI e MusicXML com separação vocal opcional.

Para canto, considere o [ROSVOT experimental em CPU](componentes/audio/variantes/rosvot) com ambiente separado, teste de voz sintética e exportação MIDI, MusicXML e JSON.
