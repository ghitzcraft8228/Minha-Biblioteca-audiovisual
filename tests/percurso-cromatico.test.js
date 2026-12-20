import test from 'node:test'
import assert from 'node:assert/strict'
import {chromaticPath as path} from '../componentes/instrumentos/teclado/variantes/percurso-cromatico/index.js'
test('conta intervalos, sem contar a origem',()=>assert.equal(path(36,7,3).at(-1).midi,43))
test('atravessa oitava',()=>assert.equal(path(43,7,3).at(-1).oitava,3))
test('descendente',()=>assert.equal(path(60,-2,1)[1].midi,59))
test('respeita a entrada de cada etapa',()=>assert.equal(path(60,7,.6).filter(n=>n.visible).length,3))
test('impede extrapolar MIDI',()=>assert.throws(()=>path(125,7,3)))
