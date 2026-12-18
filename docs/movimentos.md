# Padrão de movimentos — v0.2.0

**Objetivo:** deixar movimentos mais naturais sem prejudicar informações didáticas ou musicais. Os padrões são decisões iniciais adaptáveis, não regras artísticas absolutas.

| Função | Preset | Curva inicial |
|---|---|---|
| Nota caindo | falling-notes | linear |
| Cursor musical | musical-cursor | linear |
| Barra de progresso temporal | progress-bar | linear |
| Outro mapeamento direto de tempo | timeline | linear |
| Entrada de texto/ícone | title-in | ease-out |
| Saída de texto/ícone | title-out | ease-in |
| Câmera que começa e termina parada | camera | ease-in-out |
| Deslocamento visual de um objeto | object-move | ease-in-out |
| Queda estilizada | fall | ease-in |
| Aproximação de golpe | strike | ease-in |
| Retorno de um golpe | rebound | ease-out |
| Transição gradual | transition | ease-in-out |

As curvas são funções normalizadas de 0 a 1: linear = p; ease-in = p²; ease-out = 1−(1−p)²; ease-in-out = p²(3−2p) (smoothstep anterior). Não são necessariamente iguais às curvas CSS de mesmo nome.

## Uso

```js
import { motionAt, impactAt } from './componentes/motion-graphics/index.js';

// A própria função escolhe ease-out. A posição vai de -80 a 0.
const x = motionAt(t, {
  preset: 'title-in', start: 2, duration: 0.5,
  from: -80, to: 0, strength: 1,
});

// Câmera com suavização moderada.
const zoom = motionAt(t, {
  preset: 'camera', start: 5, duration: 2,
  from: 1, to: 1.15, strength: 0.7,
});

// Cursor que representa os segundos sem distorção.
const cursor = motionAt(t, {
  preset: 'musical-cursor', start: 0, duration: 4, from: 0, to: 400,
});

// Exemplo visual de uma única batida: ângulo de repouso para contato e retorno.
const angulo = impactAt(t, {
  impactTime: 3, approachDuration: 0.15, recoveryDuration: 0.20,
  rest: 45, contact: 0,
});
```

Todos os tempos são segundos; o renderizador calcula t a partir da linha do tempo (por exemplo, frame/FPS para vídeo). `from` e `to` são números na unidade que o renderizador utiliza. `strength` em [0,1] mistura percurso linear com a curva selecionada: 0 = linear; 1 = efeito integral. `curve` permite substituir o padrão por outra curva conhecida em movimentos não bloqueados. Para posições em dois eixos, consulte a função para cada eixo. A trajetória pode exigir desenho próprio, por exemplo arco de uma baqueta em vez de translação reta.

A mesma duração e os mesmos pontos inicial/final são preservados. O caso de golpe fixa o contato no ataque definido; reproduza o áudio através do evento original. Para movimentos seguidos, escolha durações que não conflitem ou componha uma sequência de poses específica. O golpe é uma aproximação estilizada, não um simulador de dinâmica.

## Aplicação automática na produção

1. Classifique a função de cada movimento no roteiro. Use o preset em vez de decidir curvas caso a caso.
2. O renderer consulta motionAt ou impactAt no tempo absoluto; a lógica não precisa conhecer FPS, sistema de desenho, 2D ou 3D.
3. Elementos que representam tempo não podem receber curvas não lineares. Efeitos decorativos independentes podem acompanhar a música sem mudar marcações temporais.
4. Deixe espaço para exceções (cortes secos e movimentos abruptos intencionais). Revise a amostra e o vídeo. Use a informação do projeto e do histórico de avaliações para definir o que parece natural.
5. Não substitua uma variante visual existente sem teste e aprovação. Onde o renderer já usa sua própria interpolação, adapte os mesmos princípios e valide a sincronização.

## Antecipação, rearticulação e movimentos secundários

- Se o aluno precisa tocar junto, mostre pistas do que vem depois: barras de notas caindo ou o marcador de antecipação aprovado no violão. O movimento informativo mantém o relógio original.
- A repetição da mesma nota precisa indicar um novo ataque visual. O brilho recua brevemente antes do ataque quando não há pausa suficiente (até 65 ms, reduzido conforme o intervalo); no ataque, retorna ao valor integral e recebe um pulso. Para intervalos entre ataques menores que 160 ms, o efeito usa apenas pulso, sem inventar desligamento. Esses valores são escolhas iniciais de renderização, não uma regra musical.
- A lógica está em `componentes/instrumentos/teclado/index.js` e já é acessível em notas-caindo e rolagem-por-mao. `articulation` contém `midi`, `attackTime`, `repeated`, `intensity` e `pulse`. Multiplique o brilho por `intensity` e aplique um realce proporcional a `pulse` sem mudar as barras, o áudio, as cores de mão ou `active`. O Canvas da demo já aplica os valores; outros renderizadores precisam dessa adaptação. Verifique o efeito no FPS final: ataques mais rápidos que a resolução temporal do vídeo não podem ser mostrados individualmente.
- Use movimentos secundários quando houver função perceptiva ou didática, não como ornamentação obrigatória. Preserve o marcador de violão aprovado sem acrescentar vibração das cordas por padrão. Não altere variantes aprovadas de outros instrumentos.

## Validação
Na raiz: `node exemplos/movimentos.js` para comparar amostras e `npm test` para verificar extremos, curvas, presets, precisão musical, golpe e compatibilidade com as transições anteriores. Sem dependências adicionais. Isto não constitui teste de renderização com ferramentas externas.
