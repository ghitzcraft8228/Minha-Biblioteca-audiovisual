import { beatsToSeconds } from '../nucleo/tempo.js';
import { keyboardState } from '../componentes/instrumentos/teclado/index.js';
import { drumState } from '../componentes/instrumentos/bateria/index.js';
import { guitarState } from '../componentes/instrumentos/violao/index.js';
import { captionsAt } from '../componentes/legendas/index.js';
import { crossfade } from '../componentes/transicoes/index.js';
const bpm=80, beat=beatsToSeconds(1,bpm);
const notes=[60,64,67].map(midi=>({midi,start:0,duration:beat*2}));
const hits=[{piece:'kick',start:0,duration:.15},{piece:'snare',start:beat,duration:.15}];
const guitar=[{string:5,fret:3,start:0,duration:beat},{string:4,fret:2,start:0,duration:beat}];
const cues=[{text:'Dó maior: Dó, Mi e Sol.',start:0,duration:beat*2}];
for (const t of [0,beat,beat*2]) console.log(JSON.stringify({
  t, bpm, teclado:keyboardState(notes,t), bateria:drumState(hits,t),
  violao:guitarState(guitar,t), legendas:captionsAt(cues,t), transicao:crossfade(t,0,beat*2)
},null,2));
