export function bassRole(midi,root){
 if(!Number.isInteger(midi)||!Number.isInteger(root))return ''
 const distance=((midi-root)%12+12)%12
 return distance===0?'fundamental':distance===7?'quinta':''
}
export function nextChord(bars,bar,beat){
 const n=bars[bar+1]
 return beat>=0&&n&&n!==bars[bar]?n:null
}
