# Instruções permanentes — Biblioteca audiovisual

- Leia README.md, catalogo.json e docs/contrato.md antes de criar uma produção ou modificar componentes. Em produções audiovisuais, consulte também docs/revisao-de-producao.md.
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

- Antes do storyboard, consulte `ferramentas_externas` em `catalogo.json` como repertório de opções. A consulta é obrigatória quando houver acesso; o uso de qualquer ferramenta específica não é. Selecione por cena conforme qualidade, necessidade, custo, disponibilidade e compatibilidade; reutilize componentes compatíveis. Uma ferramenta catalogada, testada ou preferida não é uma dependência obrigatória de toda produção. Use outra ferramenta ou solução local mais simples quando adequada; quando o usuário solicitar uma ferramenta explicitamente para uma produção, respeite o pedido e informe se houver impedimento.
- Remotion, Motion Canvas, MIDIVisualizer, HyperFrames, Three.js, FFmpeg, ElevenLabs, Manim e demais ferramentas são opções selecionadas conforme a função da cena; não é necessário utilizar todas, nem combinar ferramentas se uma solução simples resolver. Combine apenas quando houver benefício real. Uma dependência técnica do componente selecionado pode ser necessária para aquele componente, não para outros projetos.
- Distinguir conhecer uma ferramenta, acessar o código/SDK e conseguir executá-la no ambiente atual. Antes de prometer uso, conferir instalação, dependências, acesso à API/conector quando necessário, licença e limites. Se houver indisponibilidade, selecionar uma alternativa compatível ou informar a limitação; não declarar execução que não aconteceu.
- Para uma ferramenta ainda sem teste, valide uma cena curta antes da produção completa. Confira a licença vigente e informe quais ferramentas foram de fato usadas. Não contrate planos nem consuma créditos pagos sem autorização.

- No curso de acompanhamento ao piano, Remotion é uma preferência para explicações conceituais, teclado ilustrativo e grades rítmicas, não uma obrigação. Para demonstrações musicais, execução de trechos ou músicas completas e exercícios para tocar junto, preserve a referência visual aprovada de piano roll com notas caindo; MIDIVisualizer é uma opção preferida, mas qualquer renderizador capaz de reproduzir o resultado com precisão pode ser utilizado. Sincronize barras, duração real das notas, áudio e teclas; mão esquerda verde, direita roxa, melodia de referência laranja quando separada. Motion Canvas e outras soluções seguem disponíveis para explicações.
- Antes de produzir cada aula de piano baseada em repertório, localize uma partitura confiável e legalmente utilizável, registre a fonte e confira melodia, métrica, ritmo, anacruse e compatibilidade com a cifra. Documente transposição ou simplificação. Se não conseguir validar a partitura, informe a pendência e não invente a transcrição.
- Para violão, consulte exemplos/leitura-violao. Considere VexFlow para a pauta, alphaTab para a tablatura e SVGuitar para diagramas de acordes.

## Direção, comparação e revisão de produção

- Consulte [docs/revisao-de-producao.md](docs/revisao-de-producao.md) antes do planejamento e novamente na revisão. Defina o que o espectador precisa perceber, compreender, sentir ou executar em cada cena; selecione a técnica pela função, não pela complexidade ou preferência automática.
- Valide cenas críticas por amostra antes da renderização completa, respeitando as aprovações intermediárias combinadas. Compare A/B quando houver dúvida real: mantenha conteúdo, eventos, tempo e áudio equivalentes quando pertinentes; isole o aspecto avaliado e escolha pelo objetivo. Reutilize soluções aprovadas; não imponha comparação em toda cena.
- Faça uma revisão crítica antes de concluir a entrega: diagnóstico de hierarquia/confusão, ritmo de compreensão, física/aceleração/intenção, composição/acabamento, envolvimento, precisão/continuidade e sincronismo/áudio conforme aplicáveis. Inspecione a exportação real e combine verificações técnicas com revisão visual/auditiva disponível. Não declare aprovado o que não verificou; indique limitações.
- Localize problemas por cena/tempo e evidência, corrija a causa sem modificar partes aprovadas e confira novamente os pontos alterados após exportar. Registre no histórico aprendizados recorrentes ou reutilizáveis com contexto, âmbito e exceções; considere componentes/testes para lógica determinística e documentação para decisões artísticas. Não converta toda correção em regra rígida ou promova variantes sem autorização.
- A investigação de alternativas de narração permanece pendente; não adote um TTS novo como padrão por causa desta etapa de revisão. Preserve as regras de autorização, custo e PT-BR.

