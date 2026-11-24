# Motor de cortes (shorts) â€” `cortes.py`

Faz 3 shorts verticais (9:16) de ~15 s de cada episÃ³dio publicado no canal Aventuras e pÃµe na fila de imports do **yt-pub-lives26** (canal Aventuras ARCKHÉ), que publica **2 por dia, Ã s 11:30 e Ã s 17:30**. Pedido do Nei, 21/10/2026.

**NÃ£o usa IA nem gasta token.** SÃ³ ffmpeg + Python:
- **Trechos:** um em cada terÃ§o do vÃ­deo (pula os primeiros 8% e os Ãºltimos 12%), comeÃ§ando e terminando numa pausa da narraÃ§Ã£o (`silencedetect` no `narracao.wav`). DuraÃ§Ã£o entre 12 e 18 s. O sorteio usa o slug como semente, entÃ£o refazer dÃ¡ os mesmos trechos.
- **Visual:** vÃ­deo 16:9 no meio, fundo desfocado, "MEMÃ“RIAS DE AVENTURA #N" + tÃ­tulo em cima, "â–¶ VÃDEO COMPLETO NO CANAL" e @aventurasARCKHÉ embaixo. Os textos sÃ£o um PNG feito no PIL (o `drawtext` do ffmpeg 6.1.1 corta o fim de linhas com acento).
- **Texto do YouTube:** tÃ­tulo `<tÃ­tulo do episÃ³dio> (N/3) #shorts`; descriÃ§Ã£o com o link do vÃ­deo completo (youtu.be), o registro da aventura, o link da matÃ©ria e o acervo. Sem capa (short nÃ£o leva thumb).

## Onde entra no fluxo

`fila_publicar.sh` chama `cortes.py --importar` logo depois de cada episÃ³dio publicado com sucesso. Ele processa todo episÃ³dio do canal Aventuras no histÃ³rico do yt-pubx que ainda nÃ£o tem corte, entÃ£o tambÃ©m pega atrasados. Se falhar, sÃ³ registra um AVISO no log e a fila de episÃ³dios continua.

## Uso independente

```bash
python3 cortes.py --so <slug>          # sÃ³ gera os 3 cortes de um episÃ³dio (teste, nÃ£o publica)
python3 cortes.py                      # gera para todos os publicados ainda sem corte
python3 cortes.py --importar           # gera o que faltar e coloca na fila do lives26
```

- SaÃ­da: `/mnt/hd8t/memorias-aventura-cortes/<slug>/` (3 MP4 + `cortes.json` com trechos, tÃ­tulos, descriÃ§Ãµes e se jÃ¡ foi importado).
- Refazer um episÃ³dio: apagar a pasta dele em `/mnt/hd8t/memorias-aventura-cortes/` e rodar de novo.
- Entrega para o lives26: monta em `~/projetos/yt-pub-lives26/.imports-montando/` e move a pasta inteira para `imports/` no fim, para o `import_worker` (leitura de hora em hora) nunca pegar pasta pela metade.

## ConfiguraÃ§Ã£o no lives26 (`data/lives.db`, tabela `config`)

`import_auto=true`, `import_pub_horarios=11:30,17:30`, `import_pub_max_por_vez=1`, `import_privacy=public`, `import_gerar_descricao=false` (sem IA), `thumb_mode=none`. Mudar o ritmo = mudar `import_pub_horarios` (o scheduler relÃª a config a cada volta, sem reiniciar).

**Cota do YouTube:** se estourar, baixar a cota de **episÃ³dios** por dia, nÃ£o a de shorts (Nei, 21/10/2026).
