# -*- coding: utf-8 -*-
"""Gera o plano de 30 dias do açougue do Kometa (carne moída e músculo) no timbrado."""
import datetime as dt
import glob
import os
import sys

SKILL = glob.glob("/root/.claude/plugins/synced/*/agente-estrategico-supermercado/skills/"
                  "agente-estrategico-supermercado/scripts")[0]
sys.path.insert(0, SKILL)
from timbrado import Doc, TXT_W  # noqa: E402

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "..", "Kometa - Açougue - Plano de 30 dias carne moída e músculo.docx")

DIAS = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro",
         "outubro", "novembro", "dezembro"]
INICIO = dt.date(2026, 12, 21)


def dia(k):
    x = INICIO + dt.timedelta(days=k - 1)
    return "%s (%s)" % (x.strftime("%d/%m"), DIAS[x.weekday()].split("-")[0])


def br(v, casas=1):
    return ("{:,.%df}" % casas).format(v).replace(",", "X").replace(".", ",").replace("X", ".")


# Referências de participação em quantidade (base de rendimento do Kometa)
REF_MOIDA = 1.7
REF_MUSCULO = 6.1   # canela/músculo
REF_SOMA = REF_MOIDA + REF_MUSCULO
ATENCAO = REF_SOMA * 1.2
INVESTIGAR = REF_SOMA * 1.5

# Exemplo de conta do prejuízo (ilustrativo)
EX_KG, EX_DIF = 400, 18
EX_MES = EX_KG * EX_DIF
EX_ANO = EX_MES * 12

hoje = dt.date(2026, 12, 19)
data_ext = "Rio Branco – Acre, %d de %s de %d." % (hoje.day, MESES[hoje.month - 1], hoje.year)

d = Doc()
d.propriedades("Kometa · Açougue · Plano de 30 dias para a carne moída e o músculo",
               assunto="Prevenção de perdas no açougue")
d.titulo("KOMETA · AÇOUGUE",
         "Plano de 30 dias para travar a troca de cortes na carne moída e no músculo")
d.p("Documento para a direção. **Uso restrito**: não circular entre os colaboradores do açougue "
    "enquanto a apuração estiver em andamento.", size=20, color="5A6474", align="left")

# 1 -------------------------------------------------------------------------
d.h1("1. O que os números estão mostrando")
d.p("A venda de carne moída e de músculo está bem acima do que a carne que entra no açougue permite "
    "produzir. Pelo rendimento das carcaças, a moída deveria ficar perto de **%s%%** da quantidade "
    "vendida em cortes e o músculo perto de **%s%%**, somando cerca de **%s%%**. Quando a loja vende "
    "mais moída e músculo do que a carcaça entrega, a diferença está saindo de algum outro corte." %
    (br(REF_MOIDA), br(REF_MUSCULO), br(REF_SOMA)))
d.p("O sinal que confirma a suspeita é o outro lado da conta: se patinho, coxão mole, coxão duro e "
    "alcatra estão vendendo **abaixo** da participação esperada ao mesmo tempo em que a moída e o "
    "músculo estão **acima**, a carne nobre está sendo pesada e etiquetada como carne barata. Isso "
    "acontece de três formas, que precisam ser travadas juntas:")
d.bullets([
    "**Troca de código na balança:** a peça nobre é moída ou embalada e recebe a etiqueta de moída "
    "ou de músculo, normalmente para parente, amigo ou cliente \"de confiança\".",
    "**Moída feita com carne nobre sem registro:** a carne nobre vai para o moedor e o sistema não "
    "fica sabendo; a moída sobra no sistema e o nobre some no inventário.",
    "**Saída sem passar no caixa:** a etiqueta é impressa, mas o produto não é registrado, ou sai "
    "com peso menor do que o real.",
])
d.callout("Números de ontem", [
    "Participação real da moída no período: [[ % ]] · participação real do músculo: [[ % ]] · "
    "excesso estimado: [[ kg/mês ]] · prejuízo estimado: [[ R$/mês ]].",
    "Esses campos recebem os números da análise de rendimento feita ontem; o restante do plano "
    "não depende deles para começar na segunda-feira.",
])
d.p("**Como calcular o prejuízo:** excesso de quilos de moída e músculo × diferença entre o preço "
    "médio dos cortes nobres e o preço da moída. Exemplo, só para mostrar a conta: %s kg por mês com "
    "diferença de R$ %s por quilo dão **R$ %s por mês**, ou **R$ %s por ano**, saindo direto do lucro "
    "do açougue." % (br(EX_KG, 0), br(EX_DIF, 0), br(EX_MES, 0), br(EX_ANO, 0)))

