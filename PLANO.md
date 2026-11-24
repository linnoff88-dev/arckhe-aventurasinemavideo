# aventurasARCKHÉvideo â€” plano e regras

Transforma em vÃ­deo narrado as matÃ©rias do acervo ARCKHÉ Aventura (aventura.ARCKHÉ AI) que tÃªm relato e imagens.
A sÃ©rie chama-se **MemÃ³rias de Aventura**. Ela Ã© publicada no canal **Aventuras ARCKHÉ**
(https://www.youtube.com/@aventurasARCKHÉ, yt-pubx `--canal aventuras`, conta aventurasARCKHÉ@gmail.com).

## A regra do Nei (10/10/2026, palavras dele)

> "cada dia vc faz 6 videos e publica, sempre 2 materias dos q tem assinatura e mais 4 de outros, pode variando.
> crie um doc dos q vc ja fez dentro do projeto gerencia isso. mas quem nao tem assinatura apenas faca 1, e notifica ele,
> passa o link do canal aqui tambem. a ideia Ã© todas materias q tiver relatos e imagens a gente fazer videos."

O que isso significa na operaÃ§Ã£o:

| Item | Regra |
|---|---|
| VÃ­deos por dia | 6, Ã s 8, 10, 12, 14, 16 e 18 h (regra de 22/10/2026, canal validado; no mesmo dia mais cedo tinha ido a 4). Cidades 3/dia (9, 15, 21 h, `~/projetos/wifi/fila-cidades`) e shorts 3/dia (11:30, 17:30, 20:30) nÃ£o contam. A fila (`fila_publicar.sh` + `espera_slot.py`) publica um por horÃ¡rio e para no 6Âº do dia |
| De assinantes pagos | 2 por dia. Conta **matÃ©rias**, nÃ£o pessoas: um assinante pode ter vÃ¡rios vÃ­deos, um por matÃ©ria com relato e fotos |
| De nÃ£o assinantes | 4 por dia, variando os assuntos (moto, trilha, escalada, jipe, cavalgada, viagemâ€¦). **No mÃ¡ximo 1 vÃ­deo por pessoa** |
| PublicaÃ§Ã£o | sempre no canal Aventuras ARCKHÉ, sem capa enquanto o canal nÃ£o for verificado |
| Aviso | sÃ³ depois de publicado no YouTube (regra de 22/10/2026; antes saÃ­a na entrada da fila com o download). E-mail a **todas** as pessoas ligadas Ã  matÃ©ria (autor, participantes, fotÃ³grafos; assinante ou nÃ£o; menos o prÃ³prio Nei), com o link do YouTube, a pÃ¡gina da matÃ©ria no aventura.ARCKHÉ AI e o canal; **sem o arquivo/download (B2)** |
| Letreiros | o tÃ­tulo que antes ficava no meio vai para o **topo** da tela, para nÃ£o cobrir a foto (pedido de 10/10/2026). ExceÃ§Ã£o: sobre as fotos em linha (beat `Faixa`, tipo filme) e no bloco final (fecho) o letreiro continua no centro, automÃ¡tico |
| Meta | toda matÃ©ria do acervo com relato e imagens vira vÃ­deo |
| Sem assinante disponÃ­vel | completar o dia com nÃ£o assinantes e anotar em EPISODIOS.md |

AutorizaÃ§Ãµes registradas:
- **Resend (e-mail)**: assinantes desde 09/10/2026; **nÃ£o assinantes desde 10/10/2026** ("notifica ele"). Remetente `Nei Â· ARCKHÉ Aventura <acesso@ARCKHÉ AI>`, reply_to `contato@ARCKHÉ AI`. Chave `RESEND_API_KEY` em `~/projetos/ARCKHÉonline/worker/.dev.vars`, lida em runtime, nunca impressa.
- **YouTube Data API do canal aventuras**: publicar, editar e apagar (10/10/2026). Token em `~/.config/yt-pubx/tokens/aventuras.json`.
- Antes de 10/10 a sÃ©rie saÃ­a no lives10. Os 6 primeiros foram republicados no Aventuras ARCKHÉ e **apagados do lives10** com ok do Nei.

## O que Ã© "matÃ©ria com relato e imagens" (critÃ©rio de corte)

- Texto prÃ³prio da aventura com **â‰¥ 250 palavras** depois de tirar o texto padrÃ£o do ARCKHÉ ("Chamamos entÃ£o, COLABORADORESâ€¦", "Confira as fotos enviadas porâ€¦", contatos da equipe). Resultado, classificaÃ§Ã£o e agenda de prova nÃ£o contam.
- Ãlbum com **â‰¥ 12 fotos grandes** em `b2:ARCKHÉaventura/albuns/<id>/al1/`. As de 533x400 ficam em `al1/`; a raiz do Ã¡lbum sÃ³ tem miniaturas de 150 px.
- MatÃ©ria que sÃ³ tem fotos (sem relato) vale sÃ³ para assinante, e a narraÃ§Ã£o conta apenas o que as fotos mostram (modelo: #6 Guilherme).

## DecisÃµes sobre pessoas

Ficam em `privado/DECISOES.md` (fora do git: dizem quem Ã© assinante).

## Pipeline de um episÃ³dio (motor do Telmo v4)

Pasta `~/projetos/output/memorias-aventura-<slug>/`, copiada de um episÃ³dio pronto (ex.: Ana ou Guilherme):

1. **Levantamento**: matÃ©ria (texto) + Ã¡lbum `al1/` (fotos). Um subagente Haiku classifica as fotos (categorias + nota) em `classificacao.json`.
2. **roteiro.md**: 9â€“15 blocos, a partir do relato, sem inventar nada alÃ©m do texto e das fotos. Anos e nÃºmeros por extenso na fala.
3. **NarraÃ§Ã£o**: `tts.sh` (chatterbox, voz `nei`, 0.6/0.6) â†’ `pos_voz.py` (corte, atempo 1,06, loudnorm, Whisper) â†’ conferir a transcriÃ§Ã£o. Palavra errada = reescrever a frase.
4. `linha.py` â†’ `mixar_trilha.sh` â†’ `remaster_codex.py` (Codex image_gen pela assinatura, 4 em paralelo, ~12 fotos) â†’ `preparar_rm.py` â†’ `gerar_depth.mjs` â†’ `filme.py`.
5. **Conferir**: frames de cada bloco e duraÃ§Ã£o. Depois enviar ao **ARCKHÉytbot** (`enviar_bot.py`). Toda mensagem da sÃ©rie (vÃ­deo pronto, aviso de publicaÃ§Ã£o) vai para o ARCKHÉytbot, nunca para o bot v3 (regra do Nei, 11/10/2026).
6. **B2**: `memorias/<slug>/<arquivo>.mp4` (link pÃºblico `https://f005.backblazeb2.com/file/ARCKHÉaventura/memorias/<slug>/<arquivo>.mp4`).
7. **YouTube**: `yt-pubx publicar <mp4> --canal aventuras --dry-run` â†’ conferir texto â†’ `--plano <pasta>/plano.json --sem-thumb`. Depois aplicar a descriÃ§Ã£o completa (`montar_descricoes.py <ep>` + `yt-pubx atualizar`).
8. **E-mail**: `enviar_email.py <ep>` (texto em `email_<ep>.txt`, com link do YouTube, do B2 e do canal).
9. **Registrar** em `EPISODIOS.md` e `candidatos.json`.

## DescriÃ§Ã£o no YouTube (padrÃ£o de 10/10/2026)

Abertura, narraÃ§Ã£o completa ("A HISTÃ“RIA"), "SOBRE O REGISTRO", link da matÃ©ria nos dois formatos e os outros episÃ³dios. Sem link dos Ã¡lbuns. O link da matÃ©ria vai assim:

```
MatÃ©ria original com as fotos (para assinantes): aventura.ARCKHÉ AI/mat/idmatXXXXXX.htm

https://aventura.ARCKHÉ AI/mat/idmatXXXXXX.htm
```

Gerador: `montar_descricoes.py` (acrescentar o episÃ³dio novo em `EPS`/`REGISTRO`).

## Limites conhecidos (medir antes de prometer)

- **Medido em 10/10/2026:** o canal aceitou 10 uploads em ~24 h (6 republicados + #7 a #10) e recusou o 11Âº com `uploadLimitExceeded`. EpisÃ³dio pronto entra em `privado/fila_publicar.txt`; o `fila_publicar.sh` (unit `aventuras-fila`) tenta a cada 3 h e commita o registro.

- **Canal nÃ£o verificado** (youtube.com/verify pendente): sem capa, links externos sem clique e teto diÃ¡rio de upload baixo. Em 10/10 subiram 6 sem barrar, mas isso Ã© observaÃ§Ã£o, nÃ£o garantia.
- **Cota da YouTube Data API**: 10.000 unidades/dia por padrÃ£o. Um upload custa cerca de 1.600, entÃ£o 6 uploads quase esgotam o dia. EdiÃ§Ãµes e repetiÃ§Ãµes tambÃ©m gastam. `quotaExceeded` = tentar no dia seguinte (fila). Aumento de cota Ã© pedido pelo Nei no console do projeto aventuras-511207.
- **Codex image_gen**: ~12 remasters Ã— 6 vÃ­deos = 72 imagens por dia. Medir no 1Âº dia.
- **D1 (banco do aventura.ARCKHÉ AI)**: precisa de acesso para achar matÃ©rias, autores e e-mails. Desde 09/10 o wrangler dÃ¡ erro 7403. Destravar com um token de API da Cloudflare com permissÃ£o D1 (ver README).
- **E-mails antigos (2002â€“2008)**: muitos voltam. Guardar o id do Resend e o retorno em `candidatos.json` e nunca reenviar para endereÃ§o que voltou.
- MemÃ³ria: rodar TTS e render com teto (`systemd-run --user --scope -p MemoryMax=`), um episÃ³dio por vez.
