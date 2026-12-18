# Notas caindo · 0.2.0

Variante experimental do teclado para videoaulas. As barras mostram a próxima entrada e a duração de cada nota. A tecla acende quando a barra alcança o teclado. Verde indica a mão esquerda, roxo a direita e laranja a voz opcional. Sem indicação de dedilhado.

## Prévia

Na raiz da biblioteca, execute `python3 -m http.server 8000 --bind 127.0.0.1` e abra [a demonstração](http://127.0.0.1:8000/componentes/instrumentos/teclado/variantes/notas-caindo/demo.html). Toque em Reproduzir ou arraste o controle. A demo visual é silenciosa. Selecione “Notas repetidas e sustentadas” para comparar reataques regulares, rápidos e a sustentação simultânea de outra tecla. O exemplo alterna acordes sustentados e arpejos em C, G, Am e F a 96 BPM.

## Uso

Importe em um módulo nessa pasta.

```js
import { draw } from './index.js'
import { notes, options } from './exemplo.js'
const ctx = document.querySelector('canvas').getContext('2d')
function renderizar(segundos) {
  draw(ctx, notes, segundos, options)
}
renderizar(3)
```

Em vídeo, passe o tempo local de cada quadro. Em reprodução, use o relógio do áudio. Use as mesmas notas para gerar o som separadamente. Cada evento tem midi, start e duration em segundos (início incluso e fim exclusivo), com hand opcional entre left, right e voice. Em sobreposições na mesma tecla, prevalece a cor do último ataque. A função frame retorna a geometria sem desenhar e acrescenta articulation (midi, attackTime, repeated, intensity, pulse). O campo active permanece inalterado. No desenho Canvas, a tecla perde brevemente saturação/brilho antes de uma repetição sem pausa suficiente e ganha um pulso no ataque; repetições rápidas usam apenas pulsos. Para outros renderizadores, aplique esses valores aos efeitos visuais, não ao tempo das notas. Consulte docs/movimentos.md. A linha de contato fica em 1 e o topo em 0 nas coordenadas verticais das barras.

- low e high delimitam teclas brancas MIDI inclusivas (36 e 71). Ajuste para incluir todas as notas.
- lookAhead define a antecipação em segundos (2,5 por padrão). Reserve esse intervalo antes da primeira entrada.
- beat é o tempo em segundos entre linhas horizontais opcionais. labels controla os nomes nas barras. colors aceita cores hexadecimais de seis dígitos por mão. Para usar só verde, passe `colors: { right: '#51edad' }`.
- Prefira tela horizontal e poucas oitavas no celular. Barras muito curtas podem ocultar o nome.

Canvas 2D com roundRect e módulos ES, sem dependências externas no navegador. Desenho procedural original e fonte do sistema. Nenhuma imagem, gravação ou interface da referência foi incorporada. Revisão em 1600 × 900 a 30 fps e testes de tempo, alcance e acordes com npm test. O comportamento de reataque foi aprovado como requisito; o acabamento visual da atualização ainda aguarda revisão em vídeo real.