# 2 -------------------------------------------------------------------------
d.h1("2. As 12 soluções")
d.p("Organizei as soluções em três grupos: **travar** (impedir a troca), **enxergar** (descobrir "
    "rápido quando ela acontecer) e **corrigir** (pessoas, regras e consequências). As práticas vêm "
    "do que funciona no varejo brasileiro e de fora: nos Estados Unidos, por exemplo, toda loja que "
    "mói carne é obrigada a manter o registro de cada moagem, com horário e origem da carne. Aqui "
    "usamos o mesmo registro para controle de perdas.")

SOL = [
    # (grupo, título, o que fazer, como saber que funcionou, dono, prazo)
    ("Travar", "Moída só na hora, na frente do cliente, com o código do corte escolhido",
     "Acabar com a moída pronta feita de qualquer carne. O cliente escolhe a peça na vitrine, a peça "
     "é pesada **antes** de moer e a etiqueta sai com o código daquele corte (patinho moído = preço "
     "de patinho). A única moída pronta permitida é a de dianteiro (acém, peito, aparas de "
     "dianteiro), com receita cadastrada no sistema e preço próprio. Placa no balcão: \"Escolha a "
     "peça e moemos na sua frente\".",
     "Moída pronta vendida dentro do que a receita permite; vendas de \"patinho moído\" e similares "
     "aparecendo com o preço do corte.", "Encarregado do açougue", "Dia 1 a 3"),
    ("Travar", "Ordem de moagem: nenhum quilo moído sem registro",
     "Ficha (papel no balcão e depois planilha) para cada moagem: hora, corte de origem, peso que "
     "entrou, peso que saiu, quem moeu e quem conferiu. A matéria-prima é baixada e a moída entra "
     "no sistema pela produção lançada. Quem moeu não confere a própria moagem.",
     "Toda venda de moída pronta tem uma ordem de moagem correspondente no dia; quilos moídos ≈ "
     "quilos vendidos + sobra.", "Encarregado + Prevenção", "Dia 1"),
    ("Travar", "Balança travada: preço vindo do sistema e acesso por açougueiro",
     "Cada açougueiro com usuário próprio na balança; preço puxado do sistema, sem preço aberto "
     "nem digitado; troca de código e cadastro só pelo gerente. A etiqueta passa a mostrar quem "
     "pesou. Tirar das teclas rápidas da balança os códigos de moída e músculo que não forem do "
     "dianteiro.", "Relatório de etiquetas por açougueiro disponível todo dia; zero etiqueta com "
     "preço digitado.", "Gerente + TI do sistema", "Dia 1 a 5"),
    ("Travar", "Moedor sob controle",
     "Moedor só no balcão de atendimento, em lugar visível ao cliente e à câmera; fora do horário "
     "de atendimento fica desligado com a tomada travada e a chave com o encarregado. Nada de "
     "moedor na sala de desossa.", "Nenhuma moagem fora do horário; câmera cobrindo o moedor "
     "o tempo todo.", "Gerente", "Dia 1 a 3"),
    ("Travar", "Separar quem desossa de quem pesa e etiqueta",
     "Quem faz a desossa e a porcionagem dos nobres não pesa nem etiqueta moída e músculo no "
     "mesmo turno. Rodízio semanal de função no balcão para quebrar combinações. Compra de "
     "funcionário e de parente de funcionário atendida por outro açougueiro, em horário definido, "
     "e conferida no caixa pelo fiscal.", "Escala do açougue publicada com as funções separadas; "
     "compras de funcionários registradas.", "Gerente + RH", "Dia 3 a 7"),
    ("Enxergar", "Balanço diário do açougue (o que entrou × o que saiu)",
     "Todo dia, uma conta simples: carne nobre que entrou na desossa (kg) × cortes nobres vendidos + "
     "estoque + moagens registradas. E o mesmo para a moída e o músculo: quilos vendidos não podem "
     "passar do que o dianteiro e o músculo produzidos permitem. A planilha de controle faz a conta "
     "e acende o farol.", "Farol verde na maioria dos dias; vermelho investigado em até 24 horas.",
     "Prevenção", "Dia 1 em diante"),
    ("Enxergar", "Participação por corte toda semana, com farol",
     "Comparar a participação de cada corte com a referência de rendimento. Desvio até 20%%: "
     "normal; de 20%% a 50%%: atenção; acima de 50%%: investigar. Moída + músculo (referência "
     "de %s%%): atenção a partir de %s%% e investigação a partir de %s%%. Corte nobre abaixo e "
     "moída acima ao mesmo tempo é o sinal mais forte." % (br(REF_SOMA), br(ATENCAO), br(INVESTIGAR)),
     "Moída + músculo voltando para a faixa verde; patinho, coxão mole e coxão duro subindo.",
     "Prevenção + consultor", "Toda segunda"),
    ("Enxergar", "Contagem diária dos nobres por 30 dias",
     "Além do inventário semanal do açougue, contar e pesar todo dia, antes da abertura, as peças "
     "de patinho, coxão mole, coxão duro, alcatra, picanha e filé na câmara e no balcão. Contagem "
     "cega, quem conta não aprova. A diferença entre o que deveria ter e o que tem aparece no dia "
     "seguinte, não no fim do mês.", "Diferença diária dos nobres dentro de 1% do peso; "
     "diferença maior com causa registrada.", "Prevenção", "Dia 1 a 30"),
    ("Enxergar", "Etiqueta impressa × etiqueta passada no caixa",
     "Cruzar o relatório de etiquetas da balança com as vendas do caixa. Etiqueta impressa e não "
     "registrada = produto que saiu sem pagar ou foi descartado sem lançamento. Olhar também os "
     "cupons com moída ou músculo acima de 2 kg e as compras repetidas da mesma pessoa.",
     "Diferença entre etiquetas impressas e registradas abaixo de 2% e explicada.",
     "Prevenção + TI do sistema", "Dia 3 em diante"),
    ("Enxergar", "Câmera no ponto certo e revisão por amostra",
     "Câmeras pegando balança, moedor, bancada e a passagem para a câmara fria. A Prevenção revisa "
     "todo dia 3 momentos escolhidos pelo relatório de etiquetas (por exemplo, etiqueta de moída "
     "com peso alto). Imagem guardada por pelo menos 30 dias.", "Revisões registradas todo dia, "
     "com data, horário e o que foi visto.", "Prevenção", "Dia 1 a 7"),
    ("Corrigir", "Compra de teste e conferência surpresa",
     "Duas vezes por semana, uma pessoa de fora pede \"patinho moído\" ou \"músculo\" e a "
     "Prevenção confere no caixa o código, o peso e a carne. Conferência surpresa de bandejas na "
     "vitrine e de pacotes no caixa (cor, gordura, fibra: moída de patinho não tem a cara de moída "
     "de dianteiro).", "Oito compras de teste em 30 dias, todas com código certo.",
     "Prevenção + consultor", "Semana 2 a 4"),
    ("Corrigir", "Regra clara, assinada, e teste de rendimento refeito",
     "Reunião com o açougue apresentando as novas regras (moída na hora, ordem de moagem, balança "
     "por usuário, compras de funcionário), com termo de ciência assinado. Primeiro se ensina, "
     "depois se cobra. Refazer o teste de rendimento em duas carcaças, acompanhado, para atualizar "
     "o cadastro e a explosão no sistema: é ele que diz quanto de cada corte deveria existir.",
     "Termo assinado por todos até o dia 3; teste de rendimento concluído até o dia 10.",
     "Gerente + consultor", "Dia 1 a 10"),
]

