"""Gera a Planilha Inteligente dos Desafios 2027 (Fora Dívida).
python3 fonte/planilha.py  →  Planilha-Inteligente-Desafios-2027.xlsx"""
import datetime as dt, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule, DataBarRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L

VERDE, CREME, VERM, SOL, AMAR = '0E3B2C', 'FBFAF6', 'C8372D', '5FD39A', 'F4C95D'
INPUT = 'FFF1C7'   # amarelo claro: células que a pessoa preenche
F = lambda **k: Font(name='Arial', **k)
fill = lambda c: PatternFill('solid', fgColor=c)
fino = Side(style='thin', color='9DB3AA'); borda = Border(left=fino, right=fino, top=fino, bottom=fino)
grossa = Side(style='medium', color=VERDE); bgrid = Border(left=grossa, right=grossa, top=grossa, bottom=grossa)
CENTRO = Alignment(horizontal='center', vertical='center', wrap_text=True)
ESQ = Alignment(horizontal='left', vertical='center', wrap_text=True)
RS, RS2, PCT, DATA = 'R$ #,##0;-R$ #,##0;R$ 0', 'R$ #,##0.00', '0%', 'DD/MM/YYYY'

DESAFIOS = [  # aba, título, passo, colunas, linhas, início, fim
    ('2 mil',  'R$ 2 MIL EM 2 MESES',   1, 7, 9,  dt.date(2027, 1, 1), dt.date(2027, 2, 28)),
    ('5 mil',  'R$ 5 MIL EM 3 MESES',   1, 10, 10, dt.date(2027, 1, 1), dt.date(2027, 3, 31)),
    ('10 mil', 'R$ 10 MIL EM 6 MESES',  2, 10, 10, dt.date(2027, 1, 1), dt.date(2027, 6, 30)),
    ('20 mil', 'R$ 20 MIL EM 12 MESES', 4, 10, 10, dt.date(2027, 1, 1), dt.date(2027, 12, 31)),
]

wb = Workbook(); painel = wb.active; painel.title = 'Painel'

def caixa(ws, rng, v, font=None, fl=None, al=CENTRO, fmt=None):
    if ':' not in rng: rng = f'{rng}:{rng}'
    else: ws.merge_cells(rng)
    c = ws[rng.split(':')[0]]; c.value = v
    c.font = font or F(size=11, color=VERDE); c.alignment = al
    if fl: c.fill = fill(fl)
    if fmt: c.number_format = fmt
    for row in ws[rng]:
        for x in row: x.border = borda
    return c

