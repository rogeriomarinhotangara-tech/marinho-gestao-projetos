# -*- coding: utf-8 -*-
"""Planilha de acompanhamento do açougue do Kometa: moagem, balanço diário, nobres e participação."""
import datetime as dt
import os
from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "..", "Kometa - Açougue - Acompanhamento carne moída e músculo.xlsx")

NAVY, CAB, AMAR = "0B3363", "E2EBF9", "FFF2B3"
VERDE, AMARELO, VERM = "C6EFCE", "FFEB9C", "FFC7CE"
fina = Side(style="thin", color="C9D3E3")
BORDA = Border(left=fina, right=fina, top=fina, bottom=fina)
INICIO = dt.date(2026, 12, 21)
DIAS = 30
REF_SOMA = 0.078  # moída 1,7% + músculo 6,1%

wb = Workbook()


def cabecalho(ws, titulo, sub, cols, larg):
    ws["A1"] = titulo
    ws["A1"].font = Font(bold=True, size=14, color=NAVY)
    ws["A2"] = sub
    ws["A2"].font = Font(italic=True, size=10, color="5A6474")
    for j, (c, w) in enumerate(zip(cols, larg), start=1):
        cel = ws.cell(row=4, column=j, value=c)
        cel.font = Font(bold=True, color=NAVY)
        cel.fill = PatternFill("solid", fgColor=CAB)
        cel.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        cel.border = BORDA
        ws.column_dimensions[cel.column_letter].width = w
    ws.row_dimensions[4].height = 45
    ws.freeze_panes = "A5"


def entrada(c):
    c.fill = PatternFill("solid", fgColor=AMAR)
    c.border = BORDA


def calc(c, fmt=None):
    c.border = BORDA
    if fmt:
        c.number_format = fmt


def farol(ws, rng, verde, amarelo, verm):
    ws.conditional_formatting.add(rng, FormulaRule(formula=[verm], fill=PatternFill("solid", fgColor=VERM)))
    ws.conditional_formatting.add(rng, FormulaRule(formula=[amarelo], fill=PatternFill("solid", fgColor=AMARELO)))
    ws.conditional_formatting.add(rng, FormulaRule(formula=[verde], fill=PatternFill("solid", fgColor=VERDE)))


# ---------------------------------------------------------------- Como usar
ws = wb.active
ws.title = "Como usar"
linhas = [
    ("KOMETA · AÇOUGUE · ACOMPANHAMENTO DA CARNE MOÍDA E DO MÚSCULO", True),
    ("", False),
    ("Células amarelas: preenchimento. As demais fazem a conta sozinhas.", False),
    ("", False),
    ("1. Ordem de moagem: uma linha para cada moagem, na hora em que acontece. Quem moeu não confere.", False),
    ("2. Balanço diário: a Prevenção lança, todo dia, os quilos tirados do sistema (vendas do dia anterior).", False),
    ("3. Contagem dos nobres: contagem cega antes da abertura, 30 dias seguidos.", False),
    ("4. Participação semanal: toda segunda, quilos vendidos por corte na semana anterior.", False),
    ("", False),
    ("Farol: verde = normal · amarelo = atenção, olhar no dia · vermelho = investigar em até 24 horas.", False),
    ("Referência moída + músculo: 7,8% dos quilos vendidos em cortes (moída 1,7% + músculo 6,1%), "
     "confirmar com a ficha de rendimento do Kometa.", False),
    ("Atenção a partir de 9,4% e investigação a partir de 11,7%.", False),
]
for i, (t, b) in enumerate(linhas, start=1):
    ws.cell(row=i, column=1, value=t).font = Font(bold=b, size=14 if b else 11, color=NAVY if b else "1F2937")
ws.column_dimensions["A"].width = 120

# ---------------------------------------------------------------- Ordem de moagem
ws = wb.create_sheet("Ordem de moagem")
cols = ["Data", "Hora", "Corte de origem", "Peso que entrou (kg)", "Peso que saiu (kg)",
        "Quebra (%)", "Produto gerado (código)", "Quem moeu", "Quem conferiu", "Conferente diferente?",
        "Observação"]
