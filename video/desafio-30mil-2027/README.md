# Desafio R$ 30 mil em 4 meses (janeiro a abril de 2027)

Reels 9:16 (1080×1920, 30 fps, 41,5 s) do perfil **Fora Dívida**. O corpo segue o formato clássico dos desafios (projeto copiado do `desafio-10mil-2027`), e o fecho acontece **sobre o print do perfil** (`assets/perfil.jpg`, enviado pelo usuário em 31/12).

## A conta
- 100 quadradinhos **de 6 em 6 reais**, de R$ 6 a R$ 600 (`VAL(n) = 6n`), que somam **R$ 30.300**.
- Janeiro a abril de 2027 (120 dias). O vídeo e a tabela **não mostram o valor por dia**, porque o usuário pediu para tirar em 31/12 (quebra a expectativa).

## v2 (atual) · CTA mais claro, no formato do vídeo de 10 mil que viralizou
- **Gancho em pergunta:** "Quer juntar trinta mil reais em quatro meses? Começando em janeiro de 2027."
- **CTA logo no início:** "A tabela tá no link da bio. Mas olha como funciona." Entra o botão amarelo "Tabela no LINK DA BIO" (o bonequinho aponta para ele) e, depois, o selo fixo "TABELA NO LINK DA BIO ↑" ao lado de FORA DÍVIDA, até o fim.
- **Sem valores:** não fala preço nem valor por dia (pedido do usuário).
- **Fecho:**
  1. "Gostou? Comenta eu vou, se você vai começar essa jornada comigo.", com o balão "comenta EU VOU" circulado.
  2. O print do perfil.
  3. Seguir → "Seguindo ✓".
  4. Link da bio → a tabela de 30 mil sai do link.
  - O "salva esse vídeo" saiu.

A voz é uma tomada nova (`voz/take1.mp3` + `voz/take1-palavras.json`), alinhada por `python3 scripts/alinhar_voz.py take1`: as 20 frases casaram, o vídeo tem 46,0 s e a mixagem ficou em -14,0 LUFS. A v1 (41,5 s: gancho afirmativo, comenta EU TOPO + salva) está em `out/*-v1-*.mp4`, com a voz em `voz/v1/`.

**Antes de postar:** a tabela de 30 mil precisa estar na página do link da bio. A página tem só as de 2, 5, 10 e 20 mil, e o vídeo promete a de 30.

## Saídas
- `out/Desafio-30mil-4meses-2027-v2-narrado.mp4` (atual)
- `out/Desafio-30mil-4meses-2027-v1-narrado.mp4`
- `out/Desafio-30mil-4meses-2027-v1-so-trilha.mp4`
- `out/capa.png`
- `out/legenda-instagram.txt`
- `out/marcas-som.txt`
- `out/narracao.txt`
- `out/tabela-30mil-2027.pdf` e `out/tabela-30mil-2027.png` (A4)
