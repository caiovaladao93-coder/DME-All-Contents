# Desafio R$ 10 mil · versão "alcance" (teste para não seguidores) · Fora Dívida

Reels 9:16 de 28 s (1080 × 1920, 30 fps, HTML + Playwright), uma versão diferente do `desafio-10mil-2027` para o teste do Instagram que só aparece para quem não segue o perfil.

- **Gancho de curiosidade no quadro 0:** "ESSA FOLHA VALE R$ 10.100", com a folha já na tela.
- **Quebra de objeção:** "Guardar quase R$ 1.700/mês?", com um risco vermelho e o carimbo "NÃO PRECISA!".
- **Demonstração com câmera:** um zoom vai até cada quadradinho e o marca-texto pinta 96, depois 2 (dia apertado) e depois 200 (sobrou dinheiro), com a etiqueta "+ R$" e o contador "Já guardei".
- **Time-lapse:** os meses passam de JANEIRO a JUNHO, a folha fica verde e o contador vai até R$ 10.100, com confete.
- **CTA:** o bonequinho aparece com "+ Seguir" (pra começar comigo em janeiro), "Salva esse vídeo" e "tabela pra imprimir no LINK DA BIO", com uma seta.
- **Legendas:** palavra por palavra, com os tempos reais da voz.

**Voz:** bonequinho (`UwBqabfIgmkKBSj6580V`, eleven_multilingual_v2, MCP da ElevenLabs). Foi usada a take1 (25,3 s), escolhida em `voz/escolha.txt`; os tempos de palavra estão em `voz/take1-palavras.json`. A boca do boneco segue o volume da voz.

**Trilha:** original, a 110 BPM, com efeitos nos eventos (`scripts/trilha.py`), respiro antes de "Pintou todos?" e ducking sob a voz. Volume final de -14 LUFS.

**Regerar:**
1. `python3 scripts/gerar.py`: gera o `video.html` e o `data/eventos.json` a partir de `scripts/modelo.html` e dos tempos da voz.
2. `node render.js video.html out/mudo.mp4 1080 1920 30 28`
3. `python3 scripts/trilha.py`
4. Mixagem com ffmpeg: voz em 0,3 s, sidechain e loudnorm I=-14 TP=-1.5.

**Saídas:** `out/Desafio-10mil-Alcance-narrado.mp4`, `out/capa.png`, `out/marcas-som.txt` e `out/legenda-instagram.txt`.
