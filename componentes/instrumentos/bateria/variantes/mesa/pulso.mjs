import {drumState} from '../../index.js';
import {beatsToSeconds} from '../../../../../nucleo/tempo.js';
for(const bpm of [139,90]){
 let events=[]
 for(let bar=0;bar<8;bar++){
 for(let k=0;k<8;k++){
 let beat=bar*4+k/2,start=beatsToSeconds(beat,bpm);
 let add=piece=>events.push({piece,start,beat,duration:.095});
 if(bar==1)continue;
 if(k==0||k==(bpm==139?4:3))add('kick');
 if(bar==0||bar>=3)if(k==2||k==6)add('snare');
 if(bar==0||bar>=4)add('hihat')
 }}
 for(let e of events)if(!drumState(events,e.start).includes(e.piece))throw Error('tempo');
 console.log(JSON.stringify(events))
}
