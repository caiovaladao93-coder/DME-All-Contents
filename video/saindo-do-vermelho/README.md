# Saindo do Vermelho · série em 2 partes (TikTok e Reels)

São dois vídeos verticais (1080×1920, 30 fps, H.264) do perfil **"Saindo do Vermelho"**, sem marca DME, para pessoas de 35 a 55 anos que querem sair das dívidas. A história é ilustrativa.

| Arquivo | Duração | Conteúdo |
|---|---|---|
| `out/video1_parte1.mp4` | 49,8 s | "Ele pagava a fatura todo mês e a dívida só crescia" |
| `out/video2_parte2.mp4` | 42,7 s | "O que ele fez para sair da bola de neve" |
| `out/*_fundo-liso.mp4` | igual | A mesma edição sem os vídeos do Pexels, só com o verde-escuro |
| `out/narracao_parteN.txt` | — | Só o texto falado, com pausas e o tempo de entrada de cada cena |
| `out/capa_parteN.png` | — | Capa 1080×1920: foto do Pexels, faixa verde-escura e o título |
| `out/trilha_parteN.wav` | — | Só a trilha, para mixar com a voz |
| `out/marcas-som_parteN.txt` | — | Tempos de cada cena e de cada frase |
| `out/creditos.txt` | — | Links do Pexels usados |

## Como é feito

1. **Tempos de fala:** `scripts/tempos.py` calcula o tempo de cada palavra a partir do texto da narração, num ritmo médio de conversa de cerca de 165 palavras por minuto, e gera `data/parteN.json`/`.js` e os textos de narração. Tudo é sincronizado com esses tempos: as legendas palavra por palavra, os títulos e as animações.
2. **Camada de texto e gráficos:** `parteN.html` com `motor.js` (Bricolage Grotesque e Source Sans 3), renderizada com fundo transparente: `ALPHA=1 node render.js parte1.html out/camada_parte1.mov 1080 1920 30 49.833`.
3. **Trilha:** `scripts/trilha.py` é original (numpy): piano, pad e pulso a 84 BPM, já em nível de fundo (-24 LUFS).
4. **Composição:** `scripts/compor.py 1|2` corta cada vídeo do Pexels pelo tempo da cena, aplica o zoom lento de 100% a 108% e a camada `#0E3B2C` (58–64%), coloca o texto por cima e junta a trilha.

Paleta: `#0E3B2C`, `#FBFAF6`, `#C8372D`/`#E0533F` (dívida), `#5FD39A` (solução) e `#F4C95D` (destaques).

**Áreas seguras:**

- O texto fica entre x=90 e x=930, sem nada nos 150 px da direita.
- Nada importante fica abaixo de y=1670. As legendas ficam em y≈1430–1540, e o rodapé pequeno em y≈1612.
- O selo "PARTE N" fica fixo no alto, à esquerda.

## Quando a voz for gravada

Os tempos foram estimados. Com a voz gravada (ou gerada), siga estes passos:

1. Meça o início e o fim de cada frase.
2. Atualize os tempos em `scripts/tempos.py` (ajuste `CPS` e as pausas) ou direto em `data/parteN.json`.
3. Renderize a camada de novo e rode `compor.py`.
4. Na mixagem, coloque a voz por cima da trilha, que já está baixa, e normalize em -14 LUFS.

## Decisões em relação ao briefing

- **Linhas de texto:** para respeitar "no máximo 2 linhas curtas" com títulos de 80 px ou mais, alguns textos viraram um selo mais um título de 2 linhas:
  - "ROTATIVO =" + "um dos juros mais caros do país."
  - "POR LEI" virou "Por lei, juros + encargos do rotativo" e depois "até 100% da dívida original."
  - "NA PARTE 2" + "como ele parou a bola de neve."
- **Tabela da parte 2:** é um gráfico, então os números usam 40 px para caber 4 colunas em 840 px.
- **Ordem na cena 4 da parte 2:** a tabela primeiro se ordena pelo **maior valor** (empréstimo no topo) e depois pelos **juros**, com o cartão subindo para o 1º lugar. Assim a mudança de ordem fica visível.
