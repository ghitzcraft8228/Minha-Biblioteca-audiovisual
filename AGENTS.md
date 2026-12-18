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

- No curso de acompanhamento ao piano, use Remotion para explicações conceituais, teclado ilustrativo e grades rítmicas. Nas demonstrações musicais, execução de trechos ou músicas completas e exercícios para tocar junto, use piano roll com notas caindo no estilo MIDIVisualizer, preferencialmente com MIDIVisualizer. Sincronize barras, duração real das notas, áudio e teclas; mão esquerda verde, direita roxa, melodia de referência laranja quando separada. Motion Canvas segue disponível como alternativa para explicações.
- Antes de produzir cada aula de piano baseada em repertório, localize uma partitura confiável e legalmente utilizável, registre a fonte e confira melodia, métrica, ritmo, anacruse e compatibilidade com a cifra. Documente transposição ou simplificação. Se não conseguir validar a partitura, informe a pendência e não invente a transcrição.
- Para violão, consulte exemplos/leitura-violao. Considere VexFlow para a pauta, alphaTab para a tablatura e SVGuitar para diagramas de acordes.

## Avaliação de cada vídeo

1. Antes do roteiro, consulte avaliacoes/historico.json. Aplique as decisões mais recentes do curso e da variante correspondente. O pedido atual tem prioridade. Não transfira preferências entre cursos sem indicação explícita.
2. Ao concluir, salve os novos componentes reutilizáveis como experimentais, com testes, documentação e catálogo conforme docs/contrato.md. Preserve versões anteriores e exclua mídias privadas e dados específicos da aula.
3. Na própria entrega, liste brevemente os componentes e versões usados e pergunte “O que você quer manter, mudar ou descartar?”. Aceite uma resposta livre. Em revisões, destaque as mudanças. Não condicione a entrega à resposta.
4. Ao receber a avaliação, atualize avaliacoes/historico.json conforme avaliacoes/README.md na mesma conversa. Registre preferências e correções por curso. Aprovar o vídeo inteiro não aprova automaticamente suas partes. Só promova uma variante no catálogo quando houver aprovação explícita dessa versão para reutilização.
5. Verifique a gravação e informe o commit. Sem acesso, peça a avaliação normalmente e entregue o registro pendente sem afirmar que foi salvo.

## Transcrição de músicas
Para tirar melodias de áudio ou vídeo autorizado, consulte componentes/audio/variantes/transcricao-musical/README.md. Confira FFmpeg e o ambiente com testar.py. Se faltar a instalação, use bash instalar.sh nessa pasta em Linux compatível. Verifique os resultados com a fonte antes de usar em aulas. Não publique áudio, pesos ou saídas pessoais.

Para a linha vocal, consulte componentes/audio/variantes/rosvot/README.md e teste a variante experimental ROSVOT em ambiente separado. Compare a gravação e a voz isolada se necessário. Preserve o Basic Pitch para notas simultâneas. Confira o tom, as durações e a métrica antes da aula.