resumo = []
for aba, titulo, passo, COLS, ROWS, ini, fim in DESAFIOS:
    ws = wb.create_sheet(aba); N = COLS * ROWS
    ws.sheet_view.showGridLines = False
    for c in range(1, 20): ws.column_dimensions[L(c)].width = 9.5
    ws.column_dimensions['A'].width = 2; ws.column_dimensions['L'].width = 3
    ws.column_dimensions['M'].width = 13; ws.column_dimensions['N'].width = 12
    ws.column_dimensions['O'].width = 26; ws.column_dimensions['P'].width = 20
    last = L(1 + COLS)                      # última coluna da grade
    R0, R1 = 5, 5 + N - 1                   # lista automática (R:S)
    G0, G1 = 5, 5 + N + 39                  # registro (M:P), N + 40 linhas
    REGV, REGD = f'$N${G0}:$N${G1}', f'$M${G0}:$M${G1}'
    LISTA, MARC = f'$R${R0}:$R${R1}', f'$S${R0}:$S${R1}'

    caixa(ws, 'B1:K1', f'DESAFIO {titulo}', F(size=20, bold=True, color=CREME), VERDE, ESQ)
    ws.row_dimensions[1].height = 38
    caixa(ws, 'B2:K2', f'{N} quadradinhos de R$ {passo} a R$ {passo * N}. Depositou? Anote no Registro, à direita: o quadradinho fica verde sozinho.',
          F(size=10, italic=True, color=VERDE), None, ESQ)
    ws.row_dimensions[2].height = 30
    # entradas
    caixa(ws, 'B3:C3', 'Começa em', F(bold=True, color=VERDE)); c = caixa(ws, 'D3:E3', ini, F(bold=True, color='0000FF'), INPUT, fmt=DATA)
    caixa(ws, 'F3:G3', 'Termina em', F(bold=True, color=VERDE)); caixa(ws, 'H3:I3', fim, F(bold=True, color='0000FF'), INPUT, fmt=DATA)
    caixa(ws, 'J3', 'Meta', F(bold=True, color=VERDE)); caixa(ws, 'K3', f'=SUM({LISTA})', F(bold=True, color=VERDE), fmt=RS)
    ws['D3'].comment = Comment('Data do primeiro depósito. Pode mudar: a planilha recalcula os dias e as metas.', 'Fora Dívida')
    INI, FIM, META = '$D$3', '$H$3', '$K$3'
    # indicadores: (rótulo, fórmula, formato)
    TOT = f'({FIM}-{INI}+1)'
    DIAS = f'IF(TODAY()<{INI},{TOT},MAX(0,{FIM}-TODAY()+1))'
    ind = [
        [('Já guardei', f'=SUM({REGV})', RS), ('Falta', '=MAX(0,K3-E5)', RS)],
        [('Progresso', '=IF(K3=0,0,MIN(1,E5/K3))', PCT), ('Quadradinhos marcados', f'=SUM({MARC})&" de {N}"', None)],
        [('Dias restantes', f'={DIAS}', '0'), ('Preciso guardar por dia', '=IF(E7=0,J5,J5/E7)', RS2)],
        [('Esperado até hoje', f'={META}*({TOT}-E7)/{TOT}', RS), ('Situação', f'=IF(E5>={META},"Concluído!",IF(TODAY()<{INI},"Ainda não começou",IF(E5>=E8,"No ritmo","Abaixo do ritmo")))', None)],
        [('Dia apertado: menor livre', f'=IF(SUM({MARC})={N},"-",_xlfn.MINIFS({LISTA},{MARC},0))', RS), ('Dia de salário: maior livre', f'=IF(SUM({MARC})={N},"-",_xlfn.MAXIFS({LISTA},{MARC},0))', RS)],
    ]
    for i, linha in enumerate(ind):
        r = 5 + i
        for (rot, fo, fmt), (lc, vc) in zip(linha, [('B{0}:D{0}', 'E{0}:F{0}'), ('G{0}:I{0}', 'J{0}:K{0}')]):
            caixa(ws, lc.format(r), rot, F(color=VERDE), CREME, ESQ)
            caixa(ws, vc.format(r), fo, F(bold=True, size=12, color=VERDE), None, fmt=fmt)
        ws.row_dimensions[r].height = 24
    ws.conditional_formatting.add('J8', FormulaRule(formula=['J8="Abaixo do ritmo"'], font=F(bold=True, color=VERM)))
    ws.conditional_formatting.add('J8', FormulaRule(formula=['OR(J8="No ritmo",J8="Concluído!")'], font=F(bold=True, color='1F7A4D'), fill=fill('DDF5E8')))
    # barra de progresso
    caixa(ws, 'B10:K10', '=REPT("█",ROUND(E6*40,0))&REPT("░",40-ROUND(E6*40,0))&"  "&TEXT(E6,"0%")', F(size=12, color='1F7A4D'), None, ESQ)
    ws.row_dimensions[10].height = 22
    # grade
    caixa(ws, f'B12:{last}12', 'SUA TABELA', F(bold=True, size=12, color=CREME), VERDE, ESQ)
    for k in range(N):
        r, c = 13 + k // COLS, 2 + k % COLS
        cel = ws.cell(r, c, passo * (k + 1)); cel.font = F(bold=True, size=12, color=VERDE)
        cel.alignment = CENTRO; cel.border = bgrid; cel.fill = fill('FFFFFF'); cel.number_format = '0'
    for r in range(13, 13 + ROWS): ws.row_dimensions[r].height = 26
    gr = f'B13:{last}{12 + ROWS}'
    ws.conditional_formatting.add(gr, FormulaRule(formula=[f'COUNTIF({REGV},B13)>0'], fill=fill(SOL), font=F(bold=True, color=VERDE)))
    # mês a mês (12 linhas; meses fora do período ficam vazios)
    m0 = 14 + ROWS
    for col, h in zip(['B', 'D', 'F', 'H', 'J'], ['Mês', 'Meta do mês', 'Guardado', 'Diferença', 'Status']):
        caixa(ws, f'{col}{m0}:{chr(ord(col) + 1)}{m0}', h, F(bold=True, color=CREME), VERDE)
    for k in range(12):
        r = m0 + 1 + k
        MS = f'DATE(YEAR({INI}),MONTH({INI})+{k},1)'
        DM = f'MAX(0,MIN(EOMONTH({MS},0),{FIM})-MAX({MS},{INI})+1)'
        caixa(ws, f'B{r}:C{r}', f'=IF({MS}>{FIM},"",{MS})', F(color=VERDE), fmt='MMM/YYYY')
        caixa(ws, f'D{r}:E{r}', f'=IF(B{r}="","",{META}*{DM}/{TOT})', F(color=VERDE), fmt=RS)
        caixa(ws, f'F{r}:G{r}', f'=IF(B{r}="","",SUMPRODUCT(({REGD}>={MS})*({REGD}<=EOMONTH({MS},0))*{REGV}))', F(color=VERDE), fmt=RS)
        caixa(ws, f'H{r}:I{r}', f'=IF(B{r}="","",F{r}-D{r})', F(color=VERDE), fmt=RS)
        caixa(ws, f'J{r}:K{r}', f'=IF(B{r}="","",IF(F{r}>=D{r},"Bateu a meta",IF(TODAY()<B{r},"",IF(TODAY()<=EOMONTH(B{r},0),"Em andamento","Faltou"))))', F(color=VERDE))
    mr = f'H{m0 + 1}:H{m0 + 12}'
    ws.conditional_formatting.add(mr, FormulaRule(formula=[f'AND(ISNUMBER(H{m0 + 1}),H{m0 + 1}<0)'], font=F(color=VERM)))
    # registro
    caixa(ws, 'M1:P1', 'REGISTRO DE DEPÓSITOS', F(bold=True, size=14, color=CREME), VERDE, ESQ)
    caixa(ws, 'M2:P2', 'Preencha só as células amarelas. Exemplo de linha: 05/01/2027 · 6 · dia apertado', F(size=9, italic=True, color='5B6F66'), None, ESQ)
    for col, h in zip('MNOP', ['Data', 'Valor (R$)', 'Observação', 'Conferência']):
        caixa(ws, f'{col}4', h, F(bold=True, color=CREME), VERDE)
    for r in range(G0, G1 + 1):
        for col in 'MNO':
            c = ws[f'{col}{r}']; c.fill = fill(INPUT); c.border = borda; c.font = F(color='0000FF')
        ws[f'M{r}'].number_format = DATA; ws[f'N{r}'].number_format = '0'
        c = ws[f'P{r}']; c.border = borda; c.font = F(size=10, color=VERDE)
        c.value = f'=IF(N{r}="","",IF(COUNTIF({LISTA},N{r})=0,"Não está na tabela",IF(COUNTIF({REGV},N{r})>1,"Repetido",IF(M{r}="","Falta a data","OK"))))'
    ws.conditional_formatting.add(f'P{G0}:P{G1}', FormulaRule(formula=[f'AND(P{G0}<>"",P{G0}<>"OK")'], font=F(bold=True, color=VERM)))
    dv = DataValidation(type='list', formula1=LISTA, allow_blank=True, errorStyle='warning',
                        error='Esse valor não está na tabela deste desafio.', errorTitle='Confere o valor', showErrorMessage=True)
    dv.add(f'N{G0}:N{G1}'); ws.add_data_validation(dv)
    dd = DataValidation(type='date', operator='greaterThan', formula1='36526', allow_blank=True, errorStyle='warning',
                        error='Digite uma data, por exemplo 05/01/2027.', showErrorMessage=True)
    dd.add(f'M{G0}:M{G1}'); ws.add_data_validation(dd)
    # lista automática (oculta)
    ws['R4'], ws['S4'] = 'Valor', 'Marcado'
    for k in range(N):
        ws.cell(R0 + k, 18, passo * (k + 1)); ws.cell(R0 + k, 19, f'=IF(COUNTIF({REGV},R{R0 + k})>0,1,0)')
    ws.column_dimensions['R'].hidden = True; ws.column_dimensions['S'].hidden = True
    # proteção: fórmulas travadas, amarelas livres (sem senha)
    from openpyxl.styles import Protection
    for r in list(range(G0, G1 + 1)):
        for col in 'MNO': ws[f'{col}{r}'].protection = Protection(locked=False)
    ws['D3'].protection = Protection(locked=False); ws['H3'].protection = Protection(locked=False)
    ws.protection.sheet = True; ws.protection.formatColumns = False; ws.protection.formatRows = False
    ws.freeze_panes = 'A3'
    ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    resumo.append((aba, titulo))

