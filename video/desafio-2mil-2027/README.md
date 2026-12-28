# Desafio R$ 2 mil em 2 meses (janeiro e fevereiro de 2027)

Reels 9:16 (1080×1920, 30 fps, 41,0 s) do perfil **Fora Dívida**, no mesmo formato do `desafio-5mil-2027`: tabela de depósitos + "comenta a palavra e receba a tabela".

- **A conta:** 63 quadradinhos numerados de 1 a 63. Cada número é um depósito em reais, e marcar todos dá **R$ 2.016** (1 + 2 + … + 63). Janeiro e fevereiro de 2027 somam 59 dias, então são cerca de **R$ 34 por dia** (R$ 34,17).
- **Grade:** 7 colunas × 9 linhas. Os quadradinhos marcados no vídeo são o 1, o 30 e o 63; os escolhidos são o 3 (dia apertado) e o 60 + 63 (dia de salário).
- **CTA:** "A tabela pronta pra imprimir tá no link da bio." (botão "Link na bio") e "E salva esse vídeo pra começar em janeiro." (carimbo "SALVA ESSE VÍDEO"). A 1ª versão pedia para comentar "DOIS MIL"; o usuário trocou pelo link da bio.

## Arquivos
- `video.html`: animação (`renderAt(t)`), adaptada do vídeo de 5 mil (grade parametrizada por `COLS`, `ROWS`, `N`).
- `scripts/tempos.py`: falas por cena. `scripts/alinhar_voz.py`: monta a narração e a linha do tempo a partir de `voz/take3-palavras.json` (tempos reais de cada palavra devolvidos pela ElevenLabs); sem esse arquivo, volta ao alinhamento por pausas.
- `scripts/trilha.py`: trilha original a 96 BPM com os efeitos de `data/eventos.json` → `out/trilha.wav`, `out/marcas-som.txt`.
- `capa.html` → `out/capa.png`; `tabela.html` → `out/tabela-2mil-2027.pdf` (A4, 1 página) e `out/tabela-2mil-2027.png`.

## Saídas
- `out/Desafio-2mil-2meses-2027-narrado.mp4`: voz do bonequinho, trilha com ducking, -14 LUFS.
- `out/Desafio-2mil-2meses-2027.mp4`: só a trilha.

## Gerar de novo
```
python3 scripts/alinhar_voz.py montagem   # take3 (cenas 1–6) + cta3 (fecho do link da bio), mapa em voz/montagem-palavras.json
# eventos: abrir video.html no Playwright e salvar window.__events em data/eventos.json
python3 scripts/trilha.py
node render.js video.html out/mudo.mp4 1080 1920 30 41.019
# mix: mesmo comando ffmpeg do desafio-5mil-2027 (sidechain + loudnorm -14)
```
