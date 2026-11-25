# aventurasARCKHêvideo ê¢â¬â plano e regras

Transforma em vêÂ­deo narrado as matêÂ©rias do acervo ARCKHê Aventura (aventura.ARCKHê AI) que têÂªm relato e imagens.
A sêÂ©rie chama-se **MemêÂ³rias de Aventura**. Ela êÂ© publicada no canal **Aventuras ARCKHê**
(https://www.youtube.com/@aventurasARCKHê, yt-pubx `--canal aventuras`, conta aventurasARCKHê@gmail.com).

## A regra do Nei (10/10/2026, palavras dele)

> "cada dia vc faz 6 videos e publica, sempre 2 materias dos q tem assinatura e mais 4 de outros, pode variando.
> crie um doc dos q vc ja fez dentro do projeto gerencia isso. mas quem nao tem assinatura apenas faca 1, e notifica ele,
> passa o link do canal aqui tambem. a ideia êÂ© todas materias q tiver relatos e imagens a gente fazer videos."

O que isso significa na operaêÂ§êÂ£o:

| Item | Regra |
|---|---|
| VêÂ­deos por dia | 6, êÂ s 8, 10, 12, 14, 16 e 18 h (regra de 22/10/2026, canal validado; no mesmo dia mais cedo tinha ido a 4). Cidades 3/dia (9, 15, 21 h, `~/projetos/wifi/fila-cidades`) e shorts 3/dia (11:30, 17:30, 20:30) nêÂ£o contam. A fila (`fila_publicar.sh` + `espera_slot.py`) publica um por horêÂ¡rio e para no 6êÂº do dia |
| De assinantes pagos | 2 por dia. Conta **matêÂ©rias**, nêÂ£o pessoas: um assinante pode ter vêÂ¡rios vêÂ­deos, um por matêÂ©ria com relato e fotos |
| De nêÂ£o assinantes | 4 por dia, variando os assuntos (moto, trilha, escalada, jipe, cavalgada, viagemê¢â¬Â¦). **No mêÂ¡ximo 1 vêÂ­deo por pessoa** |
| PublicaêÂ§êÂ£o | sempre no canal Aventuras ARCKHê, sem capa enquanto o canal nêÂ£o for verificado |
| Aviso | sêÂ³ depois de publicado no YouTube (regra de 22/10/2026; antes saêÂ­a na entrada da fila com o download). E-mail a **todas** as pessoas ligadas êÂ  matêÂ©ria (autor, participantes, fotêÂ³grafos; assinante ou nêÂ£o; menos o prêÂ³prio Nei), com o link do YouTube, a pêÂ¡gina da matêÂ©ria no aventura.ARCKHê AI e o canal; **sem o arquivo/download (B2)** |
| Letreiros | o têÂ­tulo que antes ficava no meio vai para o **topo** da tela, para nêÂ£o cobrir a foto (pedido de 10/10/2026). ExceêÂ§êÂ£o: sobre as fotos em linha (beat `Faixa`, tipo filme) e no bloco final (fecho) o letreiro continua no centro, automêÂ¡tico |
| Meta | toda matêÂ©ria do acervo com relato e imagens vira vêÂ­deo |
| Sem assinante disponêÂ­vel | completar o dia com nêÂ£o assinantes e anotar em EPISODIOS.md |

AutorizaêÂ§êÂµes registradas:
- **Resend (e-mail)**: assinantes desde 09/10/2026; **nêÂ£o assinantes desde 10/10/2026** ("notifica ele"). Remetente `Nei êÂ· ARCKHê Aventura <acesso@ARCKHê AI>`, reply_to `contato@ARCKHê AI`. Chave `RESEND_API_KEY` em `~/projetos/ARCKHêonline/worker/.dev.vars`, lida em runtime, nunca impressa.
- **YouTube Data API do canal aventuras**: publicar, editar e apagar (10/10/2026). Token em `~/.config/yt-pubx/tokens/aventuras.json`.
- Antes de 10/10 a sêÂ©rie saêÂ­a no lives10. Os 6 primeiros foram republicados no Aventuras ARCKHê e **apagados do lives10** com ok do Nei.

## O que êÂ© "matêÂ©ria com relato e imagens" (critêÂ©rio de corte)

- Texto prêÂ³prio da aventura com **ê¢â°Â¥ 250 palavras** depois de tirar o texto padrêÂ£o do ARCKHê ("Chamamos entêÂ£o, COLABORADORESê¢â¬Â¦", "Confira as fotos enviadas porê¢â¬Â¦", contatos da equipe). Resultado, classificaêÂ§êÂ£o e agenda de prova nêÂ£o contam.
- êÂlbum com **ê¢â°Â¥ 12 fotos grandes** em `b2:ARCKHêaventura/albuns/<id>/al1/`. As de 533x400 ficam em `al1/`; a raiz do êÂ¡lbum sêÂ³ tem miniaturas de 150 px.
- MatêÂ©ria que sêÂ³ tem fotos (sem relato) vale sêÂ³ para assinante, e a narraêÂ§êÂ£o conta apenas o que as fotos mostram (modelo: #6 Guilherme).

## DecisêÂµes sobre pessoas

Ficam em `privado/DECISOES.md` (fora do git: dizem quem êÂ© assinante).

## Pipeline de um episêÂ³dio (motor do Telmo v4)

Pasta `~/projetos/output/memorias-aventura-<slug>/`, copiada de um episêÂ³dio pronto (ex.: Ana ou Guilherme):

1. **Levantamento**: matêÂ©ria (texto) + êÂ¡lbum `al1/` (fotos). Um subagente Haiku classifica as fotos (categorias + nota) em `classificacao.json`.
2. **roteiro.md**: 9ê¢â¬â15 blocos, a partir do relato, sem inventar nada alêÂ©m do texto e das fotos. Anos e nêÂºmeros por extenso na fala.
3. **NarraêÂ§êÂ£o**: `tts.sh` (chatterbox, voz `nei`, 0.6/0.6) ê¢â â `pos_voz.py` (corte, atempo 1,06, loudnorm, Whisper) ê¢â â conferir a transcriêÂ§êÂ£o. Palavra errada = reescrever a frase.
4. `linha.py` ê¢â â `mixar_trilha.sh` ê¢â â `remaster_codex.py` (Codex image_gen pela assinatura, 4 em paralelo, ~12 fotos) ê¢â â `preparar_rm.py` ê¢â â `gerar_depth.mjs` ê¢â â `filme.py`.
5. **Conferir**: frames de cada bloco e duraêÂ§êÂ£o. Depois enviar ao **ARCKHêytbot** (`enviar_bot.py`). Toda mensagem da sêÂ©rie (vêÂ­deo pronto, aviso de publicaêÂ§êÂ£o) vai para o ARCKHêytbot, nunca para o bot v3 (regra do Nei, 11/10/2026).
6. **B2**: `memorias/<slug>/<arquivo>.mp4` (link pêÂºblico `https://f005.backblazeb2.com/file/ARCKHêaventura/memorias/<slug>/<arquivo>.mp4`).
7. **YouTube**: `yt-pubx publicar <mp4> --canal aventuras --dry-run` ê¢â â conferir texto ê¢â â `--plano <pasta>/plano.json --sem-thumb`. Depois aplicar a descriêÂ§êÂ£o completa (`montar_descricoes.py <ep>` + `yt-pubx atualizar`).
8. **E-mail**: `enviar_email.py <ep>` (texto em `email_<ep>.txt`, com link do YouTube, do B2 e do canal).
9. **Registrar** em `EPISODIOS.md` e `candidatos.json`.

## DescriêÂ§êÂ£o no YouTube (padrêÂ£o de 10/10/2026)

Abertura, narraêÂ§êÂ£o completa ("A HISTêâRIA"), "SOBRE O REGISTRO", link da matêÂ©ria nos dois formatos e os outros episêÂ³dios. Sem link dos êÂ¡lbuns. O link da matêÂ©ria vai assim:

```
MatêÂ©ria original com as fotos (para assinantes): aventura.ARCKHê AI/mat/idmatXXXXXX.htm

https://aventura.ARCKHê AI/mat/idmatXXXXXX.htm
```

Gerador: `montar_descricoes.py` (acrescentar o episêÂ³dio novo em `EPS`/`REGISTRO`).

## Limites conhecidos (medir antes de prometer)

- **Medido em 10/10/2026:** o canal aceitou 10 uploads em ~24 h (6 republicados + #7 a #10) e recusou o 11êÂº com `uploadLimitExceeded`. EpisêÂ³dio pronto entra em `privado/fila_publicar.txt`; o `fila_publicar.sh` (unit `aventuras-fila`) tenta a cada 3 h e commita o registro.

- **Canal nêÂ£o verificado** (youtube.com/verify pendente): sem capa, links externos sem clique e teto diêÂ¡rio de upload baixo. Em 10/10 subiram 6 sem barrar, mas isso êÂ© observaêÂ§êÂ£o, nêÂ£o garantia.
- **Cota da YouTube Data API**: 10.000 unidades/dia por padrêÂ£o. Um upload custa cerca de 1.600, entêÂ£o 6 uploads quase esgotam o dia. EdiêÂ§êÂµes e repetiêÂ§êÂµes tambêÂ©m gastam. `quotaExceeded` = tentar no dia seguinte (fila). Aumento de cota êÂ© pedido pelo Nei no console do projeto aventuras-511207.
- **Codex image_gen**: ~12 remasters êâ 6 vêÂ­deos = 72 imagens por dia. Medir no 1êÂº dia.
- **D1 (banco do aventura.ARCKHê AI)**: precisa de acesso para achar matêÂ©rias, autores e e-mails. Desde 09/10 o wrangler dêÂ¡ erro 7403. Destravar com um token de API da Cloudflare com permissêÂ£o D1 (ver README).
- **E-mails antigos (2002ê¢â¬â2008)**: muitos voltam. Guardar o id do Resend e o retorno em `candidatos.json` e nunca reenviar para endereêÂ§o que voltou.
- MemêÂ³ria: rodar TTS e render com teto (`systemd-run --user --scope -p MemoryMax=`), um episêÂ³dio por vez.
