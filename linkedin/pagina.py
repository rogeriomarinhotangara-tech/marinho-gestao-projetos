# -*- coding: utf-8 -*-
import html, sys
import textos as T
e = html.escape

def fmt(n): return f"{n:,}".replace(",", ".")

def bloco(rotulo, texto, limite=None):
    cont = f'<span class="cnt">{fmt(len(texto))} de {fmt(limite)} caracteres</span>' if limite else ''
    return (f'<div class="blk"><div class="bh"><span class="bl">{e(rotulo)}</span>{cont}'
            f'<button type="button" class="cp">Copiar</button></div>'
            f'<div class="tx">{e(texto)}</div></div>')

def chips(lista): return '<ul class="chips">' + ''.join(f'<li>{e(x)}</li>' for x in lista) + '</ul>'

def passo(n, titulo, corpo):
    return f'<li class="st" id="passo-{n}"><div class="num">{n}</div><div class="sc"><h3>{e(titulo)}</h3>{corpo}</div></li>'

P = []
P.append(passo(1, "Encerre o cargo na Arasuper", f"""
<p>No perfil, vá em <b>Experiência</b>, toque no lápis e abra <b>Gerente Regional de Operações</b>. Desmarque <b>Atualmente trabalho neste cargo</b>, coloque o mês de saída em 2026 e troque a descrição pelo texto abaixo. Antes de salvar, desligue <b>Compartilhar com a rede</b>.</p>
<p>O aviso “Seu cargo atual é o de Gerente Regional na Arasuper?” deve ser fechado no X, sem confirmar. O cargo continua como gerente porque esse era o título real; a força está no que você entregou nele.</p>
{bloco("Descrição da experiência", T.ARASUPER_DESC, 2000)}"""))
P.append(passo(2, "Adicione a Marinho Gestão & Resultados", f"""
<p><b>Experiência</b> → <b>+</b> → <b>Adicionar cargo</b>. Tipo de emprego: <b>Autônomo</b>. Empresa: <b>Marinho Gestão & Resultados</b>. Início: o mês em que você começou a atender o Grupo Simão. Marque <b>Atualmente trabalho neste cargo</b>. Local: Rio Branco, Acre, modelo híbrido.</p>
<p>Desta vez deixe <b>Compartilhar com a rede</b> ligado: seus contatos recebem o aviso da nova fase e isso gera visitas ao perfil nos dias seguintes.</p>
{bloco("Cargo", T.MARINHO_CARGO, 100)}
{bloco("Descrição da experiência", T.MARINHO_DESC, 2000)}
<p class="nota">Sem página da empresa no LinkedIn, a experiência aparece com um ícone cinza. Vale criar a página da Marinho pelo computador (menu <b>Para empresas</b> → <b>Criar uma página</b>) e subir o logo: o nome da consultoria passa a aparecer com a marca em todo o perfil.</p>"""))
P.append(passo(3, "Troque o título e a empresa atual", f"""
<p>Toque no lápis ao lado da foto (<b>Editar introdução</b>). Cole o título abaixo. Em <b>Empresa/organização</b>, escolha Marinho Gestão & Resultados. Em <b>Setor</b>, troque “Serviços de alimentação e bebidas” por <b>Serviços de consultoria empresarial</b> ou o nome mais próximo da lista: é esse campo que coloca você nas buscas de recrutadores e empresas que procuram consultoria. Em <b>Formação acadêmica</b>, escolha o MBA.</p>
{bloco("Título", T.TITULO, 220)}"""))
P.append(passo(4, "Coloque a nova capa", """
<p>Toque na capa → lápis → <b>Carregar foto</b> e escolha a imagem <b>capa-linkedin.png</b>, que enviei na conversa. Ela já está no tamanho que o LinkedIn pede (1584 × 396 pixels), então não use zoom nem recorte. A foto de perfil continua a mesma e não cobre nenhum texto da capa, nem no celular.</p>
<figure class="capa"><img src="capa-linkedin.png" alt="Nova capa com o logo da Marinho Gestão & Resultados, a frase 'Gestão que sai do papel e aparece no resultado' e os números 20+ anos de varejo, 16 lojas lideradas na gestão regional até 2026, 3 mil+ colaboradores na 5x2, a primeira do Acre e 15 unidades atendidas hoje pela consultoria"></figure>"""))
P.append(passo(5, "Reescreva o Sobre e as competências", f"""
<p>Na seção <b>Sobre</b>, toque no lápis, apague o texto antigo e cole o novo. As três primeiras linhas são as que aparecem antes do “ver mais”, por isso o texto abre pelo problema que você resolve, e não pelo currículo.</p>
{bloco("Sobre", T.SOBRE, 2600)}
<p>Em <b>Principais competências</b>, escolha estas cinco, nessa ordem:</p>{chips(T.COMPETENCIAS_TOP)}
<p>Depois, em <b>Competências</b> → <b>+</b>, adicione as demais (use o nome mais próximo que a lista do LinkedIn oferecer):</p>{chips(T.COMPETENCIAS_MAIS)}"""))
P.append(passo(6, "Ative a página de serviços", f"""
<p>Botão <b>Disponível para</b> → <b>Prestar serviços</b>. É isso que faz você aparecer quando alguém busca “consultoria” no LinkedIn, além de criar uma página de serviços com botão de contato. Escolha até 10 serviços (sugestões abaixo), marque Rio Branco e atendimento remoto, e cole a descrição.</p>
{chips(T.SERVICOS_LISTA)}
{bloco("Descrição dos serviços", T.SERVICOS_DESC, 500)}"""))
proj = ''.join(f'<div class="pj"><p class="pa">Associar a: {e(a)}</p>{bloco("Nome do projeto", n, 200)}{bloco("Descrição", d, 2000)}</div>' for n, a, d in T.PROJETOS)
P.append(passo(7, "Mostre os projetos", f"""
<p><b>Adicionar seção</b> → <b>Projetos</b>. Cadastre cada um, com o mês de início, e use o campo <b>Associado a</b> para ligar o projeto à empresa. Quem abre seu perfil vê, em sequência, o que você fez na Arasuper e o que está fazendo como consultor.</p>
<div class="pjs">{proj}</div>"""))
P.append(passo(8, "Formação, certificados e reconhecimentos", """
<p>Confira o que já está no perfil e acrescente só o que faltar.</p>
<div class="cols">
<div><h4>Formação acadêmica</h4><ul class="lst"><li>MBA em Contabilidade, Compliance e Direito Tributário · Faculdade BSSP</li><li>Ciências Contábeis · U:VERSE, 2022</li><li>Administração · U:VERSE, 2021</li><li>Pós-graduação em Marketing</li><li>Pós-graduação em Gestão de Pessoas</li><li>IA Aplicada aos Negócios · PUC, em andamento</li></ul></div>
<div><h4>Licenças e certificados</h4><ul class="lst"><li>Administrador · CRA-AC 2070</li><li>G10 Gestão de Supermercados · 120 horas, TCC nota 10</li></ul>
<h4>Prêmios e reconhecimentos</h4><ul class="lst"><li>Título de Cidadão Rio-Branquense · Câmara Municipal de Rio Branco, dezembro de 2025 (Decreto Legislativo nº 60/2025)</li><li>Moção de Aplausos pelo Dia do Administrador</li><li>Voluntários da Administração · 60 anos da Administração, CRA-AC</li></ul></div>
</div>"""))
P.append(passo(9, "Anuncie a nova fase e monte o Destaque", f"""
<p>Publique o texto abaixo com uma foto sua em loja, centro de distribuição ou reunião. No mesmo dia, responda a todos os comentários: é o que faz o LinkedIn levar a publicação para mais gente.</p>
{bloco("Publicação de anúncio", T.POST, 3000)}
<p>Depois, em <b>Adicionar seção</b> → <b>Destaque</b>, fixe esta publicação e a do título de Cidadão Rio-Branquense. Quando a Marinho tiver um material de apresentação em PDF, ele entra como terceiro item.</p>"""))
P.append(passo(10, "Endereço, contato e recomendações", """
<p><b>Informações de contato</b>: coloque rogerio@consultoriamarinho.com.br e o site, se já estiver no ar.</p>
<p><b>Endereço do perfil</b>: engrenagem → <b>Visibilidade</b> → <b>Editar perfil público</b> → URL personalizada. Use linkedin.com/in/rogeriomarinho; se estiver ocupado, rogeriomarinho-consultor.</p>
<p><b>Recomendações</b>: peça três, de quem decide. Um diretor da Arasuper, o Paulo Simão e alguém da diretoria do Kometa ou da Núcleo. Uma recomendação de dono vale mais do que qualquer texto que você escreva sobre si mesmo.</p>
<p>Para terminar, abra seu perfil pelo navegador, sem estar logado, e veja como um cliente vai encontrá-lo.</p>"""))

