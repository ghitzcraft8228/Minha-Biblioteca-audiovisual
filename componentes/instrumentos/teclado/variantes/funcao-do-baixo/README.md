# Função do baixo • 0.1.0 experimental

Use bassRole(midi, fundamentalMidi) para rotular fundamental e quinta justa em qualquer oitava. Outras notas retornam texto vazio. Exemplo com Sol2, MIDI 43. bassRole(43,36) retorna quinta e bassRole(43,43) retorna fundamental.

nextChord(cifras, indiceDoCompasso, tempo) antecipa a próxima cifra somente no compasso anterior à troca. Índices começam em zero, tempo negativo indica preparação. Pressupõe uma cifra por compasso. Não altera áudio ou eventos.
