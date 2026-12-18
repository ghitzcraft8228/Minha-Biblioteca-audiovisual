# Rolagem por mão · 0.2.0 experimental

Para estudo com notas caindo e uma referência independente. Requer apenas os módulos locais de tempo e notas-caindo 0.2.0. Não inclui áudio, imagens, fonte nem renderizador.

Execute node componentes/instrumentos/teclado/variantes/rolagem-por-mao/exemplo.js e npm test na raiz. A entrada usa segundos, com start inclusivo, duration positiva, midi e hand (left, right ou guide). O parâmetro t é o tempo local. low, high e lookAhead seguem a variante de base. flash controla a duração em segundos do realce de ataque, padrão 0,13.

Use bars para desenhar os retângulos em coordenadas normalizadas, com a linha do teclado em 1. Recorte a faixa entre 0 e 1. Em hits, attack decai de 1 a 0 em cada novo ataque e a tecla permanece ativa até a soltura. guide retorna os eventos da referência sem acender as teclas. Não há simulação de pedal ou inferência de dedilhado. O campo articulation (midi, attackTime, repeated, intensity, pulse) fornece a mesma lógica de reataque de notas-caindo, sem mudar hits, guide ou active. Para repetições, aplique intensity ao brilho da tecla e pulse a um realce no ataque. A guia não participa da articulação. Eventos sobrepostos preservam o estado musical; a aparência continua a cargo do renderizador.

Cobertura de testes para repetição sem intervalo, pausa, guia separada e duração. Revisão visual em teclado horizontal com duas mãos. O requisito de reataque foi aprovado; a aplicação visual em vídeo real ainda aguarda avaliação.
