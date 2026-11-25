# Motor de cortes (shorts) ê¢â¬â `cortes.py`

Faz 3 shorts verticais (9:16) de ~15 s de cada episêÂ³dio publicado no canal Aventuras e pêÂµe na fila de imports do **yt-pub-lives26** (canal Aventuras ARCKHê), que publica **2 por dia, êÂ s 11:30 e êÂ s 17:30**. Pedido do Nei, 21/10/2026.

**NêÂ£o usa IA nem gasta token.** SêÂ³ ffmpeg + Python:
- **Trechos:** um em cada terêÂ§o do vêÂ­deo (pula os primeiros 8% e os êÂºltimos 12%), comeêÂ§ando e terminando numa pausa da narraêÂ§êÂ£o (`silencedetect` no `narracao.wav`). DuraêÂ§êÂ£o entre 12 e 18 s. O sorteio usa o slug como semente, entêÂ£o refazer dêÂ¡ os mesmos trechos.
- **Visual:** vêÂ­deo 16:9 no meio, fundo desfocado, "MEMêâRIAS DE AVENTURA #N" + têÂ­tulo em cima, "ê¢âÂ¶ VêÂDEO COMPLETO NO CANAL" e @aventurasARCKHê embaixo. Os textos sêÂ£o um PNG feito no PIL (o `drawtext` do ffmpeg 6.1.1 corta o fim de linhas com acento).
- **Texto do YouTube:** têÂ­tulo `<têÂ­tulo do episêÂ³dio> (N/3) #shorts`; descriêÂ§êÂ£o com o link do vêÂ­deo completo (youtu.be), o registro da aventura, o link da matêÂ©ria e o acervo. Sem capa (short nêÂ£o leva thumb).

## Onde entra no fluxo

`fila_publicar.sh` chama `cortes.py --importar` logo depois de cada episêÂ³dio publicado com sucesso. Ele processa todo episêÂ³dio do canal Aventuras no histêÂ³rico do yt-pubx que ainda nêÂ£o tem corte, entêÂ£o tambêÂ©m pega atrasados. Se falhar, sêÂ³ registra um AVISO no log e a fila de episêÂ³dios continua.

## Uso independente

```bash
python3 cortes.py --so <slug>          # sêÂ³ gera os 3 cortes de um episêÂ³dio (teste, nêÂ£o publica)
python3 cortes.py                      # gera para todos os publicados ainda sem corte
python3 cortes.py --importar           # gera o que faltar e coloca na fila do lives26
```

- SaêÂ­da: `/mnt/hd8t/memorias-aventura-cortes/<slug>/` (3 MP4 + `cortes.json` com trechos, têÂ­tulos, descriêÂ§êÂµes e se jêÂ¡ foi importado).
- Refazer um episêÂ³dio: apagar a pasta dele em `/mnt/hd8t/memorias-aventura-cortes/` e rodar de novo.
- Entrega para o lives26: monta em `~/projetos/yt-pub-lives26/.imports-montando/` e move a pasta inteira para `imports/` no fim, para o `import_worker` (leitura de hora em hora) nunca pegar pasta pela metade.

## ConfiguraêÂ§êÂ£o no lives26 (`data/lives.db`, tabela `config`)

`import_auto=true`, `import_pub_horarios=11:30,17:30`, `import_pub_max_por_vez=1`, `import_privacy=public`, `import_gerar_descricao=false` (sem IA), `thumb_mode=none`. Mudar o ritmo = mudar `import_pub_horarios` (o scheduler relêÂª a config a cada volta, sem reiniciar).

**Cota do YouTube:** se estourar, baixar a cota de **episêÂ³dios** por dia, nêÂ£o a de shorts (Nei, 21/10/2026).
