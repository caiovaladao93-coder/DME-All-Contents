# Fora Dívida · "Dia 1 de 2027" (série Desafio ao vivo, ep. 1)

Reels 9:16 (1080×1920, 30 fps, 40,1 s; v2) para postar em 1º/01/2027. É o episódio 1 da série "Desafio ao vivo": o bonequinho começa a tabela de R$ 10 mil marcando o quadradinho de **R$ 1**.

A **tabela nova** tem 143 quadradinhos, do R$ 1 ao R$ 143, numa grade de 11 × 13, e soma **R$ 10.296**. Não é a tabela de R$ 2 a R$ 200 do kit, e não repete a tabela 1–141 da referência. O vídeo não fala de preço nem de valor por dia.

## Roteiro (v2, com o gancho e o fecho revistos pelo usuário)
1. **Gancho:** calendário de 31 DEZ para 1º JAN. "Hoje é dia um. Que tal começarmos dois mil e vinte e sete guardando dez mil reais?" (abertura regravada à parte em `voz/take1-intro.mp3` e emendada à take1)
2. **A tabela:** "Eu vou começar com essa tabela aqui. São cento e quarenta e três quadradinhos, e você começa com um real."
3. **R$ 1:** "Hoje eu vou pintar o um. Guardei um real, pintei." A caneta pinta o 1 e entram o destaque "R$ 1 ✓" e o contador "MARCADOS: 1 DE 143".
4. **Virada:** "Não precisa começar grande. Precisa começar hoje."
5. **Série:** "Vou postar aqui cada quadradinho que eu marcar. Amanhã eu volto e marco o dia dois."
6. **Comentário:** "Se esse ano vai ser diferente pra você, comenta aqui: esse ano vai ser diferente!"
7. **Perfil, Seguir e link:** "… e no link da bio, você pega essa tabela e começa hoje."
8. **Fecho:** "Bora juntos? Vamos começar dois mil e vinte e sete guardando dinheiro!", em tela cheia com o bonequinho comemorando.

A v1, com outra fala e 37,4 s, ficou em `out/Dia-1-de-2027-v1-narrado.mp4`, com a voz em `voz/v1/`.

## Voz e áudio
- **Voz:** bonequinho (`UwBqabfIgmkKBSj6580V`), take1, em tomada única (629 créditos; a v1 custou 549).
- **Tempos de palavra:** vieram da própria geração, em `voz/take1-palavras.json`. O alinhamento é feito por `python3 scripts/alinhar_voz.py take1`.
- **Trilha:** `scripts/trilha.py`.
- **Mixagem:** -14 LUFS.

## Saídas
- `out/Dia-1-de-2027-10mil-com-R1-narrado.mp4`
- `out/capa.png`
- `out/legenda-instagram.txt`
- `out/tabela-10mil-comecando-com-1.pdf` (A4, uma página) e o `.png`, gerados por `node scripts/exportar.js`.
