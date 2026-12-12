# Projeto: "As duas vidas do Lucas" — vídeos sobre vape

## O que é
Série de vídeos curtos para Instagram Reels e TikTok sobre os efeitos do vape.
Cada vídeo é narrado e conta uma história curta, traz um dado real e termina com um CTA para o link da bio.
No link da bio tem uma landing page com um manual gratuito para parar de usar vape.

Objetivo do perfil: informar sem sermão e levar quem quer parar até a landing page.
Tom: próximo, com humor leve e identificação. Nada de terror, julgamento ou imagens chocantes.

## Formato técnico
- Vertical 9:16, 1080x1920, 30 fps, MP4 (H.264 + AAC)
- Duração: 30 a 45 segundos (definida pelo tamanho da narração + 1s de respiro no final)
- Ferramenta: Remotion (React). Cada episódio é uma composition separada.
- Todo episódio tem narração. As legendas na tela acompanham a narração palavra por palavra, porque muita gente assiste sem som.
- Áreas seguras do Reels: nada de texto importante nos 250 px do topo nem nos 400 px de baixo, e deixe 120 px de margem à direita (botões do app).

## Narração
- Gerada com `edge-tts` (Python, gratuito): `pip install edge-tts`
- Vozes:
  - Narrador: `pt-BR-AntonioNeural`, rate `+8%` (ritmo de Reels, sem ficar corrido)
  - Bia (falas marcadas com **Bia:**): `pt-BR-FranciscaNeural`
- Crie `scripts/narrar.py`, que:
  1. lê os roteiros de `roteiros/epXX.md`, onde cada linha é uma fala com o nome da voz;
  2. gera um MP3 por fala e junta tudo em `public/audio/epXX.mp3`, com 0,3s de pausa entre as falas;
  3. salva os tempos de cada palavra (WordBoundary do edge-tts) em `public/audio/epXX.json`.