cabecalho(ws, "Ordem de moagem", "Nenhum quilo moído sem registro.", cols,
          [12, 8, 22, 14, 14, 10, 22, 18, 18, 14, 30])
dv = DataValidation(type="list", formula1='"Acém,Peito,Aparas de dianteiro,Músculo,Patinho (cliente),'
                    'Coxão mole (cliente),Coxão duro (cliente),Outro (explicar)"', allow_blank=True)
ws.add_data_validation(dv)
for r in range(5, 305):
    for j in (1, 2, 3, 4, 5, 7, 8, 9, 11):
        entrada(ws.cell(row=r, column=j))
    ws.cell(row=r, column=1).number_format = "dd/mm/yyyy"
    ws.cell(row=r, column=2).number_format = "hh:mm"
    dv.add(ws.cell(row=r, column=3))
    ws.cell(row=r, column=6, value='=IF(OR(D%d="",E%d=""),"",(D%d-E%d)/D%d)' % (r, r, r, r, r))
    calc(ws.cell(row=r, column=6), "0.0%")
    ws.cell(row=r, column=10, value='=IF(OR(H%d="",I%d=""),"",IF(H%d=I%d,"NÃO","sim"))' % (r, r, r, r))
    calc(ws.cell(row=r, column=10))
farol(ws, "F5:F304", 'AND(F5<>"",F5<=0.02)', 'AND(F5<>"",F5>0.02,F5<=0.04)', 'AND(F5<>"",F5>0.04)')
ws.conditional_formatting.add("J5:J304", FormulaRule(formula=['J5="NÃO"'], fill=PatternFill("solid", fgColor=VERM)))

# ---------------------------------------------------------------- Balanço diário
ws = wb.create_sheet("Balanço diário")
cols = ["Dia", "Data", "Kg de cortes vendidos (total)", "Kg de moída vendidos", "Kg de músculo vendidos",
        "Moída + músculo (%)", "Referência", "Kg de moída pronta registrados nas ordens de moagem",
        "Moída vendida ÷ moída registrada", "Etiquetas impressas (kg)", "Etiquetas registradas no caixa (kg)",
        "Etiquetas sem venda (%)", "Ocorrência / o que foi visto"]
cabecalho(ws, "Balanço diário do açougue", "Lançar todo dia; vermelho = investigar em até 24 horas.", cols,
          [6, 12, 14, 12, 12, 12, 11, 18, 14, 14, 14, 12, 40])
for i in range(DIAS):
    r = 5 + i
    ws.cell(row=r, column=1, value=i + 1).border = BORDA
    c = ws.cell(row=r, column=2, value=INICIO + dt.timedelta(days=i))
    calc(c, "ddd dd/mm")
    for j in (3, 4, 5, 8, 10, 11, 13):
        entrada(ws.cell(row=r, column=j))
    ws.cell(row=r, column=6, value='=IF(C%d>0,(D%d+E%d)/C%d,"")' % (r, r, r, r))
    calc(ws.cell(row=r, column=6), "0.0%")
    ws.cell(row=r, column=7, value=REF_SOMA)
    calc(ws.cell(row=r, column=7), "0.0%")
    ws.cell(row=r, column=9, value='=IF(H%d>0,D%d/H%d,"")' % (r, r, r))
    calc(ws.cell(row=r, column=9), "0%")
    ws.cell(row=r, column=12, value='=IF(J%d>0,(J%d-K%d)/J%d,"")' % (r, r, r, r))
    calc(ws.cell(row=r, column=12), "0.0%")
fim = 4 + DIAS
farol(ws, "F5:F%d" % fim, 'AND(F5<>"",F5<=G5*1.2)', 'AND(F5<>"",F5>G5*1.2,F5<=G5*1.5)',
      'AND(F5<>"",F5>G5*1.5)')
