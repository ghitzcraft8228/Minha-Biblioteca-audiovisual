import {motionAt,impactAt,resolveMotionCurve,staggerAt,enterHoldExitAt} from '../componentes/motion-graphics/index.js';

const names=['falling-notes','title-in','title-out','camera','fall'];
const times=[0,.25,.5,.75,1];
console.table(names.map(preset=>({
  preset, curva:resolveMotionCurve(preset),
  ...Object.fromEntries(times.map(t=>[t+'s', Math.round(100*motionAt(t,{preset,duration:1,from:0,to:1}))+'%']))
})));
const parameters={impactTime:1,approachDuration:.25,recoveryDuration:.25,rest:45,contact:0};
console.table([.75,.875,1,1.125,1.25].map(t=>({tempo:t,angulo:impactAt(t,parameters)})));

const sampleTimes=[0,.25,.5,.75,1,2,3,3.5];
console.table(sampleTimes.map(t=>({
  tempo:t,
  ...Object.fromEntries([0,1,2].map(index=>['entrada '+(index+1),Math.round(100*staggerAt(t,{index,interval:.23,duration:.5,from:0,to:1}))+'%'])),
  hold:Math.round(100*enterHoldExitAt(t,{enterDuration:.5,holdDuration:2.5,exitDuration:.5,from:0,to:1}))+'%'
})));
