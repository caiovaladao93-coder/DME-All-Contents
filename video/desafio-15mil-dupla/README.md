# Fora Dívida · Desafio R$ 15 mil a dois

Reels 9:16 (1080×1920, 30 fps, 45,4 s), feito a partir do formato "desafio em dupla" de uma referência do usuário. O texto, a arte e os valores são próprios.

A ideia é uma tabela só para duas pessoas, cada uma com uma cor: **verde** para você e **amarelo** para quem guarda com você. São 176 quadradinhos, do R$ 1 ao R$ 176, que somam **R$ 15.576**. O vídeo não fala de preço nem de valor por dia.

## Roteiro
1. **Gancho:** "Bora juntar quinze mil reais a dois? Começando com um real." Sem CTA no início (retirado a pedido do usuário); o selo "TABELA NO LINK DA BIO ↑" só aparece no fecho.
2. **A dois:** "Sozinho parece muito, mas a dois fica leve." A grade 11 × 16 aparece na tela.
3. **As cores:** "Você guardou quarenta? Pinta o quarenta de verde. Quem tá com você guardou cem? Pinta o cem de amarelo."
4. **Os dois juntos:** "Cada um no seu ritmo, mas a tabela é uma só." A tabela se enche nas duas cores e mostra o total de R$ 15.576.
5. **O carimbo:** "Sozinho dá preguiça. A dois, um lembra o outro." Entra o carimbo JUNTOS.
6. **A dica:** conta separada, que os dois consigam acompanhar.
7. **CTA:** "Marca aqui quem vai guardar com você", com dois comentários de exemplo. Depois vêm o print do perfil (`assets/perfil.jpg`, versão nova com a bio "Pegue a Sua Tabela Aqui"), o toque no Seguir e o toque no link da bio, de onde sai a tabela a dois.

## Voz e áudio
- **Voz:** bonequinho (`UwBqabfIgmkKBSj6580V`), take1.
- **Tempos de palavra:** vêm de uma transcrição na ElevenLabs (Scribe), salva em `voz/take1-palavras.json`. O alinhamento é feito por `python3 scripts/alinhar_voz.py take1`.
- **Trilha:** `scripts/trilha.py`.
- **Mixagem:** -14 LUFS.

## Tabela (produto na Cakto)
- `tabela.html` gera `out/tabela-15mil-a-dois.pdf` (A4, uma página) e o `.png` com `node scripts/exportar.js`.
- No Google Drive (leitura por link, para a entrega da Cakto): https://drive.google.com/file/d/1yJ4lI_DxUT95wtqY16QRzKyGLVQ9oTlj/view
- O mesmo comando gera a miniatura do vídeo, os eventos de som e a capa.

## Saídas
- `out/Desafio-15mil-a-dois-narrado.mp4`
- `out/capa.png`
- `out/legenda-instagram.txt`
- `out/tabela-15mil-a-dois.pdf`
