# Infraestrutura de produção — experimental v0.1.0

Padronize o ambiente, os contratos, a sincronização e a exportação, **não a estética nem a didática**. Cada cena pode usar o motor, layout, técnicas e acabamento que fazem sentido para seu objetivo. O manifesto não é roteiro obrigatório, nem seleciona ferramentas automaticamente.

## Preparar e planejar (sem render)

- Node.js 20+, FFmpeg e FFprobe no PATH para montagem; Python 3 é opcional para áudio e ferramentas Python.
- O núcleo não tem pacotes npm. Para diagnosticar as ferramentas reais:
  `npm run producao -- doctor`.
- Em Linux/macOS, `bash producao/preparar.sh base` verifica Node e ferramentas de base; instale o que faltar via gerenciador do ambiente. Não modifica o sistema.
- Perfil opcional de instalação isolada: `bash producao/preparar.sh whisper` instala as dependências já listadas da variante Whisper em .ambientes/whisper, quando houver rede para pacotes. Não baixa pesos. A instalação requer autorização para baixar dependências; não use por padrão. Qwen, ROSVOT e transcrição musical seguem seus próprios READMEs e ambientes; demais renderizadores ainda não possuem instalação integrada.
- `npm run producao -- novo projetos/identificador` cria uma pasta nova local, sem arquivos de mídia e sem estética pré-definida. O diretório projetos/ não vai para o Git por padrão.
- Preencha projeto.json com o roteiro de montagem (cenas, objetivos, ferramenta, componentes/versões, formato, duração e caminhos).
- `npm run producao -- validar projetos/identificador`: valida campos e estrutura.
- `npm run producao -- planejar projetos/identificador`: calcula a linha do tempo em segundos, sem criar vídeo. Exemplo reproduzível: `npm run producao -- planejar exemplos/producao`, com cenas fictícias, sem mídias.

O campo ferramenta é descritivo; **não executa nem instala** o renderizador escolhido. Use o catálogo para escolher e testar componentes. Preserve os tempos da narração final e do material musical autorizado. O formato 1920×1080/30 fps do comando novo é editável, não um padrão obrigatório para todas as aulas.

## Montagem local (somente após aprovação explícita)

Produza os clipes individuais no renderizador escolhido, respeitando o fluxo de aprovações do projeto. Coloque os clipes finais em cenas/ com resolução, fps e duração coerentes com o manifesto. Use caminhos relativos; os dados não são comandos de shell.

Três modos de áudio:
- cenas: cada clipe tem sua faixa final de áudio;
- faixa-final: caminho relativo de uma mixagem final já sincronizada, com duração compatível;
- sem-audio: exportação silenciosa intencional.

`npm run producao -- preflight projetos/identificador` usa FFprobe para validar os clipes/áudio, sem gerar vídeo.

**Só execute após aprovação específica do usuário para renderizar o vídeo, incluindo prévias:** `npm run producao -- render projetos/identificador --aprovado`. O sinalizador registra a decisão; não é autorização por si só. A montagem utiliza FFmpeg com clipes prontos, concatena-os em ordem, exporta H.264/AAC quando aplicável e não sobrescreve arquivo existente. Não é um motor de animação, não chama APIs, não gera imagens, música ou locução. Adapte/componha cenas complexas no renderer adequado. Revisar duração e sincronização antes e após (o resultado da concatenação depende das fontes).

`npm run producao -- verificar projetos/identificador` confere resolução, FPS, duração e existência/ausência de trilha, e lista a revisão humana ainda necessária. Não é detector de sobreposição, erro musical, pronúncia, clipping ou qualidade didática: inspecione a exportação com os padrões de docs/revisao-de-producao.md. O resultado é experimental; montagem MP4 ponta a ponta ainda requer um teste de mídia autorizado.

## Recursos e reprodutibilidade

- Controle as versões por componente e ferramenta; não espalhe configurações por conversas. Registre quais foram realmente usadas e documente dependências inéditas após testes.
- Mantenha as referências privadas fora do Git, salvo arquivo exato cuja publicação esteja especificamente autorizada. Veja recursos/vozes/README.md. Chaves em variáveis de ambiente privadas. Nunca coloque os valores no manifesto, histórico ou logs.
- Novos modelos de projeto devem incluir fonte, versão, dependências, exemplo reproduzível com conteúdo original/autorizado e teste. Exporte apenas quando aprovado. Não publicar arquivos de aula com dados privados ou recursos de terceiros não autorizados.

## Próximas fases

1. Integrar renderizadores por adaptadores opcionais, com versões fixadas, testes de instalação e projetos de referência autossuficientes.
2. Ampliar o acervo de cenas por função (comparação, transformação, demonstração, visualização temporal), mantendo a escolha visual contextual.
3. Evoluir o controle de qualidade com validações de clipping, sincronização e layout por renderizador; revisão artística e didática continua indispensável.
4. Tornar as avaliações e os manifestos de produção mais reproduzíveis; integrar melhorias aprovadas sem congelar o estilo.