d.table(["Nº", "Grupo", "Solução", "Quem responde", "Prazo"],
        [[str(i + 1), s[0], s[1], s[4], s[5]] for i, s in enumerate(SOL)],
        [600, 1100, 5900, 1900, TXT_W - 600 - 1100 - 5900 - 1900],
        size=19, aligns=["center", "left", "left", "left", "left"])

for i, (grupo, tit, oque, ok, dono, prazo) in enumerate(SOL):
    d.h2("%d. %s" % (i + 1, tit))
    d.p(oque)
    d.p("**Como saber que funcionou:** " + ok)

# 3 -------------------------------------------------------------------------
d.h1("3. Calendário dos 30 dias")
d.p("Início proposto na %s e fechamento na %s. A semana de Natal vende mais e tem mais gente no "
    "balcão: é justamente quando a troca de corte passa despercebida, por isso as travas entram já "
    "nela." % (dia(1), dia(30)))
d.table(["Período", "O que acontece", "Entrega"], [
    ["%s a %s" % (dia(1), dia(7)),
     "Reunião e termo de ciência; moída só na hora; ordem de moagem; moedor travado; câmeras "
     "ajustadas; contagem diária dos nobres começa; balanço diário começa.",
     "Travas funcionando e primeira semana medida (linha de base)."],
    ["%s a %s" % (dia(8), dia(14)),
     "Balança por usuário; separação de funções; cruzamento etiqueta × caixa; primeiras compras de "
     "teste; teste de rendimento em duas carcaças.",
     "Primeiro relatório de participação por corte com farol."],
    ["%s a %s" % (dia(15), dia(21)),
     "Revisão das ocorrências com câmera e relatórios; ajuste do cadastro pelo novo rendimento; "
     "conversa individual onde houver evidência (com o jurídico).",
     "Lista de casos com evidência e decisão de cada um."],
    ["%s a %s" % (dia(22), dia(30)),
     "Comparar antes × depois; ajustar o que não pegou; definir a rotina que fica (quem faz, "
     "quando, quem confere).", "Fechamento dos 30 dias para a direção."],
], [2700, 5200, TXT_W - 7900], size=19)

