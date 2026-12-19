# Contrato dos componentes

Os componentes têm uma lógica neutra e, futuramente, variantes visuais. Uma variante pode usar HTML/CSS, canvas, 3D, camadas 2D ou outra técnica; escolha no contexto do vídeo.

## Tempo e eventos
A unidade temporal é segundo. BPM converte batidas em segundos via `beatsToSeconds`. Eventos usam `start` (início em segundos) e `duration` (duração positiva). O intervalo é fechado no início e aberto no fim. Eventos sobrepostos podem ativar simultaneamente diferentes elementos.
O renderizador consulta o estado no tempo t; ele não precisa acumular ticks e pode reproduzir a mesma animação em diferentes FPS.

- Teclado: `notes: [{midi,start,duration}]`; número MIDI 0–127.
- Bateria: `hits: [{piece,start,duration}]`; peças permitidas: kick, snare, hihat, open-hihat, tom-high, tom-mid, tom-low, crash, ride.
- Violão: `events: [{string,fret,start,duration}]`; corda 1 é a mais aguda; 0 indica corda solta; afinação padrão E4 B3 G3 D3 A2 E2.
- Legendas: `cues: [{text,start,duration}]`.
A lógica apenas indica notas/peças ativas; representar pressionamento físico, batidas de baquetas, dedos ou som real exige uma variante visual/sonora apropriada.

## Adicionar uma variante
Coloque em `componentes/<categoria>/variantes/<nome>/` (instrumentos têm uma subpasta por instrumento). Inclua:
- implementação e dependências; versões pinadas quando necessário;
- demo, imagem/vídeo de preview quando houver;
- parâmetros, limites, origem/licença dos assets, versão;
- compatibilidade com o contrato de tempo;
- status experimental, testado ou aprovado e evidência de revisão.

Apenas após aprovação do responsável pela biblioteca, marque a variante como aprovada. Mantenha alterações reversíveis. Animações de projeto devem declarar a versão dos componentes utilizados.

## Critérios de qualidade
- conteúdo musical/didático correto e conferido; seleção contextual de técnicas que ajudem a compreensão, sem forçar metáforas ou etapas; consulte [Animação aplicada ao ensino](animacao-didatica.md);
- nenhum elemento errado tocado/realçado; ritmo e duração coerentes;
- visual legível no celular; sem sobreposição de texto/instrumento;
- hierarquia visual, espaços de respiro, contraste de texto, tipografia e consistência de cores/papéis entre cenas; consulte [Direção de arte](direcao-de-arte.md);
- movimento com intenção, profundidade e acabamento quando adequados;
- som e narração sincronizados, sem clipping, português brasileiro quando aplicável;
- marcações visuais conferidas contra a gravação definitiva e pausas suficientes para assimilação; não estimar ritmo somente pelo texto nem exceder a velocidade de leitura necessária; veja [Ritmo de compreensão](movimentos.md#ritmo-de-compreensão-e-sincronização-com-a-gravação);
- revisão de trechos críticos e arquivo final; diagnosticar problemas concretos, corrigir e verificar novamente; não confundir teste unitário com teste visual nem declarar critérios não verificados como aprovados. Consulte [Direção, revisão e aperfeiçoamento](revisao-de-producao.md).


## Curvas de movimento
Consulte [Padrão de movimentos](movimentos.md). As funções de movimento são determinísticas e recebem segundos; o preset define a curva e não altera os limites de tempo. As notas, legendas, batidas e outros eventos permanecem sob o relógio original. O renderizador aplica os valores calculados aos atributos visuais e mantém a intenção da cena. O núcleo não renderiza vídeo sozinho.
