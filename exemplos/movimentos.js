import {motionAt,impactAt,resolveMotionCurve} from '../componentes/motion-graphics/index.js';

const names=['falling-notes','title-in','title-out','camera','fall'];
const times=[0,.25,.5,.75,1];
console.table(names.map(preset=>({
  preset, curva:resolveMotionCurve(preset),
  ...Object.fromEntries(times.map(t=>[t+'s', Math.round(100*motionAt(t,{preset,duration:1,from:0,to:1}))+'%']))
})));
const parameters={impactTime:1,approachDuration:.25,recoveryDuration:.25,rest:45,contact:0};
console.table([.75,.875,1,1.125,1.25].map(t=>({tempo:t,angulo:impactAt(t,parameters)})));
