# Bora começar 2027 guardando dinheiro? · R$ 5 mil (Fora Dívida)

Reels 9:16 (1080×1920, 30 fps, 44,6 s), no mesmo esquema do "Dia 1 de 2027" (`video/fora-divida-dia1-2027/`, de onde o projeto foi copiado).

## Roteiro
1. **Gancho:** calendário de 31 DEZ para 1º JAN. "Bora começar dois mil e vinte e sete guardando dinheiro?"
2. "Eu criei essa tabela aqui pra guardar cinco mil reais. São cem quadradinhos, do um ao cem."
3. "Você começa com um real. Guardou, pintou." A caneta pinta o 1 e entra o "R$ 1 ✓".
4. **Estratégia:** "No começo, guarda os valores pequenos." Os quadradinhos de 2 a 30 se pintam em ordem. "Sobrou dinheiro? Pinta um dos maiores." A caneta vai até o 100.
5. "Sem pressa, no seu ritmo. Pintou todos, juntou cinco mil e cinquenta reais." O resto se pinta fora de ordem, com o contador "PINTADOS: N DE 100", e entra o total R$ 5.050.
6. "Dá pra começar hoje, com um real."
7. **CTA:** "Se você vai começar dois mil e vinte e sete guardando dinheiro comigo, comenta aqui: esse ano eu vou guardar dinheiro!" Depois vêm o print do perfil, o toque no Seguir e o link da bio, de onde sai a tabela. A fala do link foi regravada à parte (`voz/take1-link.mp3`, 51 créditos): "Clica em seguir. No link da bio, você pega essa tabela de cinco mil." (cena `link`, emendada pelo 4º campo de `voz/take1-palavras.json`).
8. **Fecho:** "Bora juntos? Vamos começar dois mil e vinte e sete guardando dinheiro!"

Não mostra preço, datas nem valor por dia.

## Tabela
100 quadradinhos do R$ 1 ao R$ 100 (R$ 5.050), sem datas: `out/tabela-5mil-comecando-com-1.pdf` (A4, 1 página) e `.png`.

## Voz e áudio
A narração usa a voz do bonequinho (`UwBqabfIgmkKBSj6580V`) numa tomada única (`voz/take1.mp3`, 654 créditos), alinhada pelos tempos de palavra (`python3 scripts/alinhar_voz.py take1`). A trilha é original (`python3 scripts/trilha.py`) e a mixagem fica em -14 LUFS.

## Saídas
`out/Bora-Comecar-2027-5mil-narrado.mp4`, `out/capa.png`, `out/legenda-instagram.txt`, `out/marcas-som.txt`.
