import {test} from 'node:test'
import assert from 'node:assert/strict'
import {rollByHand as roll} from '../componentes/instrumentos/teclado/variantes/rolagem-por-mao/index.js'
const e=[0,.5].map(start=>({start,duration:.5,midi:48,hand:'left'}))
e.push({start:0,duration:1,midi:60,hand:'right'},{start:0,duration:1,midi:77,hand:'guide'})
test('ataque consecutivo e sustentação',()=>assert.deepEqual(roll(e,.5).hits.map(n=>n.attack),[1,0]))
test('guia separada',()=>{assert.equal(roll(e,.1).guide.length,1);assert.equal(roll(e,.1).active.length,2)})
test('pausa ao final',()=>assert.equal(roll(e,1).hits.length,0))
test('barra toca a tecla no ataque',()=>assert.equal(roll(e,.5).bars[0].bottom,1))
