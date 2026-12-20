import test from 'node:test'
import assert from 'node:assert/strict'
import {bassRole,nextChord} from '../componentes/instrumentos/teclado/variantes/funcao-do-baixo/index.js'
test('Sol muda de função',()=>{
 assert.equal(bassRole(43,36),'quinta')
 assert.equal(bassRole(43,43),'fundamental')
 assert.equal(bassRole(38,43),'quinta')
 assert.equal(bassRole(42,36),'')
})
test('antecipar só a troca',()=>{
 const b=['C','C','G7']
 assert.deepEqual([nextChord(b,0,0),nextChord(b,1,2),nextChord(b,2,4),nextChord(b,1,-1)],[null,'G7',null,null])
})
