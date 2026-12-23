# Teclado com pulso de ataque • 0.1.0 experimental

Variante Python/Pillow para compor uma faixa RGB de 1280 × 151 sob um piano roll. O teclado mantém as mãos em verde e roxo e ignora a guia. O brilho retorna no novo ataque, inclusive em notas contíguas. Não altera som ou duração.

Execute `python exemplo.py` com Python 3.11+ e Pillow 13. O exemplo testa repetição, sustentação, guia e soltura, e gera uma imagem. Use `frame(notes, t, bounds=(33,72), pulse=.102)` com segundos, intervalo [start, start + duration), midi inteiro e hand igual a left, right ou guide. Use extremos brancos e uma faixa de 2 a 4 oitavas. Notas fora da faixa não aparecem. Se duas mãos compartilham a tecla, prevalece o ataque mais recente. A indicação é visual, sem dedilhado ou áudio.

Geometria e exemplos sintéticos próprios. Sem arquivos de fonte, gravações ou músicas. Defina PIANO_FONT para o caminho de uma fonte TrueType adequada, como Inter Bold (OFL). O padrão usa DejaVu Sans Bold instalada. Verificação local com exemplo e revisão da faixa em vídeo a 24 fps. Sem aprovação para uso padrão.