## Avaliação de cada vídeo

1. Antes do roteiro, consulte avaliacoes/historico.json. Aplique as decisões mais recentes do curso e da variante correspondente. O pedido atual tem prioridade. Não transfira preferências entre cursos sem indicação explícita.
2. Ao concluir, salve os novos componentes reutilizáveis como experimentais, com testes, documentação e catálogo conforme docs/contrato.md. Preserve versões anteriores e exclua mídias privadas e dados específicos da aula.
3. Na própria entrega, liste brevemente os componentes e versões usados e pergunte “O que você quer manter, mudar ou descartar?”. Aceite uma resposta livre. Em revisões, destaque as mudanças. Não condicione a entrega à resposta.
4. Ao receber a avaliação, atualize avaliacoes/historico.json conforme avaliacoes/README.md na mesma conversa. Registre preferências e correções por curso. Aprovar o vídeo inteiro não aprova automaticamente suas partes. Só promova uma variante no catálogo quando houver aprovação explícita dessa versão para reutilização.
5. Verifique a gravação e informe o commit. Sem acesso, peça a avaliação normalmente e entregue o registro pendente sem afirmar que foi salvo.

## Transcrição de músicas
Para tirar melodias de áudio ou vídeo autorizado, consulte componentes/audio/variantes/transcricao-musical/README.md. Confira FFmpeg e o ambiente com testar.py. Se faltar a instalação, use bash instalar.sh nessa pasta em Linux compatível. Verifique os resultados com a fonte antes de usar em aulas. Não publique áudio, pesos ou saídas pessoais.

Para a linha vocal, considere a variante experimental ROSVOT em componentes/audio/variantes/rosvot/README.md; se a escolher, teste em ambiente separado. Compare a gravação e a voz isolada se necessário. Preserve o Basic Pitch para notas simultâneas. Confira o tom, as durações e a métrica antes da aula.


## Padrão de movimento e sincronização

- Consulte `docs/movimentos.md` e reutilize `componentes/motion-graphics/index.js` antes de criar curvas ou movimentar elementos. Selecione o preset pela função de cada elemento e use as preferências já registradas no curso. Não exija indicação manual de easing em cada cena.
- Elementos que codificam tempo (notas caindo no piano roll, cursor musical, barra de progresso temporal) usam movimento linear e o relógio original. Não altere BPM, ataques, durações, posição da nota no instante do ataque ou sincronização com áudio para melhorar a estética. Animações decorativas ficam separadas.
- Para títulos/ícones que entram, comece com ease-out; para saídas, ease-in; para deslocamento de objetos e câmera que começa e termina parada, ease-in-out. Quedas estilizadas podem usar ease-in. Ajuste duração, percurso e intensidade conforme a função e o roteiro.
- Nos movimentos físicos de instrumentos, fixe o contato no tempo do ataque musical; a aproximação pode acelerar e o retorno desacelerar. Use impactAt quando adequado. Não trate a curva como simulação física real nem modifique o áudio.
- Antecipe movimentos ou eventos quando isso ajuda a perceber o que vem a seguir (por exemplo, notas caindo e o marcador aprovado de arpejos no violão). Preserve as referências aprovadas e sincronize o contato com o ataque real.
- Teclado: torne cada novo ataque da mesma tecla visivelmente distinto, mesmo em repetição sem pausa. Use `keyboardArticulation` ou o campo `articulation` de `frame`/rolagem; atenue o brilho antes do novo ataque e reforce-o no ataque, usando pulso em repetições rápidas. Nunca insira pausas no áudio, altere a duração original ou desative o estado musical para obter o efeito. Adapte e confira em cada renderer externo e no FPS final.
- Movimentos secundários só quando ajudam a compreensão ou a naturalidade sem competir com a informação principal. No violão, preserve o marcador de antecipação aprovado e não acrescente vibração decorativa das cordas por padrão.
- Use stagger (entradas ou saídas escalonadas) com `staggerAt` quando uma sequência de itens precisar guiar a atenção; entradas simultâneas continuam válidas se o conjunto precisar ser percebido de uma vez. Nunca escalone eventos ligados ao relógio musical.
- Use a gravação definitiva da narração como referência de tempo, não uma estimativa da velocidade de leitura. Finalize a voz, confira pronúncia, transcrição e os tempos reais de palavras/frases (Whisper ou marcação manual conforme o projeto); ancore cada revelação visual à ideia correspondente. Se o áudio mudar, revise as marcações e a animação.
- Reserve pausas de compreensão após informações complexas, construção de fórmulas e antes de revelações; o tempo para falar não é o mesmo que o tempo para compreender. Os exemplos rápidos da aula de ritmo foram considerados rápidos demais; amplie as pausas quando necessário e confirme ouvindo o áudio final e acompanhando a imagem sem ler o roteiro. Não adote uma duração fixa nem acelere a narração para encaixar no layout. Não preencha silêncio útil com fala ou ornamento; nas demonstrações musicais, preserve espaço para escuta e o relógio musical original.
- Use hold (repouso visual) com `enterHoldExitAt` quando texto, fórmula, diagrama ou demonstração precisar permanecer legível. Escolha a duração conforme a complexidade e a narração; não deixe a cena parada além do que ajuda a compreensão. Preserve movimento informativo útil em outras camadas. Avalie e refine ambos os padrões na revisão de cada vídeo; são preferências flexíveis, não obrigações.
- Evite suavização indiscriminada, deformações e movimentos distrativos. Cortes secos, deslocamentos constantes e movimentos abruptos são válidos quando intencionais. Exceções estéticas não podem distorcer informações temporais.
- Verifique o uso das curvas no renderizador efetivamente escolhido; não declare integração automática se o componente não foi importado ou adaptado. Confira a cena de amostra, o sincronismo e o resultado exportado.
- No curso de animação, após estudar uma técnica, avalie se cabe uma regra permanente ou código reutilizável; proponha a integração e, após aprovação, implemente, teste, documente e registre o commit. Não converta todo conceito artístico em uma restrição rígida.

