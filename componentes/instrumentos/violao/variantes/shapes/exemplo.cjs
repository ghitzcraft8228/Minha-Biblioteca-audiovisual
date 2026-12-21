const {createSVGWindow}=require('svgdom')
const svguitar=require('svguitar')
const desenharShape=require('./diagrama.js')
const win=createSVGWindow()
svguitar.registerWindow(win,win.document)
const el=win.document.createElement('div')
win.document.documentElement.appendChild(el)
const exemplos=[
  {beat:0, cifra:'Am7', casas:[null,0,2,0,1,0]},
  {beat:1, cifra:'D7', casas:[null,0,0,2,1,2]},
  {beat:2, cifra:'F', casas:[1,3,3,2,1,1], pestanas:[{fromString:6,toString:1,fret:1}]}
]
if (require.main===module) {
  for (const e of exemplos) {
    const svg=desenharShape(el,e.casas,e.pestanas)
    require('node:fs').writeFileSync(e.cifra+'.svg',svg.outerHTML)
  }
}
module.exports={el,exemplos}
