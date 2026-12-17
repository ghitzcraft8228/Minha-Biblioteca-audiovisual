# Histórico de avaliações

Acrescente um registro por avaliação em historico.json, preservando as anteriores. Para uma correção, acrescente uma nova entrada datada. Use o mesmo curso e identificador de vídeo para localizar as decisões anteriores.

Cada entrada contém data (AAAA-MM-DD), curso, video, revisao, avaliacaoGeral e componentes. Para cada componente inclua id, variante, versao, decisao, ajuste e preferencia. Use null para dados desconhecidos. Decisões possíveis são aprovado, melhorar, reprovado e nao_avaliado. Guarde uma preferência futura somente quando indicada. Reserve o curso geral para decisões explicitamente globais.

“Gostei do vídeo” avalia apenas o conjunto. “Aprovo todos os itens da lista menos a narração, que precisa de ajustes” aprova os demais itens listados e marca a narração como melhorar. Sem resposta, não invente uma avaliação.

Este histórico é público. Registre só o resumo técnico necessário, sem conversas, dados pessoais ou arquivos privados. Valide o JSON e confira o diff antes de publicar.
