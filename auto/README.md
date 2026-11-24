# IA do produtor MemÃ³rias de Aventura

Motor, modelo e esforÃ§o ficam em **auto/ia.yaml**, com opÃ§Ãµes comentadas com `#`.
Cada chamada relÃª o arquivo; uma produÃ§Ã£o que jÃ¡ comeÃ§ou termina com a configuraÃ§Ã£o anterior.

Ativo: **assinatura Codex / gpt-6.1-sol / medium** nas etapas `producao` e `classificacao`.
`producao` Ã© o agente que segue PRODUZIR.md; `classificacao` lÃª as fotos e devolve JSON.
A remasterizaÃ§Ã£o de imagens continua sempre no Codex assinatura (`motor/remaster_codex.py`).
Voz local, render, validaÃ§Ã£o do vÃ­deo, fila, horÃ¡rios, canal e e-mails seguem o fluxo existente.

Ver e alterar sem mexer em cÃ³digo:

```bash
ia-crons ver aventura
ia-crons configurar aventura producao --tipo assinatura --motor codex --modelo gpt-6.1-sol --esforco high
ia-crons configurar aventura classificacao --tipo assinatura --motor claude --modelo claude-opus-5-5 --esforco medium
ia-crons validar aventura
```

SÃ£o exemplos; a configuraÃ§Ã£o entregue permanece Codex/medium em ambas as etapas.
TambÃ©m funciona sem o atalho do WiFi: `python3 auto/ia_motor.py ver` e `configurar ...`.
O configurador preserva os comentÃ¡rios. Modelo e esforÃ§o nÃ£o sÃ£o herdados de MODELO, ESFORCO ou seletores globais antigos.
O login do CLI Ã© o da assinatura. NÃ£o copie credenciais para este projeto.

As alternativas API Anthropic, OpenAI e OpenRouter estÃ£o documentadas no YAML e **desativadas**.
O agente completo exige assinatura com ferramentas; trocar apenas o tipo para API nÃ£o cria um agente e Ã© recusado.
A etapa de classificaÃ§Ã£o admite os adaptadores de visÃ£o, mas qualquer API depende de autorizaÃ§Ã£o explÃ­cita
para este projeto e esta finalidade, alÃ©m de modelo compatÃ­vel com visÃ£o. Nenhuma API de modelo foi usada na adaptaÃ§Ã£o.

O serviÃ§o `aventuras-produz.service` continua supervisionando o laÃ§o, com 48 GB de memÃ³ria e 4 horas por episÃ³dio.
Falhas de execuÃ§Ã£o, cota, login ou timeout mantÃªm a matÃ©ria em `em_producao`, avisam o v3 e retomam apÃ³s 30 minutos.
Um episÃ³dio executado mas reprovado no portÃ£o continua sendo tratado como erro de produÃ§Ã£o.
O produtor nÃ£o sobe B2, publica nem envia e-mail; isso continua com `aventuras-fila.service`.
Mensagens de episÃ³dio pronto continuam no ARCKHÉytbot. NÃ£o reinicie o produtor durante um episÃ³dio.

DiagnÃ³stico local: `privado/produz.log`, `privado/tarefas/<slug>.log` e `ia-execucoes.jsonl` (fora do git).
A telemetria informa o motor, modelo, esforÃ§o, duraÃ§Ã£o e estado; nÃ£o inventa custo em dÃ³lares para assinatura.

ValidaÃ§Ã£o realizada: cinco testes de contrato, incluindo falha do motor sem perder matÃ©ria/fila e reprovaÃ§Ã£o editorial;
`bash -n produz_loop.sh`; ensaio real do Codex escrevendo e relendo um marcador em pasta isolada,
sem produzir episÃ³dio nem publicar no ensaio; classificaÃ§Ã£o visual real distinguiu quadrado vermelho e cÃ­rculo azul corretamente. EvidÃªncias no WiFi/output de crons de 15/11/2026.

```bash
python3 -m unittest discover -s auto/tests -v
bash -n produz_loop.sh
```
