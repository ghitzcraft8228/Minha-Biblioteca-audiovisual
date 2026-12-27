# Teclado creme e prática em voltas • 0.1.0

Variante experimental para piano. Extrai o teclado, os marcadores e a retirada de guias usados na aula. Gera quadros em Pillow, sem modelo de voz ou repertório. Use Python 3.12, Pillow e as fontes DM Sans, Fraunces e Caveat (Google Fonts, OFL), que devem estar instaladas nas subpastas indicadas pelo mapa F em teclado.py. PIANO_FONTS define a pasta raiz. Formas desenhadas por código. Nenhuma mídia incorporada.

Rode `python exemplo.py` para testar e gerar um PNG estático. A função quadro recebe título, listas de números MIDI por mão, tempo em batidas desde zero e legenda. Teclas brancas de C2 a A4. Rejeita tecla compartilhada. Contexto de desenho global, usar um processo por renderização.

O exemplo define uma configuração de quatro voltas. Cada pista de seq recebe eventos (início em tempos, duração, altura, intensidade). Ordem das pistas 0 esquerda, 1 direita, 2 guia. n indica compassos em 4/4. events devolve início e fim em batidas, altura, pista, intensidade e sinalizador de reprodução. lanes escolhe pistas audíveis e modo visual conforme a volta. No modo free, o integrador mantém apenas o apoio harmônico. Os contornos distinguem notas a completar. O relógio, a síntese e a validação das durações são responsabilidade da composição.
