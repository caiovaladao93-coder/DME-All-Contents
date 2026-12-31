# Fora Dívida · Virada 2027 ("Hoje é dia 31")

Reels de teste 9:16 (1080×1920, 30 fps, 48,9 s) para postar em **31/12/2026**. A urgência vem da data: "amanhã é o primeiro quadradinho". O vídeo **não fala de preço nem de promoção** (pedido do usuário). Usa o projeto `desafio-30mil-2027` v2 como base e junta três partes de outros vídeos:
- o calendário do `desafio-50mil-2027`, que vira de 31 DEZ para 1º JAN no "Amanhã";
- o corpo do vídeo de 10 mil que viralizou (100 quadradinhos de 2 em 2, R$ 10.100);
- as miniaturas das tabelas de **2, 5, 10 e 20 mil**, que são as que estão na página do link.

## Roteiro
1. **Gancho e CTA no início:** "Hoje é dia 31. Amanhã já é 2027. A tabela pra começar tá no link da bio. Olha como funciona." Entram o botão "Tabela no LINK DA BIO" e o selo fixo "TABELA NO LINK DA BIO ↑".
2. **Tabela, depósito, soma e ordem:** o texto é o do vídeo de 10 mil.
3. **As metas:** "E tem tabela de dois, cinco, dez e vinte mil. Escolhe a sua hoje, e amanhã você marca o primeiro quadradinho."
4. **Fecho:** "Gostou? Comenta eu vou, se você começa comigo amanhã." Depois vêm o print do perfil, o Seguir (que vira "Seguindo ✓") e o toque no link da bio, de onde sai a tabela.

## Voz e áudio
- **Voz:** bonequinho (`UwBqabfIgmkKBSj6580V`, eleven_multilingual_v2). Das 2 tomadas, entrou a take1 (`voz/take1.mp3` + `voz/take1-palavras.json`), alinhada por `python3 scripts/alinhar_voz.py take1`; as 23 frases casaram.
- **Trilha:** `scripts/trilha.py`.
- **Mixagem:** -14,1 LUFS.
- **Eventos e capa:** `node scripts/exportar.js $PWD` grava `data/eventos.json` e `out/capa.png`.

## Saídas
- `out/Virada-2027-Fora-Divida-narrado.mp4`
- `out/capa.png`
- `out/legenda-instagram.txt`
- `out/marcas-som.txt`
