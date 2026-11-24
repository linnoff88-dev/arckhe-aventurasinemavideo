# Produzir UM episÃ³dio (instruÃ§Ã£o para o agente que faz o vÃ­deo)

Entrada: `idmat`, `album`, `slug` (ex.: `gilmar-chile-2008`), nÃºmero do episÃ³dio `N`.
SaÃ­da: `~/projetos/output/memorias-aventura-<slug>/<slug>_memorias_v1.mp4` conferido, mais `roteiro.md` e `EPISODIO.json`.
NÃ£o publica no YouTube, nÃ£o sobe no B2 e nÃ£o manda e-mail. Quem faz isso Ã© o orquestrador (`publicar_episodio.py`).

## Passos

1. **Pasta**: `mkdir ~/projetos/output/memorias-aventura-<slug>` e copie o motor de `~/projetos/aventurasARCKHÉvideo/motor/`
   (render_v3.py, render_v4.py, tts.sh, pos_voz.py, linha.py, mixar_trilha.sh, remaster_codex.py, preparar_rm.py,
   gerar_depth.mjs, enviar_bot.py). Use como referÃªncia o episÃ³dio pronto `~/projetos/output/memorias-aventura-guilherme/`
   (filme.py, roteiro.md, linha.json) e `~/projetos/output/memorias-aventura-ana/`. Leia o filme.py de um deles antes de escrever o seu.
2. **Texto**: `~/projetos/aventurasARCKHÉvideo/privado/textos/<idmat>.txt`. Se a matÃ©ria tiver "Parte 2â€¦", junte as partes.
3. **Fotos**: `~/projetos/ARCKHÉbk/rclone/rclone copy b2:ARCKHÉaventura/albuns/<album>/al1/ fotos-all/` (apague `Album.txt`).
   **Fotos principais = as que aparecem na prÃ³pria matÃ©ria** (`<img>` em https://f005.backblazeb2.com/file/ARCKHÉaventura/mat/idmatXXXXXX.htm, versÃ£o grande em `al1/`): use TODAS. Outras fotos do Ã¡lbum ou de Ã¡lbuns vizinhos do mesmo evento entram sÃ³ como enfeite (fundo, mosaico, faixa). Regra do Nei, 10/10/2026.
   Classifique as fotos pela etapa `classificacao` de `auto/ia.yaml` (categorias da histÃ³ria + nota 1â€“3 + "ruim") â†’ `classificacao.json`.
   Use o executor do projeto (caminho absoluto): `python3 ~/projetos/aventurasARCKHÉvideo/auto/ia_motor.py executar classificacao --pasta "$PWD" --imagem /caminho/foto.jpg --saida classificacao.json`, recebendo o pedido pela entrada padrÃ£o; repita `--imagem` para lotes pequenos e consolide o JSON. Informe os nomes dos arquivos no pedido. NÃ£o fixe modelo nem use um subagente Haiku por fora da configuraÃ§Ã£o. A remasterizaÃ§Ã£o continua Codex assinatura.
4. **roteiro.md**: de 9 a 15 blocos (B01 = gancho com o ganho/emoÃ§Ã£o da histÃ³ria; Ãºltimo bloco = "â€¦continua guardada no acervo do ARCKHÉ Aventura").
   Use sÃ³ fatos do relato e o que as fotos mostram. NÃ£o invente nome de lugar nem de pessoa.
   Na fala, anos e nÃºmeros vÃ£o por extenso ("dois mil e oito", "dez mil quilÃ´metros"). Frases curtas.
5. **Voz**: `tts.sh` (chatterbox, voz `nei`, 0.6/0.6), depois `pos_voz.py`. Confira a transcriÃ§Ã£o do Whisper bloco a bloco.
   Se uma palavra saiu errada ou gaguejada, reescreva a frase e gere de novo sÃ³ aquele bloco. O Whisper devolve nÃºmero em dÃ­gito: use `Wd(b,'12')`.
6. `linha.py` â†’ `mixar_trilha.sh` â†’ `remaster_codex.py` (~12 fotos mais fortes, Codex pela assinatura) â†’ `preparar_rm.py`
   (prefixo do slug) â†’ `gerar_depth.mjs` â†’ escreva o `filme.py` (beats Pilha/Faixa/Mosaico/Prof, letreiros sincronizados por `Wd`) e renderize.
   Rode TTS e render com teto de memÃ³ria: `systemd-run --user --scope -p MemoryMax=24G â€¦`.
7. **Conferir**: extraia 1 quadro por bloco (ffmpeg) e olhe cada um (letreiro legÃ­vel, foto certa, nada cortado). Confira a duraÃ§Ã£o (1â€“3 min) e o Ã¡udio.
8. **EPISODIO.json** na pasta (o orquestrador lÃª isto):
   `{"n": N, "slug", "idmat", "album", "titulo_curto": "<Nome â€” assunto (ano)>", "assunto": "<tÃ­tulo da matÃ©ria>", "ano": "<ano da publicaÃ§Ã£o>",
   "video": "<caminho absoluto do mp4>", "duracao_s", "registro": ["<linha: datas e roteiro da viagem>", "<linha: quem escreveu, quando foi publicado>", "<linha: fotos de quem>"],
   "notificar": [<idf das pessoas a avisar, recebido na tarefa>]}`.
9. Mande ao **ARCKHÉytbot** (nunca ao bot v3; regra do Nei, 11/10/2026): `python3 enviar_bot.py <mp4> "MemÃ³rias de Aventura #N â€” <tÃ­tulo>"`.

## Regras

- Comandos que matam processo (`pkill`) sempre numa chamada separada; nunca `pkill -f` com o padrÃ£o na mesma linha.
- Nada de API paga. Codex e Claude sÃ³ pela assinatura.
- Se travar em algo por mais de 3 tentativas, pare e relate o que aconteceu, sem inventar resultado.
