# Teste do Instagram · "Quanto dá do 1 ao 100?" (Fora Dívida)

Reels 9:16 (1080×1920, 30 fps, 29,8 s) para o **Teste do Instagram**, pensado para quem não segue o perfil. É um desafio de conta rápida que leva à tabela de R$ 5 mil começando com R$ 1. O projeto foi copiado de `video/fora-divida-bora-5mil/`.

## Roteiro
1. **Gancho:** "Rápido: quanto dá somar do um ao cem? Três, dois, um…" Na tela, a conta 1 + 2 + 3 + … + 100 = ? e uma contagem regressiva.
2. **O truque:** "Um mais cem, cento e um. Dois mais noventa e nove, cento e um." As linhas ligam 1 ao 100 e 2 ao 99, com a etiqueta 101. Em "São cinquenta pares de cento e um: cinco mil e cinquenta", as metades da grade piscam e entra o 5.050.
3. **A virada:** "Agora imagina que cada número é um depósito em reais. Guardou, pintou." A caneta pinta o 37 como exemplo.
4. "Começa com um real. Sobrou dinheiro? Pinta um dos maiores." A caneta pinta o 1 e depois o 100.
5. "Pintou todos, juntou cinco mil e cinquenta reais." A grade se enche, com o contador, e entra o total R$ 5.050.
6. **CTA:** "Segue o perfil, e no link da bio você pega essa tabela de cinco mil." Aparece o print do perfil com o toque no Seguir e no link, de onde sai a tabela.
7. **Loop:** "E aí, quanto você chutou? Comenta aqui!" A conta volta, com o comentário de exemplo "eu chutei 3.000!".

Não mostra preço nem valor por dia.

## Voz e áudio
A narração usa a voz do bonequinho numa tomada única (`voz/take1.mp3`, 478 créditos), alinhada por `python3 scripts/alinhar_voz.py take1`. A trilha é original (`python3 scripts/trilha.py`) e a mixagem fica em -14 LUFS.

## Saídas
`out/Teste-Soma-1-ao-100-5mil-narrado.mp4`, `out/capa.png`, `out/legenda-instagram.txt` e a tabela `out/tabela-5mil-comecando-com-1.pdf`, que é a mesma do Bora 5 mil.
