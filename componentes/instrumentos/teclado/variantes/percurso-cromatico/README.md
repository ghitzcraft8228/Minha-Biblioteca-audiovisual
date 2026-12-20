# Percurso cromático · v0.1.0 experimental

Gera uma sequência de posições ilustrativas, independente da renderização e do áudio. Depende apenas de noteInfo do teclado 0.2.0. Sem assets externos.

Use chromaticPath(root, distance, t, {start, step}). A origem MIDI vale zero na contagem. A distância inteira em semitons pode ser positiva ou negativa e o percurso precisa caber entre MIDI 0 e 127. Tempo absoluto local t, início e duração de cada passo em segundos. Padrão de 0,3 s por passo. Cada ponto possui visible, terminal, when, index e os campos de noteInfo. Após a chegada, a sequência permanece visível até a troca de cena. Use como indicador sobre o teclado, sem acionar teclas ou notas intermediárias.

Execute node componentes/instrumentos/teclado/variantes/percurso-cromatico/exemplo.js e npm test na raiz. Testes de limites, contagem, mudança de oitava, tempo e direção. Aguardando avaliação visual.
