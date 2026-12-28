/** Desenhos originais do catálogo financeiro aprovado. Sem dependências externas. */
export const ids = Object.freeze(['carteira','nota','banco','banco-falencia','moeda','pilha-moedas','pote-vazio','pote-reserva','edificio']);
export const paleta = Object.freeze({contorno:'#153A3A', verde:'#277B6B', menta:'#8AD7BB', ouro:'#F3B548', branco:'#FFFDF6', papel:'#F4ECDB', cinza:'#667F7A', vidro:'#DBEFE7', alerta:'#952F30'});
const titles = ['Carteira','Nota de dinheiro','Banco','Banco em falência','Moeda','Pilha de moedas','Pote vazio','Pote de reserva','Edifício'];
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&apos;'}[c]));
const color = v => { if (!/^#[\da-fA-F]{6}$/.test(v)) throw new TypeError('Use cores #RRGGBB'); return v; };
const count = (v,max) => { if (!Number.isInteger(v)||v<0||v>max) throw new RangeError('Quantidade fora do intervalo'); return v; };
export function iconeSvg(id,{valor='100',simbolo='$',quantidade=id==='pote-reserva'?4:6,cores={}}={}) {
  if (!ids.includes(id)) throw new RangeError('Ícone desconhecido: '+id);
  const p={...paleta,...cores};
  Object.values(p).forEach(color);
  if (String(valor).length>12 || String(simbolo).length>3) throw new RangeError('Valor ou símbolo muito longo');
  count(quantidade,12);
  const s=[];
  const rect=(x,y,w,h,f,stroke='none',r=0,sw=1)=>s.push(`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" stroke="${stroke}" stroke-width="${sw}"/>`);
  const ell=(x,y,w,h,f,stroke='none',sw=1)=>s.push(`<ellipse cx="${x+w/2}" cy="${y+h/2}" rx="${w/2}" ry="${h/2}" fill="${f}" stroke="${stroke}" stroke-width="${sw}"/>`);
  const poly=(points,f,stroke='none',sw=1)=>s.push(`<polygon points="${points.map(v=>v.join(',')).join(' ')}" fill="${f}" stroke="${stroke}" stroke-width="${sw}"/>`);
  const line=(x1,y1,x2,y2,stroke=p.contorno,sw=2)=>s.push(`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${stroke}" stroke-width="${sw}" stroke-linecap="round"/>`);
  const text=(x,y,v,n)=>s.push(`<text x="${x}" y="${y+n*.34}" text-anchor="middle" font-family="DM Sans,Arial,sans-serif" font-weight="700" font-size="${n}" fill="${p.contorno}">${esc(v)}</text>`);
  const group=(name,fn)=>{s.push(`<g data-parte="${name}">`);fn();s.push('</g>');};
  const coin=(x,y,r)=>{ell(x-r,y-r,2*r,2*r,p.ouro,p.contorno,1.4);ell(x-r+4,y-r+4,2*r-8,2*r-8,p.ouro,p.contorno,.8);text(x,y,simbolo,Math.min(r*1.1,r*2/Math.max(1,String(simbolo).length)));};
  const bill=(x,y,w,h)=>{rect(x+3,y+3,w,h,p.cinza,'none',4);rect(x,y,w,h,p.menta,p.contorno,5,1.1);rect(x+5,y+5,w-10,h-10,p.menta,p.contorno,3,.6);ell(x+w*.42,y+h*.2,h*.6,h*.6,p.branco);text(x+w/2,y+h*.49,valor,Math.min(h*.42,(w-15)/(Math.max(1,String(valor).length)*.66)));line(x+9,y+10,x+18,y+10,p.contorno,1);line(x+w-18,y+h-10,x+w-9,y+h-10,p.contorno,1);};
  const stack=(x,y,n,k)=>{for(let j=0;j<n;j++){let a=y-j*6*k;group('moeda-'+(j+1),()=>{rect(x-19*k,a,38*k,5*k,p.ouro,p.contorno,2,1);ell(x-19*k,a-3*k,38*k,7*k,p.ouro,p.contorno,1);});}};
  switch(id){
    case 'carteira':
      group('fundo',()=>rect(-42,-23,84,49,p.verde,p.contorno,8));
      group('nota',()=>bill(-29,-39,65,29));
      group('frente',()=>{rect(-43,-19,86,50,p.verde,p.contorno,7);rect(13,-5,32,19,p.ouro,p.contorno,5);ell(20,1,7,7,p.contorno);});break;
    case 'nota':group('nota',()=>bill(-49,-23,98,46));break;
    case 'banco':case 'banco-falencia':
      group('banco',()=>{poly([[-42,-16],[0,-45],[42,-16]],p.ouro,p.contorno);rect(-43,-16,86,10,p.verde,p.contorno,2);rect(-41,34,82,9,p.verde,p.contorno,2);rect(-37,26,74,8,p.papel,p.contorno,1);for(const x of [-30,-10,10,30])rect(x-5,-5,10,31,p.branco,p.contorno,1);ell(-8,-32,16,16,p.branco);text(0,-24,simbolo,Math.min(13,18/Math.max(1,String(simbolo).length)));});
      if(id==='banco-falencia')group('rachadura',()=>poly([[-8,-12],[4,0],[-4,8],[12,24],[1,31],[7,22],[-12,11],[-4,1]],p.alerta));break;
    case 'moeda':group('moeda',()=>coin(0,0,23));break;
    case 'pilha-moedas':group('pilha',()=>stack(0,((quantidade-1)*6*1.22)/2,quantidade,1.22));break;
    case 'pote-vazio':case 'pote-reserva':
      group('vidro',()=>{rect(-27,-32,54,68,p.vidro,p.contorno,12,1.5);line(-18,-22,-18,22,p.branco,4);});
      if(id==='pote-reserva'&&quantidade>0){group('saldo',()=>{stack(-1,28,Math.min(quantidade,8),.73);coin(11,6,10);});}
      group('tampa',()=>rect(-30,-37,60,10,p.ouro,p.contorno,3));break;
    case 'edificio':
      group('predio',()=>{rect(-29,-52,58,90,p.verde,p.contorno,5);rect(-35,34,70,8,p.contorno,'none',2);for(const y of [-39,-18,3])for(const x of [-20,3])rect(x,y,16,13,p.ouro,p.contorno,2,.8);rect(-8,20,16,19,p.branco,p.contorno,2);});break;
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="-64 -64 128 128" width="128" height="128" role="img" aria-label="${titles[ids.indexOf(id)]}"><title>${titles[ids.indexOf(id)]}</title>${s.join('')}</svg>\n`;
}
