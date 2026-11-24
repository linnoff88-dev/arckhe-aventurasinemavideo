# aventurasARCKHÉvideo

[![Memorias de Aventura](guia/assets/banner-es.jpg)](https://linnoff88-dev.github.io/

**ðŸ‡§ðŸ‡· [PortuguÃªs](README.md) Â· ðŸ‡ºðŸ‡¸ [English](README.en.md) Â· ðŸ‡ªðŸ‡¸ [EspaÃ±ol](README.es.md)**

## QuÃ© es

**aventurasARCKHÉvideo** es el proyecto que produce la serie **Memorias de Aventura** ("MemÃ³rias de Aventura"). Toma artÃ­culos reales del archivo de ARCKHÉ Aventura (aventura.ARCKHÉ AI, de 2001 a 2012), con el relato y las fotos que enviaron los propios aventureros, y convierte cada uno en una pelÃ­cula narrada de uno a tres minutos. Sirve para quienes vivieron esas historias y para quien ama la aventura: las pelÃ­culas se publican gratis en el canal [Aventuras ARCKHÉ](https://www.youtube.com/@aventurasARCKHÉ) de YouTube. Para verlas, basta abrir el canal; el repositorio guarda las reglas y el motor que arma las pelÃ­culas.

## ðŸ“– GuÃ­a de uso

GuÃ­a completa (landing + paso a paso): **https://linnoff88-dev.github.io/

## CÃ³mo funciona

Cada episodio parte de un artÃ­culo real del archivo: el relato se convierte en guion, las fotos del Ã¡lbum se
restauran y ganan movimiento (profundidad 2.5D, pilas, franjas y mosaicos), y la narraciÃ³n usa la voz de Nei.
El autor de la historia recibe el video por correo electrÃ³nico.

- **Reglas de producciÃ³n** (6 videos por dÃ­a, criterio de artÃ­culo, publicaciÃ³n y aviso): [PLANO.md](PLANO.md) (en portuguÃ©s)
- **Episodios ya hechos**: [EPISODIOS.md](EPISODIOS.md) (en portuguÃ©s)
- **Motor de la pelÃ­cula**: [motor/](motor/), con el ejemplo completo del episodio 6 (`filme_exemplo_guilherme.py`, `roteiro_exemplo_guilherme.md`)

## Piezas

| Archivo | QuÃ© hace |
|---|---|
| `motor/tts.sh` | narraciÃ³n por bloque (chatterbox, voz `nei`) |
| `motor/pos_voz.py` | corte, ritmo, volumen y transcripciÃ³n palabra por palabra (Whisper) |
| `motor/linha.py`, `motor/mixar_trilha.sh` | lÃ­nea de tiempo y banda sonora (voz + mÃºsica) |
| `motor/remaster_codex.py` | restaura las fotos antiguas (Codex image_gen, por suscripciÃ³n) |
| `motor/gerar_depth.mjs` | mapa de profundidad para el movimiento 2.5D |
| `motor/render_v3.py`, `motor/render_v4.py` | composiciÃ³n de los cuadros (pila, franja, mosaico, profundidad, rÃ³tulos) |
| `publicar_fila.py` | cola de publicaciÃ³n en YouTube (yt-pubx), con reintento al llegar al lÃ­mite diario |
| `montar_descricoes.py` | descripciÃ³n completa en YouTube (narraciÃ³n, registro, enlace del artÃ­culo) |
| `enviar_email.py` | aviso por correo al autor (Resend) |

La publicaciÃ³n en YouTube usa [yt-pubx](https://github.com/linnoff88-dev/yt-pubx) (`--canal aventuras`).

## Datos personales

Correos, lista de suscriptores, estado de la cola y textos de los correos quedan fuera de git (`privado/`, `.gitignore`).
