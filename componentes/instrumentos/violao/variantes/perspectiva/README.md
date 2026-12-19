# Violão em perspectiva com tablatura • 0.1.0

Variante experimental horizontal. Exibe um braço acústico com iluminação e perspectiva calculadas no Blender, tablatura de seis linhas, cifra, número do compasso e dois pulsos. O contorno indica uma posição futura. A bolinha branca antecipa o próximo ataque e o marcador cheio indica a nota em execução. Usa o salto e a paleta da variante irmã conexoes 0.1.0, derivados de arpejos 0.1.0. Mantém essas variantes intactas.

## Reprodução

Execute no diretório que contém as pastas perspectiva e conexoes. Ambiente testado com Blender 4.3, Python 3.12, Pillow e NumPy. Use FONTE_FORTE e FONTE_NORMAL para apontar arquivos TTF. O padrão procura em public/Inter_700Bold.ttf e public/Inter_400Regular.ttf.

```bash
blender -b -t 7 -P perspectiva/modelo.py
python -m perspectiva.teste
python -m perspectiva.exemplo
```

A modelagem é procedural, com escala de 65 cm, trastes de temperamento igual e seis cordas. A câmera gera braco.png, inteiro.png e pontos.json por projeção 3D. O painel compõe marcadores 2D sobre a vista fixa. Mantenha as três saídas locais e regenere após mudar o modelo ou a câmera. Não há arquivos de voz, dependência de serviço pago ou imagens externas.

## Configuração

Veja exemplo.py. Um quadro tem 1920 × 1080. Cada página tem dois compassos 2/4 completos. Use de zero a cinco casas e afinação padrão. O instante b em semínimas é o tempo local em segundos multiplicado por BPM e dividido por 60. A grade usa bar e key por compasso. Forneça os ataques contínuos em ordem, sem sobreposição entre grupos, com beat, d, role, bar, key e notes. Cada nota usa string, fret e nome. Agrupe as notas simultâneas. Valide as alturas com o núcleo de violão na preparação musical. O painel não gera áudio. O exemplo demonstra os tempos 1, 2 e a metade do 2. A versão atual não trata compassos incompletos, pausas escritas ou mudanças de métrica.
