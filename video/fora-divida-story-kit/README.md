# Story "Kit Desafios 2027 · preço" · Fora Dívida

Story de 15 s (9:16, 1080 × 1920, 30 fps, HTML + Playwright). Tem outra pegada que o story das tabelas: fundo creme quadriculado, e o preço é mostrado numa conta.

1. **"Psiu, olha essa conta!"**: um cupom desce com Tabela R$ 2 mil, 5 mil e 10 mil a R$ 9,90 cada. Separado, o total é R$ 29,70.
2. **"Mas o Kit Desafios 2027…"**: o total é riscado e o cupom sai. Entra o card do kit com as 4 tabelas A4 e a planilha inteligente (que fica verde sozinha).
3. **"por catorze e noventa"**: "de ~~R$ 29,70~~" e o selo "KIT COMPLETO POR R$ 14,90", com som de caixa registradora.
4. **"Toca no link aqui embaixo!"**: "TOCA NO LINK", com 9 setas apontando para um **espaço livre** onde vai o adesivo de link do Instagram. O centro fica em x 540 e y 1420 (de y 1300 a 1540). O bonequinho aponta para o espaço e há @foradivida embaixo. O fim segura cerca de 2 s parado para tocar.

**Preços** (confirmados pelo usuário):
- Tabela avulsa: R$ 9,90.
- Kit: R$ 14,90.
- "De R$ 29,70": é a soma das 3 tabelas avulsas.

**Voz:** bonequinho (`UwBqabfIgmkKBSj6580V`, eleven_multilingual_v2, MCP da ElevenLabs), em 1 tomada (`voz/narracao.mp3`). O texto está em `voz/texto.txt` e os tempos de palavra em `voz/palavras.json`. A boca segue o volume da voz (`scripts/boca.py`).

**Trilha:** original, com dedilhado a 105 BPM, caixa registradora nos preços e respiro antes do "Mas" (`scripts/trilha.py`). Volume final de -14 LUFS.

**Regerar:**
1. `python3 scripts/boca.py && python3 scripts/gerar.py`
2. `node render.js video.html out/mudo.mp4 1080 1920 30 15`
3. `python3 scripts/trilha.py`
4. Mixagem com ffmpeg: voz em 0,25 s, sidechain e loudnorm I=-14 TP=-1.5.

**Saídas:**
- `out/Story-Kit-Desafios-2027-narrado.mp4`
- `out/Story-Kit-Desafios-2027.mp4` (só trilha)
- `out/capa.png`
- `out/marcas-som.txt`

## v2 (a pedido do usuário: outra fala, sem a conta do cupom)

Story de 14,5 s, gerado com `video-v2.html` a partir de `scripts/modelo-v2.html`.

**Fala** (`voz/v2-narracao.mp3`, tomada 1 de 2, 12,6 s; os tempos de palavra estão em `voz/v2-palavras.json`): "Psiu! Já imaginou juntar dois, cinco, dez mil reais? A gente tem as tabelas avulsas, mas você pode ter o kit: quatro tabelas mais a planilha inteligente, pra você juntar esse dinheiro de um jeito rápido e tranquilo. Clica no link aqui!"

**Na tela:**
1. "JÁ IMAGINOU JUNTAR".
2. As tabelas de R$ 2, 5 e 10 mil entram uma a uma.
3. A etiqueta "tabelas avulsas · R$ 9,90 cada".
4. As avulsas saem e entra o card "KIT DESAFIOS 2027", com as 4 tabelas e a planilha.
5. O selo "KIT COMPLETO POR R$ 14,90" e os selos "✓ rápido" e "✓ tranquilo".
6. "CLICA NO LINK", com as setas em volta do espaço do adesivo de link (o mesmo da v1).

**Regerar:**
1. `python3 scripts/boca.py v2 && python3 scripts/gerar.py v2-palavras.json`
2. `node render.js video-v2.html out/mudo-v2.mp4 1080 1920 30 14.5`
3. `python3 scripts/trilha.py v2`
4. Mixagem como na v1.

**Saídas:**
- `out/Story-Kit-Desafios-2027-v2-narrado.mp4`
- `out/Story-Kit-Desafios-2027-v2.mp4`
- `out/capa-v2.png`
- `out/marcas-som-v2.txt`
