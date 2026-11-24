# CLAUDE.md â€” aventurasARCKHÉvideo

Projeto que produz e publica a sÃ©rie **MemÃ³rias de Aventura** (acervo ARCKHÉ Aventura â†’ vÃ­deo narrado â†’ canal
Aventuras ARCKHÉ). Antes de qualquer episÃ³dio, ler `PLANO.md` (regras do Nei, pipeline, limites) e `EPISODIOS.md`.

- Conta GitHub: **linnoff88-dev** (autor `linnoff88-dev <linnoff88-dev@gmail.com>`).
- EpisÃ³dios (fotos, voz, render) ficam em `~/projetos/output/memorias-aventura-<slug>/`; aqui sÃ³ a gestÃ£o e o motor.
  `~/projetos/output/memorias-aventura-fila` Ã© um link para esta pasta (caminhos antigos dos planos).
- Publicar = `yt-pubx --canal aventuras` (nunca lives*). E-mail = Resend (autorizado para assinantes e nÃ£o assinantes).
- Nunca commitar `privado/`, `subs.json`, `estado.json`, `fila.json`, `email_*.txt` (exceto o modelo).
- Ao terminar um episÃ³dio: atualizar `EPISODIOS.md`, `privado/candidatos.json`, `montar_descricoes.py` e commitar.

- **Runtime contÃ­nuo (12/10/2026, pedido do Nei: "um runtime rodando sem parar"):** `aventuras-produz.service`
  (`produz_loop.sh`: `escolhe.py` reserva a matÃ©ria â†’ `claude -p` segue o PRODUZIR.md â†’ `verifica_ep.py` â†’ fila) e
  `aventuras-fila.service` (`fila_publicar.sh` + `espera_slot.py`: 8 por dia, 6 Ã s 20 h). Os dois sÃ£o units de arquivo
  em `~/.config/systemd/user`, `Restart=always`, ligados no boot. Produz sÃ³ enquanto a fila tiver < 16; episÃ³dio novo
  mora em `/mnt/hd8t/memorias-aventura/` com link em `output/`. Log: `privado/produz.log`, `privado/tarefas/<slug>.log`.

## Self-learning

When I correct you, or you catch yourself making a mistake: before continuing, add the lesson as a one-line rule under ## Lessons, so it never happens again.

## Lessons
- Erro em qualquer etapa automÃ¡tica (fila, render, publicaÃ§Ã£o) NUNCA para calado: pede ajuda no **bot v3** (`~/projetos/wifi/scripts/avisa-v3.sh`) de forma clara (episÃ³dio, erro, o que falta) e insiste atÃ© destravar; conteÃºdo da sÃ©rie continua no ARCKHÉytbot. Em 11/10 a fila ficou 18 h parada sÃ³ com uma linha no log. (12/10/2026)
- Mensagens da sÃ©rie (vÃ­deo pronto, aviso de publicaÃ§Ã£o) vÃ£o para o **ARCKHÉytbot** (`motor/enviar_bot.py`, token TELEGRAM_NOTIFY_BOT_TOKEN em yt-pub-livesx-master/config/.env), NUNCA para o bot v3. Regra do Nei em 11/10/2026: os episÃ³dios 15 a 20 tinham ido ao v3. (11/10/2026)

- Voz `nei` lÃª ano em algarismo errado: na fala, ano e nÃºmero sempre por extenso; conferir pelo Whisper (que devolve dÃ­gitos: `Wd(b,'12')`, nÃ£o 'doze'). (10/10/2026)
- Fotos do acervo: as grandes (533x400) estÃ£o em `albuns/<id>/al1/`; a raiz do Ã¡lbum sÃ³ tem miniaturas de 150 px; apagar o `Album.txt` de `al1/`. (10/10/2026)
- Whisper parte milhar em dois tokens ("4", ".800"): Ã¢ncora Ã© `Wd(b,'4')`, nÃ£o '4800'. Antes de renderizar, rodar `python3 -c "import filme;filme.blocos()"`: Ã¢ncora errada dÃ¡ SystemExit dentro do Pool e o render trava sem erro (#7, 10/10/2026).
- `conta=(v0, v1, â€¦)` do render_v4 contava errado com v0 > 0 ("27.300 METROS"); fÃ³rmula corrigida no motor em 10/10. (10/10/2026)
- Ã‚ncora `Wd` tem que ser a palavra como o Whisper escreveu, nÃ£o a do roteiro: "camioneta" virou "caminhoneta", "CTG" virou "setegui"/"etag"; conferir em palavras.json antes de escolher a Ã¢ncora (#8, 10/10/2026).
- Letreiro de centro cobria a foto: desde 10/10 o padrÃ£o (`pos=c`) fica no topo; e-mail vai a TODAS as pessoas da matÃ©ria (menos o Nei). (10/10/2026)
- Voz `nei` erra nomes: "Eliandra", "Ilha das Couves", "Blue" (blu-e), "El Tatio", "San Antonio de los Cobres": deixar sÃ³ no letreiro. (10/10/2026)
- Canal novo do YouTube nÃ£o verificado: sem capa, sem link externo clicÃ¡vel e teto diÃ¡rio baixo; publicar com `--sem-thumb`. (10/10/2026)
- Remaster Codex inventa: trocou "BOULDER" por "BOLICHE" num adesivo e virou agarras sujas de magnÃ©sio em pelÃºcia (duas vezes). Olhar TODO remaster em folha antes do render; texto/objeto mudado = refazer uma vez, senÃ£o usar o original como cÃ³pia em papel (#10, 10/10/2026).
- O Ã¡lbum dado pode ser sÃ³ UM capÃ­tulo do evento: ler `Album.txt` (IdEv) e os Ã¡lbuns vizinhos antes de classificar. No #9 o 0039336 era "11Ushuaia" (zero AntÃ¡rtida); as fotos da viagem estavam em 0039337â€“0039350. Fotos extras entram em fotos-all com prefixo que ordena DEPOIS (`zz_`), senÃ£o os Ã­ndices mudam. (#9, 10/10/2026)
- As <img> da pÃ¡gina B2 da matÃ©ria podem incluir a faixa "ediÃ§Ãµes anteriores" (fotos de outras matÃ©rias/anos): no #16 (84780) as 7 fotos eram do 4Âº ao 9Âº Moto Lagoa; o letreiro sobre cada uma diz a ediÃ§Ã£o e a narraÃ§Ã£o nÃ£o atribui a foto ao ano da matÃ©ria. (11/10/2026)
