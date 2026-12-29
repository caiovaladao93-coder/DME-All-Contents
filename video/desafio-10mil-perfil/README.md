# Desafio R$ 10 mil · versão "perfil" (teste para não seguidores) · Fora Dívida

Reels 9:16 de cerca de 37,5 s (1080 × 1920, 30 fps, HTML + Playwright), criado a partir de `desafio-10mil-alcance`.

O corpo é o mesmo da versão alcance: gancho "ESSA FOLHA VALE R$ 10.100", "NÃO PRECISA!", zoom com marca-texto e time-lapse até R$ 10.100. Só o **fecho** é novo e acontece **sobre o print do perfil** (`assets/perfil.jpg`, enviado pelo usuário), com o bonequinho falando em cima da imagem.

## Fecho
1. "Gostou? Comenta eu topo aqui embaixo.": o balão "Comenta EU TOPO" é circulado.
2. "E salva esse vídeo pra não perder.": "Salva esse vídeo" é circulado.
3. "Agora vem aqui no meu perfil.": o print sobe na tela, com o título "Vem pro meu perfil".
4. "Aqui é o Fora Dívida: desafio e dica pra fazer o seu dinheiro render.": círculo na foto, sublinhado no nome e marca-texto na linha da bio.
5. "Clica em seguir pra não perder nada.": zoom, círculo, toque no botão, que vira "Seguindo ✓".
6. "E aqui, no link da bio, você pega a tabela de dez mil desse vídeo, pronta pra imprimir.": círculo e toque no link, marca-texto em "Clique no Link e Acesse as Tabelas" e a tabela de 10 mil (`assets/t10.png`) sai do link.

## Voz
- Voz do bonequinho (`UwBqabfIgmkKBSj6580V`, eleven_multilingual_v2, MCP da ElevenLabs).
- O corpo é a take1 do vídeo alcance, cortada em 19,70 s.
- O fecho é `voz/cta.mp3` (cta2), com os tempos de palavra em `voz/cta-palavras.json`. A escolha está em `voz/escolha.txt`.

## Regerar
1. `python3 scripts/gerar.py`: gera `video.html`, `data/eventos.json` e `voz/narracao.wav`. Use `estimado` para testar a cena sem a voz.
2. `python3 scripts/trilha.py`
3. `node render.js video.html out/mudo.mp4 1080 1920 30 37.47`
4. Mixagem com ffmpeg: a narração entra em 0,3 s, com sidechain e loudnorm I=-14 TP=-1.5.

## Saídas
- `out/Desafio-10mil-Perfil-narrado.mp4`
- `out/capa.png`
- `out/marcas-som.txt`
- `out/legenda-instagram.txt`
