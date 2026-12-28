# Desafio R$ 20 mil em 12 meses (janeiro a dezembro de 2027)

Reels 9:16 do perfil **Fora Dívida** (1080 × 1920, 30 fps, 44,8 s), no formato dos desafios de 2, 5 e 10 mil. O projeto partiu de `desafio-10mil-2027`.

## A conta
- São 100 quadradinhos de 4 em 4 reais: R$ 4, 8, 12… até R$ 400 (`VAL(n) = 4n`).
- Marcando todos, a soma é **R$ 20.200**.
- Janeiro a dezembro de 2027 tem 365 dias, o que dá cerca de **R$ 55 por dia** (R$ 55,34).

## O que aparece no vídeo
- **Marcados:** os quadradinhos de R$ 4, R$ 200 e R$ 400.
- **Escolhas de ordem:** R$ 12 no dia apertado; R$ 392 + R$ 400 no dia de salário.
- **CTA:**
  - "A tabela pronta pra imprimir tá no link da bio." (botão "Link na bio")
  - "Salva esse vídeo" (carimbo)
  - "e segue o perfil pra não perder o próximo desafio." (botão "+ Seguir")
  - "E comenta eu topo se você vai começar comigo em janeiro." (balão)

## Voz
- Voz do bonequinho (`UwBqabfIgmkKBSj6580V`), gerada pelo MCP da ElevenLabs.
- Usada a take2 (37,9 s, a mais enxuta das duas).
- Alinhamento pelos tempos reais de palavra: `python3 scripts/alinhar_voz.py take2`, que lê `voz/take2-palavras.json` e casou as 21 fronteiras.

## Regerar
1. `python3 scripts/tempos.py && python3 scripts/alinhar_voz.py take2`
2. Salvar os eventos: abrir `video.html?frame=1` no Playwright e gravar `window.__events` em `data/eventos.json`.
3. `python3 scripts/trilha.py` (trilha original a 96 BPM).
4. `node render.js video.html out/mudo.mp4 1080 1920 30 44.8`
5. Mixagem com ffmpeg (sidechain e loudnorm I=-14 TP=-1.5).

## Saídas
- `out/Desafio-20mil-12meses-2027-narrado.mp4` (-14 LUFS)
- `out/Desafio-20mil-12meses-2027.mp4` (só trilha)
- `out/capa.png`, `out/marcas-som.txt`, `out/legenda-instagram.txt`
- `out/tabela-20mil-2027.pdf` e `.png`, copiados de `produtos/kit-desafios-2027/`
