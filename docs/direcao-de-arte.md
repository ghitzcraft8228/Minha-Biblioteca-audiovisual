# Direção de arte — v0.1.0

Padrões de qualidade aprovados para orientar projetos sem exigir um estilo único. A direção visual do projeto e as variantes aprovadas têm prioridade. Não imponha o mesmo fundo, fonte, paleta ou profundidade a todos os gêneros.

## 1. Hierarquia visual
- Identifique o protagonista da cena e ordene as informações auxiliares. Use tamanho, posição, contraste, cor, peso tipográfico e movimento para conduzir o olhar.
- Evite destacar tudo simultaneamente. Por exemplo, numa demonstração de bateria, o instrumento e a execução são prioritários; nome da levada, BPM e contagem são apoio, conforme o objetivo didático.
- Aplique antecipação, stagger e hold quando ajudam a atenção; preserve os tempos musicais (docs/movimentos.md).

## 2. Composição e respiro
- Organize elementos relacionados em grupos, com alinhamentos coerentes, margens de segurança e espaço vazio intencional.
- Não coloque todos os recursos na tela só porque existem. Mostre a informação necessária para a tarefa atual. Uma partitura pode ser protagonista em uma cena de leitura e auxiliar na prática instrumental.
- Confira legibilidade no celular, inclusive em formato horizontal/vertical conforme o destino; não sacrifique o instrumento nem as legendas.

## 3. Paleta e contraste
- Defina uma paleta funcional por projeto: fundo, superfície, texto principal/secundário, destaques e cores semânticas. A mesma função conserva sua cor entre cenas. Reutilize cores aprovadas.
- No piano, preserve as associações aprovadas: verde = esquerda, roxo = direita, laranja = melodia de referência quando separada. Não extrapole essas cores para outros cursos sem justificativa.
- Diferencie informações também por rótulo, posição ou forma, não apenas por cor. Confira contraste no fundo efetivamente renderizado, inclusive durante movimentos.
- Use `contrastRatio` como verificação inicial de pares de cores sólidas, não como substituto da inspeção visual. Para texto pequeno, adote 4,5:1 como alvo inicial interno; ajustes dependem do tamanho, contraste real, tipografia e contexto. Não equivale a certificação de acessibilidade.

## 4. Tipografia
- Defina família e papéis tipográficos coerentes (título, informação principal, apoio, legenda). Varie tamanho e peso por hierarquia, não por decoração. Use poucas famílias e pesos, preservando liberdade de direção artística.
- Priorize clareza de nomes de notas, números, cifras, pausas, legendas e expressões matemáticas; confira leitura no celular e durante o tempo disponível. Evite fontes e símbolos ambíguos.

## 5. Profundidade e acabamento
- Use luz coerente, sombras sutis, sobreposição, superfícies e contraste de planos quando contribuírem para separar elementos. Uma animação 2D pode ter volume sem exigir 3D.
- Evite excesso de brilho, reflexos, sombras e efeitos decorativos que disputem a atenção. Preserve a geometria, a legibilidade e as posições reais dos instrumentos/notas.

## 6. Consistência estética
- Crie um perfil visual ou bíblia por curso/projeto, com paleta semântica, tipografia, tratamento de superfícies, composição, elementos recorrentes e referências aprovadas.
- Compare cenas e aulas adjacentes. Mantenha a identidade visual sem repetir layouts cegamente: os papéis têm consistência, enquanto a composição serve a cada objetivo.
- Registre exceções intencionais e não substitua variantes aprovadas sem nova avaliação.

## Fluxo de aplicação
1. Antes do storyboard: identificar protagonista, informações auxiliares, direção visual e perfil existente no catálogo/histórico.
2. Antes de renderizar: definir o layout por objetivo, selecionar cores e tipografia, checar legibilidade, contrastes e papéis semânticos; reutilizar variantes e lógica já aprovadas.
3. Na amostra: comparar trechos críticos lado a lado, conferir posição e leitura no celular, testar a alternância entre explicação e execução, ajustar intensidade visual.
4. Na entrega: verificar a consistência entre cenas, som e tempo, e mostrar as opções de aprimoramento concretas na revisão. Não declare aprovação estética somente por testes de código.

Consulte o [perfil de exemplo de piano](../componentes/direcao-de-arte/perfil-piano.json), a [demonstração de composição](../exemplos/direcao-de-arte/composicao.html) e a [demonstração de acabamento](../exemplos/direcao-de-arte/acabamento.html). As demonstrações são esquemas didáticos independentes dos modelos reais. Não substituem as variantes de instrumentos aprovadas.

Para decidir quando a imagem deve demonstrar um mecanismo, usar uma metáfora ou revelar informações em etapas, consulte o [repertório de animação aplicada ao ensino](animacao-didatica.md). Escolha técnicas conforme a dificuldade e o benefício didático, sem impor uma sequência a cada cena.
