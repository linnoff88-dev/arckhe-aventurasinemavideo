# aventurasinemavideo

[![MemÃ³rias de Aventura](guia/assets/banner.jpg)](https://inematds.github.io/aventurasinemavideo/guia/)

**ðŸ‡§ðŸ‡· [PortuguÃªs](README.md) Â· ðŸ‡ºðŸ‡¸ [English](README.en.md) Â· ðŸ‡ªðŸ‡¸ [EspaÃ±ol](README.es.md)**

## O que Ã©

O **aventurasinemavideo** Ã© o projeto que produz a sÃ©rie **MemÃ³rias de Aventura**. Ele pega matÃ©rias reais do acervo do INEMA Aventura (aventura.inema.club, de 2001 a 2012), com o relato e as fotos que os prÃ³prios aventureiros enviaram, e transforma cada uma num filme narrado de um a trÃªs minutos. Serve para quem viveu aquelas histÃ³rias e para quem gosta de aventura: os filmes saem de graÃ§a no canal [Aventuras INEMA](https://www.youtube.com/@aventurasinema) no YouTube. Para assistir, basta abrir o canal; o repositÃ³rio guarda as regras e o motor que monta os filmes.

## ðŸ“– Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/aventurasinemavideo/guia/**

## Como funciona

Transforma os relatos e as fotos do acervo **INEMA Aventura** (aventura.inema.club, 2001â€“2012) em
filmes narrados da sÃ©rie **MemÃ³rias de Aventura**. Os filmes sÃ£o publicados no canal
[Aventuras INEMA](https://www.youtube.com/@aventurasinema).

Cada episÃ³dio parte de uma matÃ©ria real do acervo: o relato vira roteiro, as fotos do Ã¡lbum sÃ£o
restauradas e ganham movimento (profundidade 2.5D, pilhas, faixas e mosaicos), e a narraÃ§Ã£o usa a
voz do Nei. O autor da histÃ³ria recebe o vÃ­deo por e-mail.

- **Regras de produÃ§Ã£o** (8 vÃ­deos por dia, um a cada 2 h, critÃ©rio de matÃ©ria, publicaÃ§Ã£o e aviso): [PLANO.md](PLANO.md)
- **EpisÃ³dios jÃ¡ feitos**: [EPISODIOS.md](EPISODIOS.md)
- **Motor do filme**: [motor/](motor/), com o exemplo completo do episÃ³dio 6 (`filme_exemplo_guilherme.py`, `roteiro_exemplo_guilherme.md`)

## PeÃ§as

| Arquivo | O que faz |
|---|---|
| `motor/tts.sh` | narraÃ§Ã£o por bloco (chatterbox, voz `nei`) |
| `motor/pos_voz.py` | corte, ritmo, volume e transcriÃ§Ã£o palavra a palavra (Whisper) |
| `motor/linha.py`, `motor/mixar_trilha.sh` | linha do tempo e trilha (voz + mÃºsica) |
| `motor/remaster_codex.py` | restaura as fotos antigas (Codex image_gen, pela assinatura) |
| `motor/gerar_depth.mjs` | mapa de profundidade para o movimento 2.5D |
| `motor/render_v3.py`, `motor/render_v4.py` | composiÃ§Ã£o dos quadros (pilha, faixa, mosaico, profundidade, letreiros) |
| `publicar_fila.py` | fila de publicaÃ§Ã£o no YouTube (yt-pubx), com nova tentativa no limite diÃ¡rio |
| `montar_descricoes.py` | descriÃ§Ã£o completa no YouTube (narraÃ§Ã£o, registro, link da matÃ©ria) |
| `enviar_email.py` | aviso por e-mail ao autor (Resend) |

PublicaÃ§Ã£o no YouTube pelo [yt-pubx](https://github.com/inematds/yt-pubx) (`--canal aventuras`).
Para autorizar um canal novo, veja o [passo a passo sem termos tÃ©cnicos](https://github.com/inematds/yt-pubx/blob/main/docs/autorizar-canal.md).

## Dados pessoais

E-mails, lista de assinantes, estado da fila e textos dos e-mails ficam fora do git (`privado/`, `.gitignore`).

---

Projeto adaptado da comunidade INEMA TDS - Marca Arckhe