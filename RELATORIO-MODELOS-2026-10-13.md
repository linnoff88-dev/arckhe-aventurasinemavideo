# Opus Ã— Sonnet Ã— Haiku produzindo episÃ³dios â€” 13/10/2026

SÃ©rie **MemÃ³rias de Aventura** (canal Aventuras ARCKHÉ): relato de um leitor + fotos do acervo ARCKHÉ viram um documentÃ¡rio curto de 2 a 3,5 min, sem ninguÃ©m no meio. Um laÃ§o (`produz_loop.sh`) escolhe a matÃ©ria, chama `claude -p` (assinatura) com o `PRODUZIR.md` e sÃ³ pÃµe na fila o que passa no portÃ£o (`verifica_ep.py`: duraÃ§Ã£o, Ã¡udio, 1920Ã—1080, roteiro).

O agente faz tudo sozinho: lÃª o relato, separa e classifica as fotos, remasteriza (Codex), escreve o roteiro, narra (voz `nei`, local), monta o filme (motor Python) e confere quadros.

**DecisÃ£o:** o produtor fica no **Opus 5.5 com esforÃ§o medium**.

## O que foi medido

8 episÃ³dios de teste, cada um numa matÃ©ria diferente. O custo Ã© o equivalente em API que o prÃ³prio Claude Code calcula (`total_cost_usd` do `--output-format json`). Pela assinatura nÃ£o sai dinheiro, mas Ã© esse o peso no limite do plano.

| Modelo | EsforÃ§o | EpisÃ³dio | ProduÃ§Ã£o | VÃ­deo | Custo | Por min de vÃ­deo | Qualidade |
|---|---|---|---|---|---|---|---|
| Opus 5.5 | medium | #37 RonÃ©sio, Enduro dos Pampas (produtor normal) | 30 min | 3:27 | US$ 3,83 | US$ 1,11 | boa |
| Opus 5.5 | medium | #31 Faccin, corrida de aventura | 38 min | 3:14 | US$ 3,37 | US$ 1,04 | boa: letreiros contam a histÃ³ria |
| Opus 5.5 | low | #35 MÃ¡rio Engels, Refeno | 43 min | 3:08 | US$ 2,36 | US$ 0,75 | mÃ©dia: um quadro escuro vazio, erro no letreiro ("VALIDO A PENA") |
| Sonnet 5.5 | medium | #32 Gramado | 37 min | 2:46 | US$ 3,80 | US$ 1,37 | mÃ©dia: virou propaganda de turismo, fotos repetidas |
| Sonnet 5.5 | low | #36 ExpediÃ§Ã£o Ushuaia | 53 min | 3:23 | US$ 2,17 | US$ 0,64 | boa |
| Sonnet 5.5 | low (sem duraÃ§Ã£o mÃ­nima) | #29 Naoki, ComitÃª 2003 | 20 min | 1:54 | US$ 1,18 | US$ 0,62 | boa, mas curta |
| Haiku 5.5 | low (sem duraÃ§Ã£o mÃ­nima) | #28 Luiz, Paulo Afonso | 19 min | 1:48 | US$ 0,49 | US$ 0,27 | fraca |

Antes dos testes, o produtor normal (Opus medium) fez #21 a #26 em 21 a 52 min cada, com vÃ­deos de 3:00 a 3:18 e 5,5 a 13 milhÃµes de tokens lidos por episÃ³dio.

## O que aprendemos

1. **O trabalho em tokens Ã© parecido entre Opus e Sonnet.** Por segundo de vÃ­deo, os dois leem cerca de 30 mil tokens (quase tudo cache). A diferenÃ§a de custo vem do preÃ§o do token, nÃ£o de um modelo trabalhar menos.
2. **O Haiku custa pouco porque o token Ã© barato, nÃ£o porque trabalha menos.** Leu o dobro de tokens por segundo de vÃ­deo (erra e refaz) e entregou o pior filme: foto repetida, recorte borrado, letreiro ilegÃ­vel sobre mosaico e legenda que contradiz a foto ("pista molhada" num dia de sol).
3. **O esforÃ§o nÃ£o era igual.** O `settings.json` dÃ¡ esforÃ§o medium sÃ³ ao Opus (`modelSettings`); Sonnet e Haiku caÃ­am no padrÃ£o geral, low. ComparaÃ§Ã£o justa exige `--effort` explÃ­cito, e o produtor agora passa sempre `--model` e `--effort`.
4. **O conselheiro (advisor) pesa.** No Sonnet medium, US$ 1,54 dos US$ 3,80 foram consultas ao Fable 5.1, o `advisorModel` do settings. O Opus nÃ£o chamou o conselheiro.
5. **Sem regra de duraÃ§Ã£o, o Sonnet faz vÃ­deos curtos** (1:54). Com "mÃ­nimo 2:30", chegou a 2:46 e 3:23.
6. **Uma amostra por combinaÃ§Ã£o Ã© pouco.** O Sonnet low foi bem no Ushuaia (US$ 0,64/min), mas o Opus medium foi o Ãºnico que saiu bom nas duas vezes medidas e tambÃ©m em #21 a #26. Ele Ã© a referÃªncia de qualidade; o Sonnet low fica como candidato para um teste maior se o limite da assinatura apertar.
7. **A matÃ©ria pesa tanto quanto o modelo.** Texto de turismo (Gramado) ou agenda de evento rende filme fraco em qualquer modelo; o agente jÃ¡ descarta sozinho texto enciclopÃ©dico e agenda sem relato.

## Consertos que saÃ­ram dos testes

- **Fotos coladas na borda.** As cÃ³pias em polaroid iam para os cantos (o zoom lento da cÃ¢mera cortava a ponta) e o meio da tela ficava vazio. Agora cada cÃ³pia cabe inteira, contando o zoom, e o centro tem prioridade (`motor/render_v3.py`, classe `Pilha`).
- **Corrida entre processos.** O laÃ§o principal "retomou" o episÃ³dio do teste e deu o mesmo nÃºmero a dois episÃ³dios. Candidato de teste agora leva `teste=<modelo>` e a escolha passa por trava (`flock`).
- **Custo de cada episÃ³dio no `produz.log`** (`pronto em 30 min, US$ 3,83 â†’ fila`).
- **Modo teste no produtor:** `MODELO=â€¦ ESFORCO=â€¦ EXTRA="regra" UMA=1 NA_FILA=0 ./produz_loop.sh` faz um episÃ³dio fora da fila.

## Quanto custa a sÃ©rie

Com Opus medium, cerca de **US$ 3,50 equivalentes por episÃ³dio** (US$ 1,05 a 1,10 por minuto de vÃ­deo). Em 8 episÃ³dios por dia, uns US$ 28 equivalentes por dia, todos dentro da assinatura, que tambÃ©m Ã© usada no trabalho do dia a dia. NarraÃ§Ã£o, render e trilha rodam no servidor e nÃ£o usam LLM.
