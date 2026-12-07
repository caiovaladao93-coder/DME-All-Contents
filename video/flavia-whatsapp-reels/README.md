# Flávia Valadão · conversa no WhatsApp (Reels, 27 s)

Reels 9:16 (1080×1920, 30 fps) em **HTML determinístico + Playwright** (`video.html` e `render.js`). Um iPhone entra na tela com o WhatsApp aberto no celular da Flávia, e as mensagens chegam na ordem e com o texto exatos pedidos pela cliente.

| Tempo | O que acontece |
|---|---|
| 0–1 s | O iPhone entra com mola; depois a câmera se aproxima devagar |
| 1,1 s | "digitando..." da cliente |
| 2,1 s | Cliente: "Flávia, me ajuda!" |
| 4,3 s | Cliente: "Aluguei esse espaço que era um antigo curso preparatório" |
| 5,5 s | Cliente: mensagem de vídeo (miniatura 9:16, ▶ 0:18) |
| 6,6–7,6 s | Zoom para dentro da mensagem de vídeo |
| 7,6–13,4 s | Trecho do vídeo do antes em tela cheia (1,0 a 6,8 s do original) |
| 13,4–14,3 s | Zoom de volta para a conversa |
| 14,8–16,0 s | A Flávia digita e envia "Como posso te ajudar?" |
| 19,2 s | Cliente: "Quero transformá-lo em uma academia de beleza, que também servirá para atender meus clientes, e estou com um orçamento enxuto." |
| 22,5–23,4 s | A Flávia digita e envia "Beleza!" |

- **iPhone:** redesenhado em vetor (CSS) a partir do mockup enviado (`assets/original/iphone.png`), com as mesmas proporções, a moldura titânio, a Dynamic Island, o status 9:41 e os botões laterais. A imagem original tem só ~300 px de largura e ficaria borrada em 1080p. O upscaler da Runway não está disponível no plano atual da conta.
- **Vídeo do antes:** `assets/original/video-antes.mp4`. Os quadros extraídos ficam em `assets/antes/` (30 fps, 1080 px, nitidez leve).
- **Som:** só nas mensagens (`scripts/sons.py`), sintetizado e original, sem usar o som do WhatsApp: um "pop" para as recebidas e um "plim" para as enviadas. Marcas em `out/marcas-som.txt`.
- **Render:** `node render.js video.html out/flavia-whatsapp-mudo.mp4 1080 1920 30 27` (cerca de 3 min), depois `python3 scripts/sons.py` e o mux do ffmpeg para `out/Flavia-WhatsApp-Reels.mp4`.

## Finalização (8,5 s) · `out/Flavia-Finalizacao.mp4`

O conceito é **"do traço ao espaço"**: a logo nasce como um desenho de projeto de interiores. A versão emendada com a conversa é `out/Flavia-WhatsApp-Reels-completo.mp4` (35,5 s).

| Tempo | O que acontece |
|---|---|
| 0–0,8 s | Aparece uma grade de prancha em bronze sobre o marfim |
| 0,5–2,2 s | Surgem as cotas ("FACHADA · ESC. 1:50", "PÉ-DIREITO") e a casa da logo é desenhada a lápis, grande e no centro; a chaminé encaixa no fim |
| 1,7–3,2 s | Um croqui do interior aparece dentro da casa (sofá, luminária pendente, planta) e some |
| 2,8–3,6 s | A casa encolhe e desliza até o lugar dela na logo |
| 3,3–5,3 s | A divisória cresce, o nome "FLÁVIA VALADÃO · Interiores" é revelado e a moldura arredondada é traçada como o perímetro de um ambiente |
| 5,6–8,5 s | A frase "Quer *adaptar* seu espaço?" (Cormorant) entra; o botão verde "Clique no link da bio! ↑" (Manrope) pulsa, com a seta apontando para cima |

- **Logo:** a casa, a divisória e a moldura são vetores com a geometria medida na logo original (`assets/marca/logo-original.jpg`). O nome é a própria logo, convertida em PNG transparente (`assets/marca/texto.png`).
- **Som:** `scripts/sons_finalizacao.py`, original: traço de lápis, um "tic" na chaminé, um acorde suave de piano quando a marca se completa e um "pop" no botão.