# 4 -------------------------------------------------------------------------
d.h1("4. Os números que vamos acompanhar")
d.table(["Indicador", "Como calcula", "Faixa verde", "Frequência"], [
    ["Moída + músculo", "kg vendidos de moída e músculo ÷ kg de cortes vendidos",
     "até %s%% (referência %s%%)" % (br(ATENCAO), br(REF_SOMA)), "diária e semanal"],
    ["Nobres", "participação de patinho, coxão mole, coxão duro e alcatra ÷ referência",
     "desvio até 20%", "semanal"],
    ["Diferença dos nobres", "estoque teórico − contagem do dia (kg)", "até 1% do peso", "diária"],
    ["Moagens registradas", "kg vendidos de moída pronta ÷ kg das ordens de moagem", "até 100%",
     "diária"],
    ["Etiquetas sem venda", "etiquetas impressas e não registradas ÷ impressas", "até 2%", "diária"],
    ["Quebra do açougue", "resultado mensal de entradas × saídas", "entre 0 e −2% ao mês", "mensal"],
], [2200, 4300, 2400, TXT_W - 8900], size=19)
d.p("**Meta para os 30 dias:** trazer moída + músculo para a faixa verde e ver os nobres subirem na "
    "mesma proporção. A redução do prejuízo em reais será medida contra a primeira semana, que é a "
    "nossa linha de base.")

# 5 -------------------------------------------------------------------------
d.h1("5. Cuidados antes de qualquer conversa com colaborador")
d.bullets([
    "**Não acusar ninguém sem prova.** Número fora do padrão é indício, não prova. A prova é a "
    "soma de câmera, relatório de etiquetas, cupom e contagem.",
    "**Guardar as evidências** (imagens, relatórios, cupons, fichas de moagem) com data e hora, "
    "antes de qualquer conversa.",
    "**Justa causa só com orientação do jurídico.** Há decisões da Justiça do Trabalho mantendo "
    "justa causa de açougueiro que trocava códigos de carne nobre por carne barata, mas sempre com "
    "vídeo, testemunha e prejuízo comprovado.",
    "**Regra antes de cobrança.** As novas regras precisam estar explicadas e assinadas antes de "
    "servirem como base para punição.",
])

d.assinatura(data_ext, "Rogério Santos Marinho",
             ["Administrador · CRA-AC 2070", "Marinho Gestão & Resultados"],
             "rogerio@consultoriamarinho.com.br")
d.salvar(SAIDA)
print(os.path.abspath(SAIDA))
