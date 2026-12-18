# Motion graphics — lógica v0.3.0

Progresso, interpolação e suavização de movimento, com seleção de curva por função do elemento.

- `progress(t,start,duration)`, `interpolate(a,b,p)` e `easeInOut(p)` preservam o comportamento anterior.
- `linear(p)`, `easeIn(p)`, `easeOut(p)`, `curves` e `easedProgress(p,curve,strength)` oferecem curvas normalizadas.
- `motionPresets` e `resolveMotionCurve(preset,override)` selecionam curvas por função; elementos temporais não aceitam curvas não lineares.
- `motionAt(t,options)` calcula uma posição, escala, opacidade ou ângulo a partir de tempo, duração, extremos e preset.
- `impactAt(t,options)` anima um golpe simples preservando o instante de contato.
- `staggerAt(t,options)` escalona elementos visuais sem alterar o relógio musical.
- `enterHoldExitAt(t,options)` combina entrada, repouso visual e saída ajustáveis.

Consulte [as regras e os exemplos](../../docs/movimentos.md).
Execute `node exemplos/movimentos.js` e `npm test` na raiz.

Status: lógica testada, sem variante visual imposta nem integração automática com todos os renderizadores. Implementação local sem dependências adicionais nem assets externos.
