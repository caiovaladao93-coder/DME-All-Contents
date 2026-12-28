# Story "Tabelas no link da bio" · Fora Dívida

Story de 9,5 s (9:16, 1080 × 1920, 30 fps, HTML + Playwright) com o bonequinho, as 4 tabelas e o CTA "Pega a sua no LINK DA BIO" + @foradivida.
Trilha original a 120 BPM com pops, whooshes e ding (`scripts/trilha.py`), -14 LUFS.

Narração com a voz do bonequinho (`UwBqabfIgmkKBSj6580V`, eleven_multilingual_v2, 1 tomada pelo MCP da ElevenLabs): "Psiu! As tabelas de 2027 chegaram! Tem de dois, cinco, dez e vinte mil. Pega a sua no link da bio. Corre lá!" (`voz/narracao.mp3`). A animação segue os tempos de palavra, e a boca do boneco segue o volume da voz (`BOCA` no `video.html`). A trilha baixa sob a voz (sidechain).

- Saídas: `out/Story-Tabelas-Link-na-Bio-narrado.mp4` (com voz), `out/Story-Tabelas-Link-na-Bio.mp4` (só trilha), `out/capa.png`, `out/marcas-som.txt`.
- Regerar: `node render.js video.html out/mudo.mp4 1080 1920 30 9`, `python3 scripts/trilha.py` e a mixagem com ffmpeg (loudnorm I=-14 TP=-1.5).
