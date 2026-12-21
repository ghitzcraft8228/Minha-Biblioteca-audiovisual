# Fluxo · 0.1.0 · experimental

Violão em perspectiva e tablatura contínua para execução em 2/4. A faixa desliza sob um cursor fixo. A linha do tempo é fornecida pelo chamador. O braço usa o modelo de Vozes 0.1.0, a paleta de Conexões e a antecipação de Arpejos. Mantém as variantes anteriores intactas. Não inclui gravações nem requer serviços externos.

## Reprodução

A partir de componentes/instrumentos/violao/variantes, com Blender 4.3, Python 3.11+, Pillow e NumPy, configure FONTE_FORTE e FONTE_NORMAL com caminhos para Inter Bold e Regular em TTF. Execute:

~~~sh
blender -b -t 7 -P vozes/modelo.py
python -m fluxo.teste
python -m fluxo.exemplo
~~~

O modelo procedural existente gera vozes/braco.png e vozes/pontos.json. O exemplo sintético produz quatro quadros de demonstração, sem áudio. Mantenha as imagens fora do Git.

## Interface

Use imagens RGB de 1920 × 1080. Gere a faixa uma vez com faixa(eventos, cifras). Cada cifra cobre dois tempos. Separe as cifras por | se o segundo pulso tiver outra harmonia. Use uma lista ordenada de ataques, com start em segundos, beat em semínimas desde zero e notes ordenadas por string (1, mais aguda, até 6), fret de 0 a 5 e nome curto. Veja exemplo.py.

A cada quadro, calcule a posição musical com o mapa de andamento. Passe essa posição e o evento em execução a janela. Passe a braco as notas atuais, as próximas e a fração do intervalo entre ataques, de 0 a 1. Use lista vazia no último destino. Os grupos de tamanhos diferentes são expandidos por ordem das cordas e as trajetórias coincidentes se reúnem nas pontas. Marcas verdes indicam cordas 4 a 6, lilás indicam 1 a 3. O contorno antecipa o ataque seguinte. O chamador decide quando limpar o destaque em pausas.

A faixa usa memória proporcional ao número de compassos. Para peças longas, use trechos com margem de leitura à direita e à esquerda. A tablatura exibe ataques, sem grafia de duração ou articulações.
