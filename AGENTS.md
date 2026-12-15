# Instruções permanentes — Biblioteca audiovisual

- Leia README.md, catalogo.json e docs/contrato.md antes de criar uma produção ou modificar componentes.
- Reutilize a lógica, recursos e variantes existentes antes de reconstruir do zero. Não presuma que uma versão visual existe quando o catálogo informa apenas lógica ou planejamento.
- As categorias são funcionais (teclado, bateria, violão etc.). Nunca imponha 2D, 3D, anime ou outra aparência como padrão. Pergunte ou proponha opções quando a direção visual ainda não estiver decidida.
- Separe comportamento musical, tempo e dados da aparência/renderização. Preserve as interfaces existentes; alterações incompatíveis exigem nova versão e documentação.
- Use narração em português brasileiro quando solicitada, confira a pronúncia e sincronize o visual com o áudio. Nunca use vozes clonadas ou recursos de terceiros sem autorização adequada.
- Para cada produção, leia roteiro e storyboard, identifique componentes existentes, selecione variantes autorizadas, faça uma demonstração curta de cenas críticas, revise, renderize e confira resultado. Não finja ter usado uma ferramenta que não executou.
- Antes de recomendar serviços pagos, confirme preços, limites e licença atuais; informe o que não conseguiu verificar.
- Não gaste créditos em serviços externos sem autorização. Prefira processamento local quando adequado.
- Não promover visual ou mudança de comportamento a “aprovado” sem aprovação explícita do responsável pela biblioteca. Protótipos ficam marcados como experimentais e não substituem versões já aprovadas.
- Todo novo componente deve ter README, configuração de exemplo, testes quando aplicáveis, descrição de variantes, origem dos assets e atualização do catálogo. Mantenha o repositório livre de segredos e exports pesados.
- Teste a lógica antes de concluir; para um vídeo, confira enquadramento, legibilidade, sincronização, continuidade, ensino e áudio na exportação final.

## Seleção de ferramentas para vídeos

- Antes do storyboard, consulte `ferramentas_externas` em `catalogo.json`. Escolha por cena e reutilize os componentes locais compatíveis. Uma entrada no catálogo não implica instalação ou aprovação.
- Considere Remotion para modelos em React, Motion Canvas para explicações animadas, MIDIVisualizer para execução ao piano e HyperFrames para composição e edição. Combine apenas quando houver benefício didático.
- Para uma ferramenta ainda sem teste, valide uma cena curta antes da produção completa. Confira a licença vigente e informe quais ferramentas foram de fato usadas. Não contrate planos nem consuma créditos pagos sem autorização.

- No curso de acompanhamento ao piano, priorize Remotion para explicações e como referência visual do teclado. Use MIDIVisualizer para músicas completas ou trechos para tocar junto. Motion Canvas segue disponível como alternativa.
- Para violão, consulte exemplos/leitura-violao. Considere VexFlow para a pauta, alphaTab para a tablatura e SVGuitar para diagramas de acordes.