- No Remotion, use `calculateMetadata` para que a duração do episódio venha do áudio. As cenas e as legendas usam os tempos do JSON.
- Legendas: no máximo 4 palavras por vez, com a palavra que está sendo falada destacada em amarelo (#FFC857).
- Música de fundo opcional em `public/audio/musica.mp3`, com volume 0.08 enquanto tem narração.
- Se no futuro a narração for trocada por ElevenLabs ou por voz gravada, basta substituir o MP3 e o JSON, sem mexer nos episódios.

## Comandos
- `python scripts/narrar.py ep01`: gera a narração e os tempos de um episódio
- `npm run dev`: abre o Remotion Studio para pré-visualizar
- `npx remotion render EpXX out/epXX.mp4`: renderiza um episódio
- `npx remotion still EpXX out/epXX-capa.png --frame=30`: gera a capa

## Estrutura de pastas
```
roteiros/        ep01.md, ep02.md... (texto da narração, uma fala por linha)
scripts/         narrar.py
src/
  personagens/   Lucas.tsx, Bia.tsx (SVG em componentes React, com props de expressão, pose e boca falando)
  cenarios/      Quarto.tsx, Faculdade.tsx, Festa.tsx, Escada.tsx...
  componentes/   SplitScreen.tsx, Legenda.tsx, CardDado.tsx, CTAFinal.tsx, Gancho.tsx
  episodios/     Ep01.tsx, Ep02.tsx...
  dados.ts       banco de dados permitidos (ver abaixo)
public/audio/
out/
```

## Personagens (estilo flat, vetorial, traço simples e consistente)
- **Lucas**: 22 anos, universitário, cabelo castanho curto, moletom. Aparece em duas versões:
  - **Lucas Vape** (lado esquerdo): olheiras leves, postura curvada, sempre com o pod na mão ou no bolso. Paleta fria e dessaturada (cinza-azulado, roxo apagado).
  - **Lucas Livre** (lado direito): a mesma pessoa, postura aberta, mais disposto. Paleta quente e viva (verde-água, amarelo suave).
- **Bia**: amiga dos dois, 23 anos, cabelo cacheado, parou de usar vape antes. Funciona como guia. Quando ela fala, a boca anima (abre e fecha seguindo o áudio).
- Os personagens precisam ser idênticos em todos os episódios: crie uma vez e reutilize, mudando só expressão, pose e acessórios.

## Identidade visual
- Fonte: Montserrat (títulos em ExtraBold, legendas em Bold), legendas com contorno ou caixa para leitura no celular
- Lado Vape: fundo #2E3440 / acentos #7B6D8D
- Lado Livre: fundo #E8F6F3 / acentos #2BB673 e #FFC857
- Cards de dado: fundo branco, número grande, fonte pequena embaixo
- Divisória do split screen: linha vertical branca com o rótulo "COM VAPE | SEM VAPE" no topo

## Estrutura de todo episódio
1. **Gancho (0–3s)**: a primeira frase da narração aparece grande na tela. Precisa prender sozinha.
2. **Duas vidas**: split screen com o mesmo momento vivido pelos dois Lucas. As cenas trocam no ritmo da narração (use os tempos do JSON).
3. **Dado**: card com um dado do `dados.ts` e a fonte em letra pequena, na tela enquanto a narração fala dele.
4. **CTA final**: tela cheia na paleta do Lucas Livre com o texto
   "Quer parar de usar vape? Manual gratuito no link da bio 👆" e o @ do perfil (`@SEUPERFIL`, que será trocado depois). A última fala da narração é sempre o CTA.

## Regras de conteúdo (obrigatórias)
- Só use números e afirmações que estejam no `dados.ts`, na tela e na narração. Nunca invente estatísticas, porcentagens ou efeitos de saúde.
- Nos roteiros, `{dado:id}` marca onde entra a frase de um dado. O `narrar.py` troca pelo campo `narracao` do dado.
- Se o dado estiver com `confirmar: true`, o `narrar.py` para com um erro e avisa qual dado falta confirmar. Esse episódio não é renderizado até o dado ser confirmado.
- Não mostre nem cite marcas reais de vape. O pod é genérico.
- Não glamourize: nada de nuvens de vapor "estilosas", câmera lenta ou cenas que façam o vape parecer legal.
- Não mostre personagens menores de idade.
- Nada de prometer cura ou resultado garantido. O tom é "dá pra parar e tem ajuda".

## dados.ts (banco de dados inicial)
```ts
export const dados = [
  {
    id: "ibge-experimentacao",
    texto: "A experimentação de vape entre estudantes de 13 a 17 anos quase dobrou: de 16,8% em 2019 para 29,6% em 2024",
    narracao: "No Brasil, quase três em cada dez estudantes de 13 a 17 anos já experimentaram vape.",
    fonte: "IBGE, PeNSE 2024",
    confirmar: false,
  },
  {
    id: "proibicao",
    texto: "A venda de cigarro eletrônico é proibida no Brasil desde 2009",
    narracao: "E detalhe: a venda de vape é proibida no Brasil desde 2009.",
    fonte: "Anvisa",
    confirmar: false,
  },
  {
    id: "custo-anual",
    texto: "Gastando R$ [VALOR] por semana, são R$ [VALOR x 52] por ano",
    narracao: "em um ano, foram [VALOR x 52] reais.",
    fonte: "Cálculo do perfil",
    confirmar: true, // preencher o valor médio gasto por semana
  },
  {
    id: "nicotina-dependencia",
    texto: "[Dado sobre nicotina e dependência]",
    narracao: "[Frase falada sobre nicotina e dependência]",
    fonte: "INCA",
    confirmar: true,
  },
  {
    id: "aerossol",
    texto: "[Dado sobre substâncias tóxicas no aerossol do vape]",
    narracao: "[Frase falada sobre o que tem no aerossol]",
    fonte: "INCA / Ministério da Saúde",
    confirmar: true,
  },
];
```

## Primeiro lote: episódios 1 a 5
Salve cada narração em `roteiros/epXX.md`. As indicações de cena dizem o que aparece na tela durante cada trecho.

### Ep01 — "Só no rolê"
**Narração:**
> Ninguém começa achando que vai viciar.
> O Lucas também não. Foi numa festa da faculdade: um amigo ofereceu, e ele pensou "é só hoje".
> Na semana seguinte, ele já tinha o próprio pod.
> Seis meses depois, o pod não saía mais da mão dele.
> Agora olha o outro Lucas. Ele disse não naquela festa, e a vida seguiu.
> {dado:ibge-experimentacao}
> Se você quer parar, tem um manual gratuito no link da bio.

**Cenas:**
- Gancho: texto grande "Ninguém começa achando que vai viciar."
- Festa: esquerda, Lucas aceita o pod; direita, Lucas recusa e volta pra pista.
- Semana seguinte: esquerda, Lucas compra o próprio pod; direita, Lucas com os amigos.
- Seis meses depois: esquerda, o pod sempre na mão; direita, Lucas jogando bola.
- Card do dado, depois o CTA final.

### Ep02 — "A primeira coisa do dia"
**Narração:**
> O que você pega primeiro quando acorda?
> O Lucas pega o pod. Antes até do celular.
> No café, ele fica inquieto e dá uma puxada entre uma mordida e outra.
> E quando percebe que esqueceu o pod em casa, bate o desespero.
> Do outro lado, o Lucas que parou só acorda, toma café e sai.
> Essa urgência tem nome: dependência de nicotina.
> {dado:nicotina-dependencia}
> Se você se viu nessa história, tem um manual gratuito pra parar no link da bio.

**Cenas:**
- Despertador: esquerda, a mão vai direto no pod; direita, Lucas se espreguiça.
- Café: esquerda, Lucas inquieto; direita, Lucas tranquilo.
- Rua: esquerda, Lucas apalpa os bolsos e entra em pânico; direita, Lucas segue normal.
- Card do dado, depois o CTA final.

### Ep03 — "Quanto custou"
**Narração:**
> O Lucas nunca fez essa conta.
> Um pod aqui, outro ali... {dado:custo-anual}
> O Lucas que parou fez a conta e transformou esse dinheiro em outra coisa.
> Um tênis novo. Um show. Uma viagem com os amigos.
> Mesmo valor, duas vidas.
> Quanto você já gastou esse ano?
> Se você quer parar e usar esse dinheiro em outra coisa, o manual gratuito tá no link da bio.

**Cenas:**
- Gancho: texto grande "O Lucas nunca fez essa conta."
- Esquerda: contador de dinheiro subindo semana a semana enquanto pods se acumulam.
- Direita: o mesmo valor vira tênis, ingresso de show e passagem, um por vez, no ritmo da narração.
- Os dois Lucas olham o extrato.
- CTA final.

### Ep04 — "É só vapor"
**Narração:**
> "É só vapor de água."
> Era isso que o Lucas dizia. Até a Bia mostrar o que tem de verdade naquela nuvem.
> **Bia:** Não é só vapor, Lucas.
> {dado:aerossol}
> Enquanto isso, o Lucas que parou só respira, sem pensar no que tá colocando pra dentro.
> Se você quer parar, começa pelo manual gratuito no link da bio.

**Cenas:**
- Gancho: Lucas Vape fala a frase com confiança, em texto grande.
- Bia aparece com uma "lupa" e a nuvem vira ícones simples (gota, átomo, alerta), sem imagem chocante.
- Card do dado.
- Direita: Lucas Livre respirando ar puro numa janela.
- CTA final.

### Ep05 — "Eu paro quando quiser"
**Narração:**
> O Lucas disse que parava quando quisesse. Isso foi há dois anos.
> Toda semana era "segunda eu paro". E toda segunda passava.
> O outro Lucas também achou difícil. Mas fez diferente: escolheu um dia, montou um plano e começou a contar.
> Um dia. Uma semana. Um mês. Três meses.
> **Bia:** Parar sozinho é difícil. Com um plano, fica mais fácil.
> O primeiro passo tá no manual gratuito do link da bio.

**Cenas:**
- Gancho: texto grande "Eu paro quando quiser."
- Esquerda: calendário passando, com "segunda eu paro" riscado toda semana.
- Direita: contador "dias sem vape" subindo em sincronia com "um dia, uma semana, um mês, três meses".
- Bia fala olhando pra câmera.
- Card do dado `proibicao` no canto, sem narração, durante a fala da Bia.
- CTA final.

## Como trabalhar neste projeto
1. Comece pelo `narrar.py` e gere a narração do Ep01. Depois faça os componentes reutilizáveis (Lucas, Bia, SplitScreen, Legenda, CardDado, CTAFinal) e mostre um frame de teste.
2. Faça um episódio por vez: narração, animação, render. Confira o resultado antes de passar para o próximo.
3. Antes de entregar, confira: legendas sincronizadas com a voz, legíveis no celular e dentro das áreas seguras; duração entre 30 e 45s; nenhum dado com `confirmar: true` no áudio ou na tela.

## Notas do ambiente (cloud)
- O host do edge-tts (`speech.platform.bing.com`) **não está liberado** na rede do ambiente `dme-all-contents` (o usuário recusou liberar). O `narrar.py` tenta o edge-tts e, se não conectar, usa a ElevenLabs (Guilherme no narrador, Pri na Bia), com o mesmo formato de MP3 + JSON.
- `--motor rascunho` gera silêncio com tempos estimados, só para montar e testar a animação. **Nunca publicar** um vídeo com `"motor": "rascunho"` no JSON.
- O projeto fica em `video/duas-vidas-lucas/`; os comandos rodam de dentro dessa pasta.
