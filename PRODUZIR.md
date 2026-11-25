# Produzir UM episêÂ³dio (instruêÂ§êÂ£o para o agente que faz o vêÂ­deo)

Entrada: `idmat`, `album`, `slug` (ex.: `gilmar-chile-2008`), nêÂºmero do episêÂ³dio `N`.
SaêÂ­da: `~/projetos/output/memorias-aventura-<slug>/<slug>_memorias_v1.mp4` conferido, mais `roteiro.md` e `EPISODIO.json`.
NêÂ£o publica no YouTube, nêÂ£o sobe no B2 e nêÂ£o manda e-mail. Quem faz isso êÂ© o orquestrador (`publicar_episodio.py`).

## Passos

1. **Pasta**: `mkdir ~/projetos/output/memorias-aventura-<slug>` e copie o motor de `~/projetos/aventurasARCKHêvideo/motor/`
   (render_v3.py, render_v4.py, tts.sh, pos_voz.py, linha.py, mixar_trilha.sh, remaster_codex.py, preparar_rm.py,
   gerar_depth.mjs, enviar_bot.py). Use como referêÂªncia o episêÂ³dio pronto `~/projetos/output/memorias-aventura-guilherme/`
   (filme.py, roteiro.md, linha.json) e `~/projetos/output/memorias-aventura-ana/`. Leia o filme.py de um deles antes de escrever o seu.
2. **Texto**: `~/projetos/aventurasARCKHêvideo/privado/textos/<idmat>.txt`. Se a matêÂ©ria tiver "Parte 2ê¢â¬Â¦", junte as partes.
3. **Fotos**: `~/projetos/ARCKHêbk/rclone/rclone copy b2:ARCKHêaventura/albuns/<album>/al1/ fotos-all/` (apague `Album.txt`).
   **Fotos principais = as que aparecem na prêÂ³pria matêÂ©ria** (`<img>` em https://f005.backblazeb2.com/file/ARCKHêaventura/mat/idmatXXXXXX.htm, versêÂ£o grande em `al1/`): use TODAS. Outras fotos do êÂ¡lbum ou de êÂ¡lbuns vizinhos do mesmo evento entram sêÂ³ como enfeite (fundo, mosaico, faixa). Regra do Nei, 10/10/2026.
   Classifique as fotos pela etapa `classificacao` de `auto/ia.yaml` (categorias da histêÂ³ria + nota 1ê¢â¬â3 + "ruim") ê¢â â `classificacao.json`.
   Use o executor do projeto (caminho absoluto): `python3 ~/projetos/aventurasARCKHêvideo/auto/ia_motor.py executar classificacao --pasta "$PWD" --imagem /caminho/foto.jpg --saida classificacao.json`, recebendo o pedido pela entrada padrêÂ£o; repita `--imagem` para lotes pequenos e consolide o JSON. Informe os nomes dos arquivos no pedido. NêÂ£o fixe modelo nem use um subagente Haiku por fora da configuraêÂ§êÂ£o. A remasterizaêÂ§êÂ£o continua Codex assinatura.
4. **roteiro.md**: de 9 a 15 blocos (B01 = gancho com o ganho/emoêÂ§êÂ£o da histêÂ³ria; êÂºltimo bloco = "ê¢â¬Â¦continua guardada no acervo do ARCKHê Aventura").
   Use sêÂ³ fatos do relato e o que as fotos mostram. NêÂ£o invente nome de lugar nem de pessoa.
   Na fala, anos e nêÂºmeros vêÂ£o por extenso ("dois mil e oito", "dez mil quilêÂ´metros"). Frases curtas.
5. **Voz**: `tts.sh` (chatterbox, voz `nei`, 0.6/0.6), depois `pos_voz.py`. Confira a transcriêÂ§êÂ£o do Whisper bloco a bloco.
   Se uma palavra saiu errada ou gaguejada, reescreva a frase e gere de novo sêÂ³ aquele bloco. O Whisper devolve nêÂºmero em dêÂ­gito: use `Wd(b,'12')`.
6. `linha.py` ê¢â â `mixar_trilha.sh` ê¢â â `remaster_codex.py` (~12 fotos mais fortes, Codex pela assinatura) ê¢â â `preparar_rm.py`
   (prefixo do slug) ê¢â â `gerar_depth.mjs` ê¢â â escreva o `filme.py` (beats Pilha/Faixa/Mosaico/Prof, letreiros sincronizados por `Wd`) e renderize.
   Rode TTS e render com teto de memêÂ³ria: `systemd-run --user --scope -p MemoryMax=24G ê¢â¬Â¦`.
7. **Conferir**: extraia 1 quadro por bloco (ffmpeg) e olhe cada um (letreiro legêÂ­vel, foto certa, nada cortado). Confira a duraêÂ§êÂ£o (1ê¢â¬â3 min) e o êÂ¡udio.
8. **EPISODIO.json** na pasta (o orquestrador lêÂª isto):
   `{"n": N, "slug", "idmat", "album", "titulo_curto": "<Nome ê¢â¬â assunto (ano)>", "assunto": "<têÂ­tulo da matêÂ©ria>", "ano": "<ano da publicaêÂ§êÂ£o>",
   "video": "<caminho absoluto do mp4>", "duracao_s", "registro": ["<linha: datas e roteiro da viagem>", "<linha: quem escreveu, quando foi publicado>", "<linha: fotos de quem>"],
   "notificar": [<idf das pessoas a avisar, recebido na tarefa>]}`.
9. Mande ao **ARCKHêytbot** (nunca ao bot v3; regra do Nei, 11/10/2026): `python3 enviar_bot.py <mp4> "MemêÂ³rias de Aventura #N ê¢â¬â <têÂ­tulo>"`.

## Regras

- Comandos que matam processo (`pkill`) sempre numa chamada separada; nunca `pkill -f` com o padrêÂ£o na mesma linha.
- Nada de API paga. Codex e Claude sêÂ³ pela assinatura.
- Se travar em algo por mais de 3 tentativas, pare e relate o que aconteceu, sem inventar resultado.
