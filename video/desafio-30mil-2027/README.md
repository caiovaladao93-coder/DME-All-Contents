# Desafio R$ 30 mil em 4 meses (janeiro a abril de 2027)

Reels 9:16 (1080×1920, 30 fps, 41,5 s) do perfil **Fora Dívida**. O corpo segue o formato clássico dos desafios (projeto copiado do `desafio-10mil-2027`), e o fecho acontece **sobre o print do perfil** (`assets/perfil.jpg`, enviado pelo usuário em 31/12).

## A conta
- 100 quadradinhos **de 6 em 6 reais**, de R$ 6 a R$ 600 (`VAL(n) = 6n`), que somam **R$ 30.300**.
- Janeiro a abril de 2027 (120 dias). O vídeo e a tabela **não mostram o valor por dia**, porque o usuário pediu para tirar em 31/12 (quebra a expectativa).

## Fecho (cena `cta`)
1. "Gostou? Comenta eu topo aqui embaixo.": balão "comenta EU TOPO", circulado.
2. "E salva esse vídeo.": botão "Salva esse vídeo", circulado.
3. "Agora vem aqui no meu perfil.": o print sobe com o título "Vem pro meu perfil".
4. "Clica em seguir pra não perder nada.": zoom no print, círculo e toque no Seguir, que vira "Seguindo ✓".
5. "E no link da bio, você pega essa tabela, pronta pra imprimir.":
   - círculo e toque no link;
   - marca-texto em "Clique no Link e Baixe a Tabela!";
   - a tabela de 30 mil (`assets/t30.png`) sai do link.

## Voz
A narração usa a voz do bonequinho (`UwBqabfIgmkKBSj6580V`, eleven_multilingual_v2, stability 0,45, similarity 0,8, style 0,3), gerada pelo MCP da ElevenLabs em 31/12. Das duas tomadas, entrou a take1 (`voz/take1.mp3`), com os tempos de palavra em `voz/take1-palavras.json`, alinhada por `python3 scripts/alinhar_voz.py take1`: a fala do valor por dia foi cortada (as palavras do fecho levam a origem `take1b`, cópia da take1, para o corte ficar logo depois de "os grandes."), e as outras frases casaram e o vídeo dura 41,5 s. A mixagem tem sidechain e loudnorm a -14 LUFS (resultado: -14,2 LUFS, pico -2,5 dBFS).

## Saídas
- `out/Desafio-30mil-4meses-2027-narrado.mp4`, com a versão só com trilha em `out/Desafio-30mil-4meses-2027-so-trilha.mp4`
- `out/capa.png`
- `out/legenda-instagram.txt`
- `out/marcas-som.txt`
- `out/narracao.txt`
- `out/tabela-30mil-2027.pdf` e `out/tabela-30mil-2027.png` (A4)
