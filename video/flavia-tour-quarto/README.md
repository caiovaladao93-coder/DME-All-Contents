# Flávia Valadão · tour pelo quarto (Reels, 32 s + finalização)

Reels 9:16 (1080×1920, 30 fps) que leva o cliente para **dentro do quarto**, como se a câmera estivesse andando pelo ambiente. Usa só os 5 renders enviados (`assets/original/`), sem gerar nem alterar o conteúdo das imagens.

## Como a câmera funciona (`scripts/camera.py`)

- **Olhar para os lados:** cada render vira uma câmera virtual. O giro de uma câmera (yaw/pitch) é exatamente uma homografia `H = K_render · R · K_saída⁻¹`, então a perspectiva fica correta e as linhas continuam retas, como numa câmera real girando.
- **Andar para frente:** é uma aproximação, feita aproximando a distância focal em direção ao ponto de fuga.
- **Sem bordas vazias:** a cada quadro, a distância focal mínima é calculada para o quadro inteiro caber dentro do render.
- **Giros rápidos:** têm desfoque de movimento real (subquadros com obturador de 180°) e o corte acontece no meio do giro.
- **Passagens entre pontos de vista:** são dissoluções com as duas câmeras em movimento.

| Tempo | Render | O que acontece |
|---|---|---|
| 0–6,3 s | 01 closet | A câmera entra de frente e caminha até o espelho iluminado. Legenda: "Entre e sinta o espaço" |
| 6,3 s | — | Giro rápido para a direita |
| 6,3–12,9 s | 02 corredor | A câmera termina o giro e anda pelo corredor dos armários até a cama. Legenda: "Marcenaria sob medida" |
| 11,9–12,9 s | 02 → 03 | Dissolução andando para frente |
| 12,4–19,9 s | 03 de frente | Aproxima da cama e olha para o estudo e as prateleiras. Legenda: "Painel em madeira e luz indireta" |
| 18,9–19,9 s | 03 → 04 | Dissolução para o outro ângulo |
| 19,4–25,6 s | 04 | Panorâmica: estudo → muxarabi → cama → arandela. Legenda: "Muxarabi que divide sem fechar" |
| 25,6 s | — | Giro rápido para a direita |
| 25,6–32 s | 05 | Do lado do muxarabi: cama e armários; recua e some no marfim. Legenda: "Cada canto com uma função" |
| 32–40,6 s | — | Finalização da marca (`../flavia-whatsapp-reels/out/Flavia-Finalizacao.mp4`) |

- **Legendas:** Cormorant (título) e Manrope (chamada), em marfim sobre um degradê suave, só com o que se vê no render.
- **Som:** `scripts/trilha.py`, original: piano a 80 BPM em Ré maior, pad, textura, dois sopros discretos nos giros e um acento ao chegar no quarto. Marcas em `out/marcas-som.txt`.

## Gerar

```
pip install opencv-python-headless
python3 scripts/camera.py            # out/tour-mudo.mp4 (~4 min)
python3 scripts/camera.py 1.5,9,20   # só quadros de teste em out/testes/
python3 scripts/trilha.py            # trilha, mux e versão completa com a finalização
```

## Saídas

- `out/Flavia-Tour-Quarto.mp4` (32 s)
- `out/Flavia-Tour-Quarto-completo.mp4` (40,6 s, com a logo e "Clique no link da bio!")
- `out/capa.png`
