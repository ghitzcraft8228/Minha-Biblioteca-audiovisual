# Direção de arte · 0.1.0

Lógica auxiliar e perfil de exemplo; nenhuma variante estética imposta. Consulte [os princípios aprovados](../../docs/direcao-de-arte.md).

- `perfil-piano.json` é um exemplo ajustável, com associações semânticas de mãos já aprovadas; os demais valores não representam aprovação visual.
- `contrastRatio(a,b)` calcula a razão de luminâncias para cores RGB sólidas de seis dígitos.
- `checkTextContrast(pairs,{target})` verifica pares explícitos de texto e fundo (alvo inicial 4,5:1, ajustável).
- `compareSemanticColors(reference,scene)` informa alterações involuntárias de papéis compartilhados entre cenas. Papéis ausentes são permitidos.
- `npm test` verifica cálculos e o perfil. A revisão visual continua obrigatória.

As demonstrações HTML em exemplos/direcao-de-arte são ilustrações e não modelos de instrumento. Sem dependências ou recursos externos; código e esquemas originais. Os presets não alteram notas, ataques, sincronização ou aparência das variantes aprovadas.
