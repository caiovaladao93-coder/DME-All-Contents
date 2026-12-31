# Kit Desafios 2027 · Fora Dívida

Pacote para vender ou entregar: **planilha inteligente** + **4 tabelas para imprimir**.

| Desafio | Quadradinhos | Período (2027) | Total | Por dia |
|---|---|---|---|---|
| R$ 2 mil em 2 meses | 63 (de 1 a 63) | jan–fev (59 dias) | R$ 2.016 | ~R$ 34 |
| R$ 5 mil em 3 meses | 100 (de 1 a 100) | jan–mar (90 dias) | R$ 5.050 | ~R$ 56 |
| R$ 10 mil em 6 meses | 100 (de 2 em 2, R$ 2 a R$ 200) | jan–jun (181 dias) | R$ 10.100 | ~R$ 56 |
| R$ 20 mil em 12 meses | 100 (de 4 em 4, R$ 4 a R$ 400) | jan–dez (365 dias) | R$ 20.200 | ~R$ 55 |

O de 20 mil é novo (só a tabela; o vídeo fica para depois).

## Arquivos
- `Planilha-Inteligente-Desafios-2027.xlsx`: abre no Excel e no Google Planilhas (Arquivo > Importar).
  - **Painel**: como usar, e o resumo dos 4 desafios (meta, já guardei, falta, progresso, situação, link para a aba).
  - **Uma aba por desafio**: datas de início e fim editáveis; **Registro de depósitos** (data, valor com lista dos valores da tabela, observação, conferência que avisa "Repetido", "Não está na tabela" ou "Falta a data"); a **tabela fica verde sozinha** quando o valor é registrado; indicadores (já guardei, falta, progresso com barra, quadradinhos marcados, dias restantes, quanto guardar por dia a partir de hoje, esperado até hoje, situação "No ritmo" / "Abaixo do ritmo" / "Concluído!") e **sugestões** "dia apertado: menor livre" e "dia de salário: maior livre"; quadro **mês a mês** (meta proporcional aos dias, guardado, diferença, status).
  - Fórmulas travadas (proteção sem senha); só as células amarelas são editáveis.
- `tabelas/`: `tabela-2mil-2027.pdf`, `tabela-5mil-2027.pdf`, `tabela-10mil-2027.pdf`, `tabela-20mil-2027.pdf` (A4, 1 página cada).

## Como regenerar
- Planilha: `python3 fonte/planilha.py` (openpyxl). Conferida com recálculo no LibreOffice: 0 erros, e testada com depósitos de exemplo (repetido, fora da tabela, sem data, desafio em andamento).
- Tabela de 20 mil: `fonte/tabela-20mil.html` → PDF pelo Playwright (A4, `printBackground`). As outras vêm de `video/desafio-*/out/`.

## Drive (acesso só para quem tem o link, somente leitura)
- Pasta do kit: https://drive.google.com/drive/folders/1XJ1ZskbS2EqQo1hJPCwyCuQlUPGLGnYg
- Planilha: https://drive.google.com/file/d/1fqfI-BpsCVNpJAXtkMBE1I3cwF2Oxm2F/view?usp=drivesdk
- Tabelas: 2 mil https://drive.google.com/file/d/1cYXv31d_XLvSInOjBYjaC_pZ3qCBEQcs/view · 5 mil https://drive.google.com/file/d/1MAMYL-OxRdrr8HDvCMjNmTWB4BA6yaWb/view · 10 mil https://drive.google.com/file/d/1mONZTz6Nm0DB_-TnpQEBy1qELRaNnyRa/view · 20 mil https://drive.google.com/file/d/1BcKRAJv9ZJlr3RKIPBWrdoqiF_tLMKFw/view

## Capa do produto
- `capa/capa-quadrada.png` (1:1, 2160 × 2160, para a Cakto e o feed) e `capa/capa-4x5.png` (4:5, 2160 × 2700, para o feed do Instagram).
- Montadas em HTML (`capa/capa-*.html`) com as tabelas reais e uma captura da planilha com depósitos de exemplo (selo "imagem ilustrativa"). Para regerar: abrir no Playwright a 1080 px de largura e `deviceScaleFactor: 2`.

## Banners do checkout (Cakto)
- `checkout/banner-tabela-2mil.png`, `banner-tabela-5mil.png`, `banner-tabela-10mil.png` e `banner-kit-desafio-2027.png` (16:9, 1600 × 900), para o espaço de imagem acima do formulário do checkout. Versão 2: fundo verde, bonequinho com balão de fala, moedas, quadradinhos e brilhos. Gerados por `python3 checkout/gerar.py` (HTML) e Playwright a 1600 × 900.
- Capas quadradas das tabelas avulsas (2160 × 2160): `capa/capa-tabela-2mil.png`, `capa-tabela-5mil.png` e `capa-tabela-10mil.png`, geradas por `python3 capa/gerar_tabelas.py` + Playwright (1080 px, `deviceScaleFactor: 2`).

## Tabela R$ 15 mil a dois (produto avulso na Cakto)
- **Capa:** `capa/capa-tabela-15mil.png`, quadrada, 2160 × 2160. Traz a legenda das duas cores: verde para você e amarelo para quem guarda com você.
- **Banner do checkout:** `checkout/banner-tabela-15mil.png`, 1600 × 900. Traz dois bonequinhos, o segundo de moletom verde, e o balão "A dois fica leve!".
- **Sem período nem valor por dia:** 176 quadradinhos, do R$ 1 ao R$ 176, que somam R$ 15.576.
- **Ilustração da tabela:** `capa/t15.png` mostra quadradinhos pintados nas duas cores, só como ilustração. É gerada por `node capa/t15-pintada.js` a partir de `video/desafio-15mil-dupla/tabela.html`.
- **O PDF do produto** está em `video/desafio-15mil-dupla/out/tabela-15mil-a-dois.pdf`.
