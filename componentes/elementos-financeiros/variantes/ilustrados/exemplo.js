import { ids, iconeSvg } from './index.js';
import { mkdirSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
const out = new URL('./assets/', import.meta.url);
mkdirSync(out,{recursive:true});
for(const id of ids)writeFileSync(new URL(id+'.svg',out),iconeSvg(id,id==='pote-reserva'?{quantidade:4}:{}));
console.log('SVGs exportados em '+fileURLToPath(out));
