# Desafio R$ 8 mil em 2 meses (janeiro e fevereiro de 2027)

Reels 9:16 (1080×1920, 30 fps, 44,1 s) do perfil **Fora Dívida**. Segue o formato dos desafios anteriores e foi copiado do `desafio-2mil-2027` (grade 7 × 9).

## A conta
- São 63 quadradinhos **de 4 em 4 reais**, de R$ 4 a R$ 252 (`valor = 4 × n`).
- Marcar todos soma **R$ 8.064** (4 × 2.016).
- Janeiro e fevereiro de 2027 têm 59 dias, o que dá cerca de **R$ 137 por dia** (R$ 136,68).

## Quadradinhos destacados no vídeo
- Marcados: o 4, o 120 e o 252.
- Escolhidos na cena da ordem: o 12 (dia apertado) e o 240 + 252 (dia de salário).

## CTA
- "A tabela pronta pra imprimir tá no link da bio." (botão "Link na bio")
- "Salva esse vídeo" (carimbo "SALVA ESSE VÍDEO")
- "e segue o perfil pra não perder o próximo desafio." (botão "+ Seguir")

## Voz
- Voz do bonequinho (`UwBqabfIgmkKBSj6580V`), numa tomada única: `voz/take1.mp3`.
- Os tempos de palavra da ElevenLabs estão em `voz/take1-palavras.json`.

## Gerar de novo
```
python3 scripts/alinhar_voz.py take1      # data/tl.json|js, data/boca.js, voz/narracao.wav
# eventos, tabela PDF/PNG e capa: abrir video.html, tabela.html e capa.html no Playwright (window.__events → data/eventos.json)
python3 scripts/trilha.py                 # out/trilha.wav, out/marcas-som.txt
node render.js video.html out/mudo.mp4 1080 1920 30 44.109
# mix: narracao.wav + trilha a 0,55 com sidechain, loudnorm -14 LUFS / -1,5 dBTP
```

## Saídas
- `out/Desafio-8mil-2meses-2027-narrado.mp4`: com voz, -14 LUFS.
- `out/Desafio-8mil-2meses-2027.mp4`: só a trilha.
- `out/capa.png`
- `out/legenda-instagram.txt`
- `out/marcas-som.txt`
- `out/tabela-8mil-2027.pdf` e `out/tabela-8mil-2027.png` (A4)
