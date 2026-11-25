# aventurasARCKHêvideo

[![MemêÂ³rias de Aventura](guia/assets/banner.jpg)](https://linnoff88-dev.github.io/

**ê°Å¸â¡Â§ê°Å¸â¡Â· [PortuguêÂªs](README.md) êÂ· ê°Å¸â¡Âºê°Å¸â¡Â¸ [English](README.en.md) êÂ· ê°Å¸â¡Âªê°Å¸â¡Â¸ [EspaêÂ±ol](README.es.md)**

## O que êÂ©

O **aventurasARCKHêvideo** êÂ© o projeto que produz a sêÂ©rie **MemêÂ³rias de Aventura**. Ele pega matêÂ©rias reais do acervo do ARCKHê Aventura (aventura.ARCKHê AI, de 2001 a 2012), com o relato e as fotos que os prêÂ³prios aventureiros enviaram, e transforma cada uma num filme narrado de um a trêÂªs minutos. Serve para quem viveu aquelas histêÂ³rias e para quem gosta de aventura: os filmes saem de graêÂ§a no canal [Aventuras ARCKHê](https://www.youtube.com/@aventurasARCKHê) no YouTube. Para assistir, basta abrir o canal; o repositêÂ³rio guarda as regras e o motor que monta os filmes.

## ê°Å¸ââ Guia de uso

Guia completo (landing + passo a passo): **https://linnoff88-dev.github.io/

## Como funciona

Transforma os relatos e as fotos do acervo **ARCKHê Aventura** (aventura.ARCKHê AI, 2001ê¢â¬â2012) em
filmes narrados da sêÂ©rie **MemêÂ³rias de Aventura**. Os filmes sêÂ£o publicados no canal
[Aventuras ARCKHê](https://www.youtube.com/@aventurasARCKHê).

Cada episêÂ³dio parte de uma matêÂ©ria real do acervo: o relato vira roteiro, as fotos do êÂ¡lbum sêÂ£o
restauradas e ganham movimento (profundidade 2.5D, pilhas, faixas e mosaicos), e a narraêÂ§êÂ£o usa a
voz do Nei. O autor da histêÂ³ria recebe o vêÂ­deo por e-mail.

- **Regras de produêÂ§êÂ£o** (8 vêÂ­deos por dia, um a cada 2 h, critêÂ©rio de matêÂ©ria, publicaêÂ§êÂ£o e aviso): [PLANO.md](PLANO.md)
- **EpisêÂ³dios jêÂ¡ feitos**: [EPISODIOS.md](EPISODIOS.md)
- **Motor do filme**: [motor/](motor/), com o exemplo completo do episêÂ³dio 6 (`filme_exemplo_guilherme.py`, `roteiro_exemplo_guilherme.md`)

## PeêÂ§as

| Arquivo | O que faz |
|---|---|
| `motor/tts.sh` | narraêÂ§êÂ£o por bloco (chatterbox, voz `nei`) |
| `motor/pos_voz.py` | corte, ritmo, volume e transcriêÂ§êÂ£o palavra a palavra (Whisper) |
| `motor/linha.py`, `motor/mixar_trilha.sh` | linha do tempo e trilha (voz + mêÂºsica) |
| `motor/remaster_codex.py` | restaura as fotos antigas (Codex image_gen, pela assinatura) |
| `motor/gerar_depth.mjs` | mapa de profundidade para o movimento 2.5D |
| `motor/render_v3.py`, `motor/render_v4.py` | composiêÂ§êÂ£o dos quadros (pilha, faixa, mosaico, profundidade, letreiros) |
| `publicar_fila.py` | fila de publicaêÂ§êÂ£o no YouTube (yt-pubx), com nova tentativa no limite diêÂ¡rio |
| `montar_descricoes.py` | descriêÂ§êÂ£o completa no YouTube (narraêÂ§êÂ£o, registro, link da matêÂ©ria) |
| `enviar_email.py` | aviso por e-mail ao autor (Resend) |

PublicaêÂ§êÂ£o no YouTube pelo [yt-pubx](https://github.com/linnoff88-dev/yt-pubx) (`--canal aventuras`).
Para autorizar um canal novo, veja o [passo a passo sem termos têÂ©cnicos](https://github.com/linnoff88-dev/yt-pubx/blob/main/docs/autorizar-canal.md).

## Dados pessoais

E-mails, lista de assinantes, estado da fila e textos dos e-mails ficam fora do git (`privado/`, `.gitignore`).

---

Projeto adaptado da comunidade ARCKHê TDS - ARCKHÉe