// SVGuitar 2.11.1. Casas da sexta para a primeira corda.
const bibliotecaShapes=typeof module !== "undefined" ? require("svguitar") : window.svguitar
function desenharShape(alvo, casas, pestanas = []) {
  if (!Array.isArray(casas) || casas.length !== 6 ||
      casas.some(c => c !== null && (!Number.isInteger(c) || c < 0 || c > 4))) {
    throw new RangeError('Informe seis casas de 0 a 4 ou null.')
  }
  for (const {fromString:a,toString:b,fret:f} of pestanas) {
    if (![a,b,f].every(Number.isInteger) || a > 6 || b < 1 || a <= b ||
        f < 1 || f > 4 || casas.slice(6-a,7-b).some(c=>c===null || c<f)) {
      throw new RangeError('Pestana incompatível com o shape.')
    }
  }
  const fingers = casas.flatMap((f,i) => {
    const s=6-i
    if (pestanas.some(p => p.fret===f && s<=p.fromString && s>=p.toString)) return []
    return [[s, f === null ? 'x' : f]]
  })
  while (alvo.firstChild) alvo.removeChild(alvo.firstChild)
  new bibliotecaShapes.SVGuitarChord(alvo).configure({
    frets:4, strings:6, showFretMarkers:false, showWarnings:false,
    color:'#fff7e7', stringColor:'#b7c4d5', fretColor:'#8191a9',
    fingerColor:'#65efb5', barreChordRadius:1, fingerSize:0.63,
    emptyStringIndicatorSize:0.47, fretSize:0.86, strokeWidth:2.5,
    nutWidth:7, sidePadding:0.10, tunings:[]
  }).chord({fingers,barres:pestanas}).draw()
  return alvo.querySelector('svg')
}
if (typeof module !== 'undefined') module.exports = desenharShape