# Painel
p = painel; p.sheet_view.showGridLines = False
for col, w in zip('ABCDEFGHIJ', [2, 22, 13, 13, 13, 13, 13, 12, 20, 14]): p.column_dimensions[col].width = w
caixa(p, 'B1:J1', 'PLANILHA INTELIGENTE · DESAFIOS 2027', F(size=20, bold=True, color=CREME), VERDE, ESQ); p.row_dimensions[1].height = 40
caixa(p, 'B2:J2', 'Fora Dívida', F(size=11, bold=True, color=VERM), None, ESQ)
passos = ['1. Escolha o seu desafio na aba de baixo: 2 mil, 5 mil, 10 mil ou 20 mil.',
          '2. Confira as datas de início e fim (células amarelas no topo da aba). Pode mudar.',
          '3. Cada depósito: anote a data e o valor no Registro, à direita. O valor sai da lista da sua tabela.',
          '4. Pronto: o quadradinho fica verde, e a planilha calcula quanto falta, quanto guardar por dia e se você está no ritmo.',
          'Dica: dia apertado, use o "menor livre"; dia de salário, o "maior livre". A planilha mostra os dois.',
          'Legenda: amarelo = você preenche. O resto se calcula sozinho (e fica travado para não apagar sem querer; dá pra destravar em Revisão > Desproteger planilha).']
