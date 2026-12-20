import { noteInfo } from '../../index.js'

// Estados de ilustração. Nunca envia note-on ao instrumento.
export function chromaticPath(root, distance, t, {start=0, step=.3}={}) {
  if (![t,start,step].every(Number.isFinite)||start<0||t<0||step<=0)
    throw new RangeError('Tempo inválido')
  if (!Number.isInteger(distance)||distance===0||Math.abs(distance)>127)
    throw new RangeError('Distância inválida')
  const sign=Math.sign(distance)
  return Array.from({length:Math.abs(distance)+1},(_,i)=>{
    const when=start+i*step
    return {...noteInfo(root+i*sign),index:i,when,
      visible:t+1e-9>=when,terminal:i===Math.abs(distance)}
  })
}
