# Opus êâ Sonnet êâ Haiku produzindo episêÂ³dios ê¢â¬â 13/10/2026

SêÂ©rie **MemêÂ³rias de Aventura** (canal Aventuras ARCKHê): relato de um leitor + fotos do acervo ARCKHê viram um documentêÂ¡rio curto de 2 a 3,5 min, sem ninguêÂ©m no meio. Um laêÂ§o (`produz_loop.sh`) escolhe a matêÂ©ria, chama `claude -p` (assinatura) com o `PRODUZIR.md` e sêÂ³ pêÂµe na fila o que passa no portêÂ£o (`verifica_ep.py`: duraêÂ§êÂ£o, êÂ¡udio, 1920êâ1080, roteiro).

O agente faz tudo sozinho: lêÂª o relato, separa e classifica as fotos, remasteriza (Codex), escreve o roteiro, narra (voz `nei`, local), monta o filme (motor Python) e confere quadros.

**DecisêÂ£o:** o produtor fica no **Opus 5.5 com esforêÂ§o medium**.

## O que foi medido

8 episêÂ³dios de teste, cada um numa matêÂ©ria diferente. O custo êÂ© o equivalente em API que o prêÂ³prio Claude Code calcula (`total_cost_usd` do `--output-format json`). Pela assinatura nêÂ£o sai dinheiro, mas êÂ© esse o peso no limite do plano.

| Modelo | EsforêÂ§o | EpisêÂ³dio | ProduêÂ§êÂ£o | VêÂ­deo | Custo | Por min de vêÂ­deo | Qualidade |
|---|---|---|---|---|---|---|---|
| Opus 5.5 | medium | #37 RonêÂ©sio, Enduro dos Pampas (produtor normal) | 30 min | 3:27 | US$ 3,83 | US$ 1,11 | boa |
| Opus 5.5 | medium | #31 Faccin, corrida de aventura | 38 min | 3:14 | US$ 3,37 | US$ 1,04 | boa: letreiros contam a histêÂ³ria |
| Opus 5.5 | low | #35 MêÂ¡rio Engels, Refeno | 43 min | 3:08 | US$ 2,36 | US$ 0,75 | mêÂ©dia: um quadro escuro vazio, erro no letreiro ("VALIDO A PENA") |
| Sonnet 5.5 | medium | #32 Gramado | 37 min | 2:46 | US$ 3,80 | US$ 1,37 | mêÂ©dia: virou propaganda de turismo, fotos repetidas |
| Sonnet 5.5 | low | #36 ExpediêÂ§êÂ£o Ushuaia | 53 min | 3:23 | US$ 2,17 | US$ 0,64 | boa |
| Sonnet 5.5 | low (sem duraêÂ§êÂ£o mêÂ­nima) | #29 Naoki, ComitêÂª 2003 | 20 min | 1:54 | US$ 1,18 | US$ 0,62 | boa, mas curta |
| Haiku 5.5 | low (sem duraêÂ§êÂ£o mêÂ­nima) | #28 Luiz, Paulo Afonso | 19 min | 1:48 | US$ 0,49 | US$ 0,27 | fraca |

Antes dos testes, o produtor normal (Opus medium) fez #21 a #26 em 21 a 52 min cada, com vêÂ­deos de 3:00 a 3:18 e 5,5 a 13 milhêÂµes de tokens lidos por episêÂ³dio.

## O que aprendemos

1. **O trabalho em tokens êÂ© parecido entre Opus e Sonnet.** Por segundo de vêÂ­deo, os dois leem cerca de 30 mil tokens (quase tudo cache). A diferenêÂ§a de custo vem do preêÂ§o do token, nêÂ£o de um modelo trabalhar menos.
2. **O Haiku custa pouco porque o token êÂ© barato, nêÂ£o porque trabalha menos.** Leu o dobro de tokens por segundo de vêÂ­deo (erra e refaz) e entregou o pior filme: foto repetida, recorte borrado, letreiro ilegêÂ­vel sobre mosaico e legenda que contradiz a foto ("pista molhada" num dia de sol).
3. **O esforêÂ§o nêÂ£o era igual.** O `settings.json` dêÂ¡ esforêÂ§o medium sêÂ³ ao Opus (`modelSettings`); Sonnet e Haiku caêÂ­am no padrêÂ£o geral, low. ComparaêÂ§êÂ£o justa exige `--effort` explêÂ­cito, e o produtor agora passa sempre `--model` e `--effort`.
4. **O conselheiro (advisor) pesa.** No Sonnet medium, US$ 1,54 dos US$ 3,80 foram consultas ao Fable 5.1, o `advisorModel` do settings. O Opus nêÂ£o chamou o conselheiro.
5. **Sem regra de duraêÂ§êÂ£o, o Sonnet faz vêÂ­deos curtos** (1:54). Com "mêÂ­nimo 2:30", chegou a 2:46 e 3:23.
6. **Uma amostra por combinaêÂ§êÂ£o êÂ© pouco.** O Sonnet low foi bem no Ushuaia (US$ 0,64/min), mas o Opus medium foi o êÂºnico que saiu bom nas duas vezes medidas e tambêÂ©m em #21 a #26. Ele êÂ© a referêÂªncia de qualidade; o Sonnet low fica como candidato para um teste maior se o limite da assinatura apertar.
7. **A matêÂ©ria pesa tanto quanto o modelo.** Texto de turismo (Gramado) ou agenda de evento rende filme fraco em qualquer modelo; o agente jêÂ¡ descarta sozinho texto enciclopêÂ©dico e agenda sem relato.

## Consertos que saêÂ­ram dos testes

- **Fotos coladas na borda.** As cêÂ³pias em polaroid iam para os cantos (o zoom lento da cêÂ¢mera cortava a ponta) e o meio da tela ficava vazio. Agora cada cêÂ³pia cabe inteira, contando o zoom, e o centro tem prioridade (`motor/render_v3.py`, classe `Pilha`).
- **Corrida entre processos.** O laêÂ§o principal "retomou" o episêÂ³dio do teste e deu o mesmo nêÂºmero a dois episêÂ³dios. Candidato de teste agora leva `teste=<modelo>` e a escolha passa por trava (`flock`).
- **Custo de cada episêÂ³dio no `produz.log`** (`pronto em 30 min, US$ 3,83 ê¢â â fila`).
- **Modo teste no produtor:** `MODELO=ê¢â¬Â¦ ESFORCO=ê¢â¬Â¦ EXTRA="regra" UMA=1 NA_FILA=0 ./produz_loop.sh` faz um episêÂ³dio fora da fila.

## Quanto custa a sêÂ©rie

Com Opus medium, cerca de **US$ 3,50 equivalentes por episêÂ³dio** (US$ 1,05 a 1,10 por minuto de vêÂ­deo). Em 8 episêÂ³dios por dia, uns US$ 28 equivalentes por dia, todos dentro da assinatura, que tambêÂ©m êÂ© usada no trabalho do dia a dia. NarraêÂ§êÂ£o, render e trilha rodam no servidor e nêÂ£o usam LLM.