for i, t in enumerate(passos):
    caixa(p, f'B{4 + i}:J{4 + i}', t, F(size=11, color=VERDE, italic=i >= 4), None, ESQ); p.row_dimensions[4 + i].height = 22 if i < 5 else 32
h = 11
for col, t in zip('BCDEFGHIJ', ['Desafio', 'Começa', 'Termina', 'Meta', 'Já guardei', 'Falta', 'Progresso', 'Situação', 'Abrir']):
    caixa(p, f'{col}{h}', t, F(bold=True, color=CREME), VERDE)
for i, (aba, titulo) in enumerate(resumo):
    r = h + 1 + i; q = f"'{aba}'!"
    caixa(p, f'B{r}', titulo.title().replace('R$', 'R$').replace('Mil', 'mil').replace('Em', 'em').replace('Meses', 'meses'), F(bold=True, color=VERDE), None, ESQ)
    caixa(p, f'C{r}', f'={q}D3', F(color='008000'), fmt=DATA)
    caixa(p, f'D{r}', f'={q}H3', F(color='008000'), fmt=DATA)
    caixa(p, f'E{r}', f'={q}K3', F(color='008000'), fmt=RS)
    caixa(p, f'F{r}', f'={q}E5', F(color='008000', bold=True), fmt=RS)
    caixa(p, f'G{r}', f'={q}J5', F(color='008000'), fmt=RS)
    caixa(p, f'H{r}', f'={q}E6', F(color='008000', bold=True), fmt=PCT)
    caixa(p, f'I{r}', f'={q}J8', F(color='008000'))
    c = caixa(p, f'J{r}', f'=HYPERLINK("#\'{aba}\'!A1","Abrir aba")', F(color='1F5FA8', underline='single'))
    p.row_dimensions[r].height = 24
rt = h + 1 + len(resumo)
p.page_setup.orientation = 'landscape'; p.page_setup.fitToWidth = 1; p.page_setup.fitToHeight = 0; p.sheet_properties.pageSetUpPr.fitToPage = True
caixa(p, f'B{rt}:D{rt}', 'Total de todos os desafios', F(bold=True, color=VERDE), CREME, ESQ)
for col in 'EFG': caixa(p, f'{col}{rt}', f'=SUM({col}{h + 1}:{col}{rt - 1})', F(bold=True, color=VERDE), CREME, fmt=RS)
caixa(p, f'H{rt}:J{rt}', 'O total soma todos os desafios; use só os que você estiver fazendo.', F(size=9, italic=True, color='5B6F66'), CREME, ESQ)
p.conditional_formatting.add(f'H{h + 1}:H{rt - 1}', DataBarRule(start_type='num', start_value=0, end_type='num', end_value=1, color=SOL))
caixa(p, f'B{rt + 2}:J{rt + 2}', 'Guarde o dinheiro numa conta separada, que você não use no dia a dia. As tabelas para imprimir estão na pasta do kit.', F(size=10, italic=True, color='5B6F66'), None, ESQ)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'Planilha-Inteligente-Desafios-2027.xlsx')
wb.save(out); print(os.path.abspath(out))
