// Verificações auxiliares de cores sólidas sRGB. Não avaliam tipografia,
// transparência, gradientes, tamanho de tela ou percepção do vídeo final.
function rgb(hex) {
  if (typeof hex !== 'string' || !/^#[0-9a-f]{6}$/i.test(hex))
    throw new TypeError('Use cor hexadecimal RGB de seis dígitos.');
  return [1,3,5].map(i=>parseInt(hex.slice(i,i+2),16)/255);
}
export function relativeLuminance(hex) {
  const [r,g,b]=rgb(hex).map(c=>c<=.04045?c/12.92:((c+.055)/1.055)**2.4);
  return .2126*r+.7152*g+.0722*b;
}
export function contrastRatio(a,b) {
  const x=relativeLuminance(a),y=relativeLuminance(b);
  return (Math.max(x,y)+.05)/(Math.min(x,y)+.05);
}
// Os pares nomeados indicam as cores realmente adjacentes no renderer.
export function checkTextContrast(pairs,{target=4.5}={}) {
  if (!Array.isArray(pairs)||!Number.isFinite(target)||target<1||target>21)
    throw new RangeError('Pares e alvo de contraste inválidos.');
  return pairs.map(({name,foreground,background})=>{
    const ratio=contrastRatio(foreground,background);
    return {name,ratio,target,ok:ratio>=target};
  });
}
// Apenas papéis compartilhados entre cenas são comparados: uma cena pode
// omitir uma mão, uma melodia ou outro papel que não seja necessário.
export function compareSemanticColors(reference,scene) {
  for (const set of [reference,scene]) {
    if (!set || typeof set !== 'object' || Array.isArray(set))
      throw new TypeError('Mapa semântico inválido.');
    Object.values(set).forEach(rgb);
  }
  return Object.entries(reference).filter(([role,color])=>Object.hasOwn(scene,role)&&
    scene[role].toLowerCase()!==color.toLowerCase())
    .map(([role,expected])=>({role,expected,actual:scene[role]}));
}
