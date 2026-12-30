# Desafio R$ 50 mil em 2027

Reels 9:16 (1080×1920, 30 fps, 25,1 s) do perfil **Fora Dívida**. O gancho é a virada do ano ("Falta pouco pra 2027"). O vídeo **não fala de meses nem de valor por dia** (pedido do usuário).

## A conta
São 100 quadradinhos de 10 em 10 reais, do R$ 10 ao R$ 1.000 (`valor = 10 × n`, grade 10 × 10). Marcar todos soma **R$ 50.500**.

## Cenas
1. **Gancho:** o calendário vira de 30 DEZ para 31 DEZ e depois para 1º JAN 2027, e um contador sobe de R$ 0 até "R$ 50.000 no fim de 2027". O título "R$ 50 MIL EM 2027" fica fixo desde o quadro 0.
2. **Tabela:** os 100 quadradinhos aparecem, e o 10 e o 1.000 ganham destaque.
3. **Depósitos:** o marca-texto pinta o 10, o 640, o 70 e o 930 ("na ordem que quiser").
4. **Soma:** a onda verde enche a tabela até "você juntou R$ 50.500".
5. **"Achou muito?":** entram as tabelas de 2, 5, 10 e 20 mil (imagens em `assets/`), cada uma no tempo da sua palavra, e o botão "Link na bio".
6. **CTA:** o carimbo "SALVA ESSE VÍDEO" e o botão "+ Seguir".

## Voz
Voz do bonequinho, numa tomada única (`voz/take1.mp3`). A fala foi encurtada para caber nos 317 créditos que restavam na ElevenLabs:

> "Falta pouco pra 2027. Se começar dia primeiro, termina o ano com cinquenta mil reais. São cem quadradinhos, do dez ao mil. Cada número é um depósito, na ordem que quiser. Marcou todos? Cinquenta mil e quinhentos reais. Achou muito? Tem tabela de dois, cinco, dez e vinte mil no link da bio. Salva e segue o perfil!"

## Gerar de novo
```
python3 scripts/alinhar_voz.py take1     # data/tl.json|js, data/boca.js, voz/narracao.wav
# abrir video.html, tabela.html e capa.html no Playwright: window.__events → data/eventos.json, PDF/PNG da tabela, capa
python3 scripts/trilha.py
node render.js video.html out/mudo.mp4 1080 1920 30 25.149
# mix: narracao.wav + trilha a 0,55 com sidechain, loudnorm -14 LUFS / -1,5 dBTP
```

## Saídas
- `out/Desafio-50mil-2027-narrado.mp4` (-14 LUFS)
- `out/Desafio-50mil-2027.mp4` (só a trilha)
- `out/capa.png`
- `out/legenda-instagram.txt`
- `out/marcas-som.txt`
- `out/tabela-50mil-2027.pdf` e `out/tabela-50mil-2027.png` (A4)
