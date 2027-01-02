# Teste do Instagram · "Você tem R$ 1?" (Fora Dívida)

Reels 9:16 de 28,8 s para não seguidores. Gancho de barreira zero: "Se você tem um real, você já pode começar isso hoje." A moeda de R$ 1 cai na tela e depois voa até o primeiro quadradinho da tabela de R$ 5 mil que começa com R$ 1 (100 quadradinhos, do R$ 1 ao R$ 100, R$ 5.050). Em seguida: hoje R$ 1, amanhã R$ 2, depois o que der, sobrou? um dos maiores; total R$ 5.050 "começando com R$ 1"; comentário "eu tenho um real!"; print do perfil com toque no Seguir e link da bio. Sem preço, sem valor por dia.

- Voz do bonequinho (`UwBqabfIgmkKBSj6580V`), tomada única `voz/take1.mp3` (443 créditos), tempos de palavra em `voz/take1-palavras.json`.
- Gerar: `python3 scripts/alinhar_voz.py take1` → `node render.js video.html out/mudo.mp4 1080 1920 30 28.82` → `node scripts/exportar.js` → `python3 scripts/trilha.py` → mixagem ffmpeg (-14 LUFS).
- Saídas: `out/Teste-Voce-Tem-1-Real-5mil-narrado.mp4`, `out/capa.png`, `out/legenda.txt`.