farol(ws, "I5:I%d" % fim, 'AND(I5<>"",I5<=1)', 'AND(I5<>"",I5>1,I5<=1.1)', 'AND(I5<>"",I5>1.1)')
farol(ws, "L5:L%d" % fim, 'AND(L5<>"",L5<=0.02)', 'AND(L5<>"",L5>0.02,L5<=0.05)', 'AND(L5<>"",L5>0.05)')
t = fim + 1
ws.cell(row=t, column=2, value="Total").font = Font(bold=True)
for j in (3, 4, 5, 8, 10, 11):
    L = ws.cell(row=4, column=j).column_letter
    ws.cell(row=t, column=j, value="=SUM(%s5:%s%d)" % (L, L, fim)).font = Font(bold=True)
ws.cell(row=t, column=6, value='=IF(C%d>0,(D%d+E%d)/C%d,"")' % (t, t, t, t)).number_format = "0.0%"
ws.cell(row=t, column=9, value='=IF(H%d>0,D%d/H%d,"")' % (t, t, t)).number_format = "0%"
ws.cell(row=t, column=12, value='=IF(J%d>0,(J%d-K%d)/J%d,"")' % (t, t, t, t)).number_format = "0.0%"
ws.cell(row=t + 2, column=2, value="Primeira semana (linha de base)").font = Font(bold=True)
ws.cell(row=t + 2, column=6, value="=IF(SUM(C5:C11)>0,(SUM(D5:D11)+SUM(E5:E11))/SUM(C5:C11),\"\")").number_format = "0.0%"
ws.cell(row=t + 3, column=2, value="Última semana").font = Font(bold=True)
ws.cell(row=t + 3, column=6, value="=IF(SUM(C28:C34)>0,(SUM(D28:D34)+SUM(E28:E34))/SUM(C28:C34),\"\")").number_format = "0.0%"

# ---------------------------------------------------------------- Contagem dos nobres
ws = wb.create_sheet("Contagem dos nobres")
NOBRES = ["Patinho", "Coxão mole", "Coxão duro", "Alcatra", "Picanha", "Filé-mignon"]
cols = ["Data", "Corte", "Estoque do sistema (kg)", "Contado (kg)", "Diferença (kg)", "Diferença (%)",
        "Quem contou", "Quem aprovou", "Causa provável"]
cabecalho(ws, "Contagem diária dos cortes nobres", "Contagem cega antes da abertura. Quem conta não aprova.",
          cols, [12, 16, 14, 12, 12, 12, 18, 18, 36])
r = 5
for i in range(DIAS):
    for n in NOBRES:
        ws.cell(row=r, column=1, value=INICIO + dt.timedelta(days=i)).number_format = "ddd dd/mm"
        ws.cell(row=r, column=2, value=n)
        for j in (1, 2):
            ws.cell(row=r, column=j).border = BORDA
        for j in (3, 4, 7, 8, 9):
            entrada(ws.cell(row=r, column=j))
        ws.cell(row=r, column=5, value='=IF(D%d="","",D%d-C%d)' % (r, r, r))
        calc(ws.cell(row=r, column=5), "0.000")
        ws.cell(row=r, column=6, value='=IF(OR(D%d="",C%d=0),"",E%d/C%d)' % (r, r, r, r))
        calc(ws.cell(row=r, column=6), "0.0%")
        r += 1
farol(ws, "F5:F%d" % (r - 1), 'AND(F5<>"",ABS(F5)<=0.01)', 'AND(F5<>"",ABS(F5)>0.01,ABS(F5)<=0.03)',
      'AND(F5<>"",ABS(F5)>0.03)')
ws.conditional_formatting.add("H5:H%d" % (r - 1),
                              FormulaRule(formula=['AND(H5<>"",H5=G5)'], fill=PatternFill("solid", fgColor=VERM)))
ws.auto_filter.ref = "A4:I%d" % (r - 1)

