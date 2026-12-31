# Desafio R$ 30 mil em 4 meses (janeiro a abril de 2027)

Reels 9:16 (1080×1920, 30 fps, cerca de 47,7 s) do perfil **Fora Dívida**. O corpo segue o formato clássico dos desafios (projeto copiado do `desafio-10mil-2027`), e o fecho acontece **sobre o print do perfil** (`assets/perfil.jpg`, enviado pelo usuário em 31/12).

## A conta
- 100 quadradinhos **de 6 em 6 reais**, de R$ 6 a R$ 600 (`VAL(n) = 6n`), que somam **R$ 30.300**.
- Janeiro a abril de 2027 tem 120 dias, o que dá cerca de R$ 250 por dia (R$ 252,50).

## Fecho (cena `cta`)
1. "Gostou? Comenta eu topo aqui embaixo.": balão "comenta EU TOPO", circulado.
2. "E salva esse vídeo.": botão "Salva esse vídeo", circulado.
3. "Agora vem aqui no meu perfil.": o print sobe com o título "Vem pro meu perfil".
4. "Clica em seguir pra não perder nada.": zoom no print, círculo e toque no Seguir, que vira "Seguindo ✓".
5. "E no link da bio, você pega essa tabela, pronta pra imprimir.":
   - círculo e toque no link;
   - marca-texto em "Clique no Link e Baixe a Tabela!";
   - a tabela de 30 mil (`assets/t30.png`) sai do link.

## Voz (pendente)
Os créditos da ElevenLabs acabaram (renovam por volta de 13/01/2027). Por isso a versão atual, `out/Desafio-30mil-4meses-2027-sem-voz.mp4`, usa os **tempos estimados** de `scripts/tempos.py`. O texto para gravar está em `out/narracao.txt`.

Com a voz pronta:
1. Salve a gravação em `voz/take1.mp3`. Se ela vier da ElevenLabs, salve também os tempos de palavra em `voz/take1-palavras.json`.
2. Rode `python3 scripts/alinhar_voz.py take1`.
3. Exporte de novo os eventos (`window.__events` → `data/eventos.json`).
4. Rode `python3 scripts/trilha.py`.
5. Renderize e faça a mixagem com sidechain e loudnorm a -14.

## Saídas
- `out/Desafio-30mil-4meses-2027-sem-voz.mp4`
- `out/capa.png`
- `out/legenda-instagram.txt`
- `out/marcas-som.txt`
- `out/narracao.txt`
- `out/tabela-30mil-2027.pdf` e `out/tabela-30mil-2027.png` (A4)
