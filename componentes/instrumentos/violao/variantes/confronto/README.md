# Comparação de baixarias • 0.1.0

Variante experimental para violão. O painel de comparação usa recortes cumulativos da tablatura durante os intervalos entre execuções. O mapa de prática mostra apenas acordes e pulso. Sem som próprio, ambos recebem a posição do relógio externo da aula.

## Exemplo e teste

Execute `python -m confronto.teste --png` na pasta de variantes com Python 3.12, NumPy, Pillow e a variante conexoes 0.1.0 ao lado de confronto. Coloque Inter_400Regular.ttf e Inter_700Bold.ttf em public ou configure FONTE_NORMAL e FONTE_FORTE. O exemplo sintético gera duas imagens locais com desenho original e a paleta do curso.

## Interface e limites

- mini(d, arr, rows, which, focus, step) desenha em ImageDraw, 1920 × 1080. rows recebe uma a três chaves entre simples, mista, escolha, sobe e desce. which seleciona [7], [15] ou [7,15]. focus indexa a versão destacada a partir de zero. step seleciona saída, segundo ataque ou chegada, numerados de zero a dois.
- arr[chave]['attacks'] precisa de um evento por tempo, com role root, chord ou walk e notes contendo string de 1 a 6, fret e nome. Notas simultâneas pertencem ao mesmo evento.
- mapa(d, grid, b) espera 16 compassos de 2/4 com a cifra em key e tempo contínuo b entre 0 inclusive e 32 exclusive. Use None para visão geral. As mudanças são inferidas das cifras adjacentes.
- Os títulos das trocas e o tamanho dos recortes desta versão seguem a adaptação em Dó de Cai, Cai Balão. Para outros arranjos altere os títulos e os índices. A prática independe das soluções. Testar os dois painéis separadamente antes de reutilizar.
