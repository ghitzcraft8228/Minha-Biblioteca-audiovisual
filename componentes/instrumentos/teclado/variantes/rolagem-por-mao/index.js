import {frame} from '../notas-caindo/index.js'
import {activeEvents,validateEvent} from '../../../../../nucleo/tempo.js'

// Os ataques permanecem no tempo musical; articulation oferece o recuo e o pulso visuais.
export function rollByHand(events,t,{flash=.13,...keyboard}={}){
  if(!Number.isFinite(t)||t<0||!Number.isFinite(flash)||flash<=0) throw new RangeError('Tempo inválido')
  for(const e of events){
    validateEvent(e)
    if(!['left','right','guide'].includes(e.hand)) throw new TypeError('Função desconhecida')
  }
  const played=events.filter(e=>e.hand!=='guide')
  const state=frame(played,t,keyboard)
  const hits=activeEvents(played,t).map(e=>({...e,attack:Math.max(0,1-(t-e.start)/flash)}))
  const guide=activeEvents(events.filter(e=>e.hand==='guide'),t)
  return {...state,hits,guide}
}
