# Shapes de acompanhamento · 0.1.0 · experimental

Adaptador para SVGuitar 2.11.1 (MIT, https://github.com/omnibrain/svguitar), baseado em exemplos/leitura-violao. Gera o diagrama que acompanha a cifra na execução. Compatível com Fluxo 0.1.0. As cores seguem o painel de violão. Não inclui imagens, gravações ou dados de repertório.

## Uso

Em Node 24, instale as dependências locais com `npm install --no-save svguitar@2.11.1 svgdom@0.1.31`. Execute `node teste.cjs` e `node exemplo.cjs`. Os três SVGs de exemplo são saídas locais. No navegador clássico, carregue svguitar.umd.js antes de diagrama.js.

A função desenharShape(alvo, casas, pestanas) limpa o contêiner DOM e devolve o SVG. Passe seis valores da sexta à primeira corda. Use null para excluir uma corda da posição-base, 0 para solta e 1 a 4 para a casa. Uma pestana informa fromString, toString e fret. Consulte exemplo.cjs. A variante representa as quatro primeiras casas e não infere digitação a partir da cifra.

## Montagem

Use a posição da execução. Mostre a cifra sobre o desenho e preserve a contagem abaixo. Troque o diagrama no instante da mudança harmônica, inclusive no meio de um compasso. Mantenha ornamentos, baixos de passagem e alterações breves na tablatura. O desenho não é uma instrução para tocar todas as cordas simultaneamente. Se mudar a posição de referência, gere um novo SVG mesmo quando o nome do acorde permanecer igual.
