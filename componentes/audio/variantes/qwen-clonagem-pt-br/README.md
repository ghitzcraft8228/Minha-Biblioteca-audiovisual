# Narração PT-BR — clonagem local com Qwen3-TTS Base (v0.1.0)

**Preferência aprovada para videoaulas narradas: versão expressiva, gerada com ICL (referência + transcrição fiel)**, quando a referência autorizada estiver disponível e o resultado passar pela revisão. Não é uma obrigação para todo vídeo: não gere narração quando ela não for necessária. Vozes genéricas e outras ferramentas continuam disponíveis.

## Configuração
- Qwen3-TTS-12Hz-1.7B-Base (não VoiceDesign); `qwen-tts==0.1.1`, PyTorch/torchaudio 2.6.0 CPU, Python 3.12; parâmetros do teste: CPU, bfloat16, SDPA, 7 threads.
- Prepare ambiente separado com `libseccomp.so.2` em Linux. Instale dependências e baixe previamente apenas os pesos públicos do modelo em diretório local. Consulte [projeto oficial](https://github.com/QwenLM/Qwen3-TTS) e [modelo](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base) para licenças e instruções compatíveis. Verifique a licença antes de uso comercial.
- Processamento local: nenhum crédito de TTS consumido no teste, mas há custo de hardware, energia e tempo. Não use serviços pagos nem envie a gravação a serviços externos sem autorização.
- Preserve a gravação e os derivados (incluindo transcrições, embeddings, áudio gerado e prompts de voz) em armazenamento privado e fora do Git. Não há perfil de voz, áudio pessoal nem credencial neste repositório. Recupere a referência autorizada no contexto de produção ou solicite-a quando indisponível. Não substitua por uma voz parecida fingindo que é a aprovada.

## Produção
1. Escolha um trecho limpo de fala PT-BR (~10 segundos foi suficiente no teste), sem música, sobreposição de vozes ou ruído excessivo. Use apenas voz autorizada.
2. Priorize o resultado da amostra expressiva aprovada: use ICL (referência + transcrição fiel), com texto escrito para fala natural, variações de entonação, pausas intencionais e ênfases de acordo com o sentido. A amostra expressiva usou o mesmo prompt de clonagem ICL da amostra com transcrição; não existe um parâmetro `expressivo` específico nesse fluxo. Ajuste a interpretação por texto, referência e iteração auditiva, sem exagerar ou inserir emoção onde não cabe. X-vector (referência sem transcrição) permanece como alternativa, somente quando necessário.
3. Gere a fala a partir de texto dividido em trechos de sentido completos; use pontuação, pausas e escolha de referência para orientar a interpretação. Não suponha controle garantido de emoção. Confira a pronúncia PT-BR, naturalidade, ritmo, ausência de cortes, ruído e clipping. Regere somente trechos problemáticos. A amostra mais longa apresentou possível imprecisão de pronúncia; não dispense a escuta.
4. Una os trechos, finalize a gravação e marque os tempos reais da fala (por exemplo com Whisper ou marcação manual). A animação deve seguir a voz final, não o contrário. Preserve tempo para compreensão.

## Execução
Verifique o bloqueio de operações de rede antes de usar qualquer referência:
```bash
python gerar.py --check-offline
```
Exemplo com caminhos locais privados e arquivos UTF-8:
```bash
python gerar.py --modelo /local/modelos/qwen-base \
  --referencia /privado/referencia.wav --transcricao /privado/referencia.txt \
  --texto /privado/narracao.txt --saida /privado/trecho.wav --modo icl
```
Para x-vector, use `--modo xvector` e omita a transcrição. Ajuste `--threads`, `--max-tokens` ou `--dtype float32` se necessário; float32 pode exigir mais memória. O script ativa modo offline e bloqueia criação de sockets e chamadas de conexão/transmissão antes de carregar a voz; não compartilhe descritores de conexão com o processo. Se o bloqueio não funcionar, pare. Não use como substituto de uma sandbox completa.

O motor e os dois modos foram testados gerando áudio em 19/12/2026. O wrapper reutilizável teve sua sintaxe e o bloqueio de criação de sockets verificados; execute um trecho curto antes de produção completa.

## Piano
No curso de piano, use exclusivamente Qwen3-TTS-12Hz-1.7B-Base local em ICL com a referência expressiva autorizada e transcrição fiel. Se indisponível ou reprovado na revisão, informe a pendência e preserve a montagem. Não use outra voz, nem provisoriamente.

## Alternativas para outros cursos
Se a clonagem não estiver disponível ou não passar na revisão: Chatterbox PT-BR local ou outra voz previamente validada; ElevenLabs quando houver acesso, autorização e saldo sem custo adicional (não consumir créditos pagos sem aprovação). Se a identidade da voz for importante, não troque silenciosamente.
