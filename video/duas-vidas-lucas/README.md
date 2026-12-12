# As duas vidas do Lucas — vídeos sobre vape

Série de Reels/TikTok (9:16, 30 fps, Remotion). Regras completas em `CLAUDE.md`.

## Comandos (de dentro desta pasta)
- `python scripts/narrar.py ep01` — narração e tempos (`--motor edge|eleven|rascunho`)
- `npm run dev` — Remotion Studio
- `npx remotion render Ep01 out/ep01.mp4` — render
- `npx remotion still Ep01 out/ep01-capa.png --frame=30` — capa
- `npx remotion still Teste out/testes/teste.png` — folha de personagens

## Estado
| Ep | Roteiro | Narração | Animação | Bloqueio |
|---|---|---|---|---|
| 01 | ok | **rascunho (sem voz)** | ok | voz: edge-tts bloqueado na rede e chave ElevenLabs inválida |
| 02 | ok | — | — | dado `nicotina-dependencia` com `confirmar: true` |
| 03 | ok | — | — | dado `custo-anual` com `confirmar: true` (valor por semana) |
| 04 | ok | — | — | dado `aerossol` com `confirmar: true` |
| 05 | ok | — | — | pronto para narrar (usa `proibicao`, confirmado) |

## Estrutura
- `src/personagens/` Lucas (versões vape/livre), Bia (boca 0..1), Amigo (figurantes adultos), `corpo.tsx` (esqueleto e poses)
- `src/cenarios/` Festa, Quarto, Faculdade, Campo
- `src/componentes/` SplitScreen, Legenda, Gancho, CardDado, CTAFinal, Troca, Chip
- `src/narracao.ts` formato do JSON + `calculateMetadata` (duração = áudio + 1 s)