# ---------------------------------------------------------------- Participação semanal
ws = wb.create_sheet("Participação semanal")
CORTES = [("Patinho", 11.0), ("Coxão mole", 9.6), ("Alcatra com maminha", 8.3), ("Bisteca", 7.7),
          ("Músculo (canela)", 6.1), ("Costela", 5.9), ("Agulha", 5.8), ("Coxão duro", 5.1),
          ("Fraldinha", 4.8), ("Filé-mignon", 2.1), ("Picanha", 3.1), ("Carne moída", 1.7)]
SEM = 5
cols = ["Corte", "Referência (%)"]
for s in range(SEM):
    cols += ["Sem. %d kg" % (s + 1), "Sem. %d part. (%%)" % (s + 1), "Sem. %d desvio" % (s + 1)]
cabecalho(ws, "Participação por corte (quilos vendidos)",
          "Desvio relativo: até 20% normal · 20% a 50% atenção · acima de 50% investigar. "
          "Nobre abaixo + moída/músculo acima = sinal forte de troca.",
          cols, [24, 12] + [10, 11, 10] * SEM)
n = len(CORTES)
linha_outros = 5 + n
total = linha_outros + 1
for i, (c, ref) in enumerate(CORTES + [("Demais cortes", None)]):
    r = 5 + i
    ws.cell(row=r, column=1, value=c).border = BORDA
    cr = ws.cell(row=r, column=2, value=(ref / 100) if ref is not None else None)
    calc(cr, "0.0%")
    for s in range(SEM):
        ckg = 3 + 3 * s
        Lkg = ws.cell(row=4, column=ckg).column_letter
        entrada(ws.cell(row=r, column=ckg))
        ws.cell(row=r, column=ckg + 1, value='=IF(%s$%d>0,%s%d/%s$%d,"")' % (Lkg, total, Lkg, r, Lkg, total))
        calc(ws.cell(row=r, column=ckg + 1), "0.0%")
        Lp = ws.cell(row=4, column=ckg + 1).column_letter
        if ref is not None:
            ws.cell(row=r, column=ckg + 2, value='=IF(%s%d="","",%s%d/$B%d-1)' % (Lp, r, Lp, r, r))
            calc(ws.cell(row=r, column=ckg + 2), "+0%;-0%;0%")
            L = ws.cell(row=4, column=ckg + 2).column_letter
            rng = "%s5:%s%d" % (L, L, 4 + n)
            farol(ws, rng, 'AND(%s5<>"",ABS(%s5)<=0.2)' % (L, L),
                  'AND(%s5<>"",ABS(%s5)>0.2,ABS(%s5)<=0.5)' % (L, L, L),
                  'AND(%s5<>"",ABS(%s5)>0.5)' % (L, L))
ws.cell(row=total, column=1, value="Total").font = Font(bold=True)
for s in range(SEM):
    ckg = 3 + 3 * s
    L = ws.cell(row=4, column=ckg).column_letter
    ws.cell(row=total, column=ckg, value="=SUM(%s5:%s%d)" % (L, L, linha_outros)).font = Font(bold=True)
r = total + 2
ws.cell(row=r, column=1, value="Moída + músculo").font = Font(bold=True)
ws.cell(row=r, column=2, value=REF_SOMA).number_format = "0.0%"
for s in range(SEM):
    Lp = ws.cell(row=4, column=4 + 3 * s).column_letter
    i_mus, i_moi = 5 + 4, 5 + 11
    c = ws.cell(row=r, column=4 + 3 * s, value='=IF(%s%d="","",%s%d+%s%d)' % (Lp, i_mus, Lp, i_mus, Lp, i_moi))
    c.number_format = "0.0%"
    c.font = Font(bold=True)
ws.cell(row=r + 2, column=1,
        value="Picanha: referência somando A (1,9%) e B (1,2%). Ajustar todas as referências pela "
              "ficha de rendimento do Kometa quando o teste das duas carcaças ficar pronto.").font = Font(italic=True, color="5A6474")

wb.save(SAIDA)
print(os.path.abspath(SAIDA))