## Direção de arte e acabamento
- Consulte `docs/direcao-de-arte.md` e o perfil visual do projeto antes do storyboard ou renderização. Defina o protagonista, ordene as informações auxiliares e preserve espaços de respiro. Não destaque nem exiba tudo simultaneamente.
- Use uma paleta funcional e contraste legível; mantenha cores semânticas consistentes por curso, em especial verde/esquerda, roxo/direita e laranja/melodia de referência no piano. Não imponha um estilo ou transponha preferências visuais entre cursos sem indicação.
- Use tipografia coerente por papel, com leitura confortável no celular. Aplique profundidade, iluminação, sombras e acabamentos somente quando beneficiam a leitura, a naturalidade ou a proposta artística; não imponha 3D.
- Preserve a identidade entre cenas e aulas ao reutilizar perfis, referências e componentes já aprovados. Varie o layout conforme a função e documente exceções. Consulte as verificações auxiliares de `componentes/direcao-de-arte`, mas sempre revise o render final.
- No curso de animação, priorize demonstrações práticas e comparações visuais de técnicas, em vez de exercícios obrigatórios ao fim de cada subtópico. Aplique o padrão aprovado progressivamente às próximas produções e refine com as avaliações.

## Animação aplicada ao ensino
- Consulte `docs/animacao-didatica.md` como repertório de técnicas opcionais, não como um roteiro obrigatório. Considere a dificuldade, o objetivo da cena e o ganho de compreensão antes de escolher demonstração direta, metáfora visual, revelação progressiva ou visão de conjunto. Uma explicação direta ou imagem parada pode ser a melhor escolha.
- Quando um conceito abstrato se beneficiar de visualização, considere o percurso conceito → mecanismo/relações → representação → consequências. É uma heurística flexível; preserve o significado real, indique simplificações relevantes e não force metáforas que distorçam ou acrescentem complexidade.
- Para reduzir sobrecarga, revele informação quando necessária, mantenha a que ainda cumpre função e retire apenas a que deixa de ajudar. Preserve visão geral, pistas de antecipação, tempo e informações simultâneas quando forem úteis; ajuste o ritmo à gravação final e à compreensão. Não aplique a progressão a todas as cenas.
- Revise o benefício didático dos efeitos junto à amostra e ao resultado final; descarte ou simplifique técnicas sem ganho de compreensão. A aplicação é uma decisão contextual, aprovada como possibilidade, não como obrigação.