body = f"""
<header class="hero"><div class="in">
<h1>Seu novo perfil no LinkedIn</h1>
<p class="lead">De gerente regional a fundador e consultor estratégico. Tudo o que precisa ser trocado, na ordem certa, com os textos prontos para copiar.</p>
<div class="top">
 <div class="pv">
  <img class="pv-capa" src="capa-linkedin.png" alt="">
  <div class="pv-b"><img class="pv-foto" src="foto.png" alt="Foto de perfil de Rogério Marinho">
   <p class="pv-n">Rogerio Marinho</p>
   <p class="pv-t">{e(T.TITULO)}</p>
   <p class="pv-e">Marinho Gestão & Resultados · Rio Branco, Acre, Brasil</p></div>
 </div>
 <div class="ad">
  <div class="ad-r"><span class="ad-k">Hoje</span><p>Gerente Regional de Operações · Arasuper</p><p class="ad-s">Setor: alimentação e bebidas</p></div>
  <div class="ad-r now"><span class="ad-k">Depois</span><p>Consultor Estratégico e Diretor de Operações sob demanda · Fundador da Marinho</p><p class="ad-s">Setor: consultoria empresarial</p></div>
  <p class="ad-x">O LinkedIn encontra você pelas palavras do título, do cargo atual, do Sobre e das competências. Consultor, diretor, estratégico, varejo, supermercado, atacado, logística, clínicas, finanças e perdas aparecem nos quatro lugares.</p>
 </div>
</div></div></header>
<main class="band">
<section class="chk"><h2>Antes de publicar, três confirmações</h2>
<ol>
<li><b>Avise os clientes citados.</b> O texto nomeia o Grupo Simão, o Supermercado Kometa e a Clínica Núcleo. Uma mensagem curta ao Paulo Simão, à diretoria do Kometa e ao Dr. Marcos resolve. Se algum preferir não aparecer, troque o nome pela descrição, por exemplo “distribuidora com centro de distribuição e 8 lojas”.</li>
<li><b>Confira dois números que vieram de você.</b> “A primeira empresa do varejo do Acre a implantar a 5x2” e “15 unidades atendidas” (as 8 lojas e o CD do Simão, as 3 lojas do Kometa e as 3 unidades da Núcleo). Se algum não estiver exato, ajuste antes de publicar.</li>
<li><b>Data de início da Marinho.</b> O Simão é cliente desde 2024. Se nessa época havia exclusividade com a Arasuper, use 2026 como início.</li>
</ol></section>
<h2 class="sh">Passo a passo pelo celular</h2>
<ol class="steps">{''.join(P)}</ol>
<p class="fim">Gestão que sai do papel e aparece no resultado.</p>
</main>"""

css = open('pagina.css').read()
js = open('pagina.js').read()
out = f"""<title>LinkedIn Rogério Marinho</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>{css}</style>
{body}
<script>{js}</script>
"""
open(sys.argv[1], 'w').write(out)
print("ok", len(out))
