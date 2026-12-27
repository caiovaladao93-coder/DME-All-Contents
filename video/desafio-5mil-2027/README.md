# Desafio R$ 5 mil em 3 meses (janeiro a março de 2027)

Reels 9:16 (1080×1920, 30 fps, 40,5 s) para o perfil **Saindo do Vermelho**, no formato "tabela de depósitos + comenta a palavra e receba a tabela".
A ideia é própria: uma tabela de 100 quadradinhos (1 a 100) que soma **R$ 5.050** em 90 dias, cerca de R$ 56 por dia.

## Arquivos
- `video.html`: animação determinística (`renderAt(t)`), paleta e fontes do Saindo do Vermelho, fundo de papel quadriculado.
- `scripts/tempos.py`: falas por cena → `data/tl.json`/`tl.js` (tempos estimados) e `out/narracao.txt`.
- `scripts/trilha.py`: trilha original a 96 BPM, com efeitos nos eventos da animação (`data/eventos.json`) → `out/trilha.wav`, `out/marcas-som.txt`.
- `capa.html` → `out/capa.png`; `tabela.html` → `out/tabela-5mil-2027.pdf` (A4, para mandar no direct).

## Gerar
```
python3 scripts/tempos.py
node render.js video.html out/mudo.mp4 1080 1920 30 40.5
python3 scripts/trilha.py
ffmpeg -i out/mudo.mp4 -i out/trilha.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out/Desafio-5mil-3meses-2027.mp4
```
(`data/eventos.json` sai do `window.__events` da página; veja o comando no histórico ou rode a página e salve a variável.)

Sem voz: a chave da ElevenLabs está inválida. Quando houver gravação ou chave, refazer os tempos pelas falas reais.
