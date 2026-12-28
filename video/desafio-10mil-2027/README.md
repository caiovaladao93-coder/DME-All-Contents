# Desafio R$ 10 mil em 6 meses (janeiro a junho de 2027)

Reels 9:16 (1080×1920, 30 fps, 43,7 s) do perfil **Fora Dívida**, no formato dos desafios de 5 mil e 2 mil.

- **A conta:** 100 quadradinhos **de dois em dois reais** (R$ 2, 4, 6… até R$ 200). Marcando todos, a soma é **R$ 10.100** (2 × 5.050). De janeiro a junho de 2027 são 181 dias, então dá cerca de **R$ 56 por dia** (R$ 55,80), ou R$ 1.683 por mês: o mesmo ritmo do desafio de 5 mil, por 6 meses.
- **Por que de 2 em 2:** com 1 a 141 a soma também daria R$ 10 mil, mas essa é a tabela do vídeo de referência. A de 2 em 2 é própria e reaproveita a grade 10 × 10.
- **Marcados no vídeo:** R$ 2, R$ 100 e R$ 200; escolhas: R$ 6 (dia apertado) e R$ 196 + R$ 200 (dia de salário).
- **CTA (engajamento):** "A tabela pronta pra imprimir tá no link da bio." (botão "Link na bio") · "Salva esse vídeo" (carimbo) · "e segue o perfil pra não perder o próximo desafio." (botão "+ Seguir") · "E comenta eu topo se você vai começar comigo em janeiro." (balão "comenta EU TOPO").
- **Voz:** take2 até "junho." + fecho regravado (`voz/cta1.mp3`), emendados por `python3 scripts/alinhar_voz.py montagem` (`voz/montagem-palavras.json`). Emenda conferida: silêncio total antes do fecho; timbre do cta1 próximo ao da take2.

## Arquivos
- `video.html`: animação (`renderAt(t)`); grade parametrizada por `COLS`, `ROWS`, `N` e `VAL(n) = 2n`.
- `scripts/tempos.py`: falas. `scripts/alinhar_voz.py take2`: linha do tempo pelos tempos reais de palavra (`voz/take2-palavras.json`).
- `scripts/trilha.py`: trilha original a 96 BPM → `out/trilha.wav`, `out/marcas-som.txt`.
- `capa.html` → `out/capa.png`; `tabela.html` → `out/tabela-10mil-2027.pdf` (A4, 1 página, meta mensal de janeiro a junho) e `.png`.

## Saídas
- `out/Desafio-10mil-6meses-2027-narrado.mp4` (voz do bonequinho, -14 LUFS) e `out/Desafio-10mil-6meses-2027.mp4` (só trilha).

## Drive
- Tabela (qualquer pessoa com o link, só leitura): https://drive.google.com/file/d/1WVhIyw4OhS35RgAefzWY9V50TJR_Rrdk/view?usp=drivesdk (pasta https://drive.google.com/drive/folders/1z-3EbmcAVJbHF4chf0yatcWasZxOGTfV).
