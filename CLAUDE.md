# CLAUDE.md ê¢â¬â aventurasARCKHêvideo

Projeto que produz e publica a sêÂ©rie **MemêÂ³rias de Aventura** (acervo ARCKHê Aventura ê¢â â vêÂ­deo narrado ê¢â â canal
Aventuras ARCKHê). Antes de qualquer episêÂ³dio, ler `PLANO.md` (regras do Nei, pipeline, limites) e `EPISODIOS.md`.

- Conta GitHub: **linnoff88-dev** (autor `linnoff88-dev <linnoff88-dev@gmail.com>`).
- EpisêÂ³dios (fotos, voz, render) ficam em `~/projetos/output/memorias-aventura-<slug>/`; aqui sêÂ³ a gestêÂ£o e o motor.
  `~/projetos/output/memorias-aventura-fila` êÂ© um link para esta pasta (caminhos antigos dos planos).
- Publicar = `yt-pubx --canal aventuras` (nunca lives*). E-mail = Resend (autorizado para assinantes e nêÂ£o assinantes).
- Nunca commitar `privado/`, `subs.json`, `estado.json`, `fila.json`, `email_*.txt` (exceto o modelo).
- Ao terminar um episêÂ³dio: atualizar `EPISODIOS.md`, `privado/candidatos.json`, `montar_descricoes.py` e commitar.

- **Runtime contêÂ­nuo (12/10/2026, pedido do Nei: "um runtime rodando sem parar"):** `aventuras-produz.service`
  (`produz_loop.sh`: `escolhe.py` reserva a matêÂ©ria ê¢â â `claude -p` segue o PRODUZIR.md ê¢â â `verifica_ep.py` ê¢â â fila) e
  `aventuras-fila.service` (`fila_publicar.sh` + `espera_slot.py`: 8 por dia, 6 êÂ s 20 h). Os dois sêÂ£o units de arquivo
  em `~/.config/systemd/user`, `Restart=always`, ligados no boot. Produz sêÂ³ enquanto a fila tiver < 16; episêÂ³dio novo
  mora em `/mnt/hd8t/memorias-aventura/` com link em `output/`. Log: `privado/produz.log`, `privado/tarefas/<slug>.log`.

## Self-learning

When I correct you, or you catch yourself making a mistake: before continuing, add the lesson as a one-line rule under ## Lessons, so it never happens again.

## Lessons
- Erro em qualquer etapa automêÂ¡tica (fila, render, publicaêÂ§êÂ£o) NUNCA para calado: pede ajuda no **bot v3** (`~/projetos/wifi/scripts/avisa-v3.sh`) de forma clara (episêÂ³dio, erro, o que falta) e insiste atêÂ© destravar; conteêÂºdo da sêÂ©rie continua no ARCKHêytbot. Em 11/10 a fila ficou 18 h parada sêÂ³ com uma linha no log. (12/10/2026)
- Mensagens da sêÂ©rie (vêÂ­deo pronto, aviso de publicaêÂ§êÂ£o) vêÂ£o para o **ARCKHêytbot** (`motor/enviar_bot.py`, token TELEGRAM_NOTIFY_BOT_TOKEN em yt-pub-livesx-master/config/.env), NUNCA para o bot v3. Regra do Nei em 11/10/2026: os episêÂ³dios 15 a 20 tinham ido ao v3. (11/10/2026)

- Voz `nei` lêÂª ano em algarismo errado: na fala, ano e nêÂºmero sempre por extenso; conferir pelo Whisper (que devolve dêÂ­gitos: `Wd(b,'12')`, nêÂ£o 'doze'). (10/10/2026)
- Fotos do acervo: as grandes (533x400) estêÂ£o em `albuns/<id>/al1/`; a raiz do êÂ¡lbum sêÂ³ tem miniaturas de 150 px; apagar o `Album.txt` de `al1/`. (10/10/2026)
- Whisper parte milhar em dois tokens ("4", ".800"): êÂ¢ncora êÂ© `Wd(b,'4')`, nêÂ£o '4800'. Antes de renderizar, rodar `python3 -c "import filme;filme.blocos()"`: êÂ¢ncora errada dêÂ¡ SystemExit dentro do Pool e o render trava sem erro (#7, 10/10/2026).
- `conta=(v0, v1, ê¢â¬Â¦)` do render_v4 contava errado com v0 > 0 ("27.300 METROS"); fêÂ³rmula corrigida no motor em 10/10. (10/10/2026)
- êâncora `Wd` tem que ser a palavra como o Whisper escreveu, nêÂ£o a do roteiro: "camioneta" virou "caminhoneta", "CTG" virou "setegui"/"etag"; conferir em palavras.json antes de escolher a êÂ¢ncora (#8, 10/10/2026).
- Letreiro de centro cobria a foto: desde 10/10 o padrêÂ£o (`pos=c`) fica no topo; e-mail vai a TODAS as pessoas da matêÂ©ria (menos o Nei). (10/10/2026)
- Voz `nei` erra nomes: "Eliandra", "Ilha das Couves", "Blue" (blu-e), "El Tatio", "San Antonio de los Cobres": deixar sêÂ³ no letreiro. (10/10/2026)
- Canal novo do YouTube nêÂ£o verificado: sem capa, sem link externo clicêÂ¡vel e teto diêÂ¡rio baixo; publicar com `--sem-thumb`. (10/10/2026)
- Remaster Codex inventa: trocou "BOULDER" por "BOLICHE" num adesivo e virou agarras sujas de magnêÂ©sio em pelêÂºcia (duas vezes). Olhar TODO remaster em folha antes do render; texto/objeto mudado = refazer uma vez, senêÂ£o usar o original como cêÂ³pia em papel (#10, 10/10/2026).
- O êÂ¡lbum dado pode ser sêÂ³ UM capêÂ­tulo do evento: ler `Album.txt` (IdEv) e os êÂ¡lbuns vizinhos antes de classificar. No #9 o 0039336 era "11Ushuaia" (zero AntêÂ¡rtida); as fotos da viagem estavam em 0039337ê¢â¬â0039350. Fotos extras entram em fotos-all com prefixo que ordena DEPOIS (`zz_`), senêÂ£o os êÂ­ndices mudam. (#9, 10/10/2026)
- As <img> da pêÂ¡gina B2 da matêÂ©ria podem incluir a faixa "ediêÂ§êÂµes anteriores" (fotos de outras matêÂ©rias/anos): no #16 (84780) as 7 fotos eram do 4êÂº ao 9êÂº Moto Lagoa; o letreiro sobre cada uma diz a ediêÂ§êÂ£o e a narraêÂ§êÂ£o nêÂ£o atribui a foto ao ano da matêÂ©ria. (11/10/2026)
