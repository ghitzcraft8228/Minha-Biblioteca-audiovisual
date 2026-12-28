# Ícones financeiros ilustrados — v0.1.0

**Status: visual aprovado pelo responsável da biblioteca em 28/12/2026.** Origem: desenhos vetoriais originais do vídeo de introdução a investimentos, selecionados no catálogo visual. Não contém ilustrações da personagem, áudio, dados pessoais nem assets de terceiros. Segue a política de uso do repositório; não foi atribuída licença aberta.

| Arquivos (em `assets/`) | Aplicação |
|---|---|
| carteira.svg | Salário, orçamento, entrada e saída de notas |
| nota.svg | Transferência e valores variáveis |
| banco.svg, banco-falencia.svg | Emissor e risco de crédito (mesma geometria, rachadura em camada separada) |
| moeda.svg, pilha-moedas.svg | Acúmulo, depósitos e retiradas |
| pote-vazio.svg, pote-reserva.svg | Reserva de emergência, enchimento e esvaziamento |
| edificio.svg | Imóvel, empresa ou patrimônio |

Governo e lojas ficaram fora da seleção. Use a variante quando fizer sentido para a cena; não é identidade obrigatória de todos os vídeos.

## Uso

Os nove SVGs têm fundo transparente, viewBox comum e elementos identificados por `data-parte`. Importáveis como imagens em HTML, Remotion, Motion Canvas, editores vetoriais e demais ferramentas compatíveis. Para manipular partes, use o SVG inline ou importe os grupos no renderizador. Sem dependências para gerar. A tipografia do texto usa DM Sans quando disponível e Arial como fallback; pode diferir ligeiramente da versão original em outros ambientes.

```js
import { iconeSvg } from './index.js';
const nota = iconeSvg('nota', {valor: '300'});
const reserva = iconeSvg('pote-reserva', {quantidade: 4});
const moeda = iconeSvg('moeda', {simbolo: 'R$'});
const banco = iconeSvg('banco', {cores: {verde: '#285C75'}});
```

`valor` aceita até 12 caracteres, `simbolo` até 3, `quantidade` inteiros de 0 a 12 (pote limitado a 8 moedas empilhadas), `cores` sobrescreve a paleta em hexadecimal RGB. Alterações de cor/valor são parâmetros, não novas aprovações estéticas. O número de moedas é uma representação, não uma equivalência financeira automática; associe rótulos aos valores reais. A animação e seus tempos ficam a cargo da cena, segundo o contrato temporal em segundos e o módulo motion-graphics. Por exemplo, mova a nota da carteira ao banco, alterne banco normal/falência e revele a rachadura em sincronia com a explicação.

Execute `node exemplo.js` nesta pasta para recriar os SVGs de referência. O teste `node --test tests/icones-financeiros.test.js` na raiz compara todos os assets e valida parâmetros e segurança do texto.
