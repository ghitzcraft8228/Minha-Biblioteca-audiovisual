# Anime.js — transformação e desenho progressivo (0.1.0)

Status: aprovado para reutilização de ambos os comportamentos no laboratório de 2026-12-29. O preset da transformação foi ajustado conforme a avaliação. A aprovação não se estende a novos desenhos ou outras técnicas.

Abra `demo.html` localmente em navegador. Inclui Anime.js 4.2.2 (bundle UMD, MIT, aviso integral incorporado), sem dependência de rede, e SVGs originais do laboratório. A referência visual MyTutoring é inspiração, não fonte de código ou assets.

## Parâmetros
- Transformação: `svg.morphTo`, figura de origem e destino, cor, duração visual de 2200 ms, curva `outExpo` (rápida no início) e velocidade padrão 1,5×; controles permitem comparação.
- Desenho progressivo: `svg.createDrawable`, desenho 0–100% de caminhos sequenciais, revelação dos nós após a ligação; velocidade 1× e curva `inOutQuad` na demonstração.
- A timeline da demonstração usa milissegundos; ao integrar ao contrato do projeto, converta segundos para ms na fronteira e use seek determinístico. Os presets não alteram duração de locução, BPM ou ataques musicais. A direção de arte e os tempos devem ser ajustados à cena.

## Verificação
Chromium: duas cenas, presets iniciais, alteração dos atributos SVG ao mover a barra temporal, reinício e reprodução; nenhum erro JavaScript. Sem exportação de vídeo ou geração externa.

As outras três cenas do laboratório não estão incluídas nesta variante. Não reutilizar a demonstração rejeitada de trajetória; cenários e personagens precisam de revisão separada.
