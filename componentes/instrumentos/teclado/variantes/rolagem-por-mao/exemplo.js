import {rollByHand} from './index.js'
const events=[
 {midi:48,hand:'left',start:0,duration:.5},
 {midi:48,hand:'left',start:.5,duration:.5},
 {midi:60,hand:'right',start:0,duration:1},
 {midi:72,hand:'guide',start:.5,duration:.25}
]
console.log(rollByHand(events,.5).hits)
