from pathlib import Path
from html import escape as e
import json, math, re, subprocess
from conteudo import AULAS, FONTES, CALMAS
B=Path(__file__).resolve().parent.parent
S=Path('/home/nmaldaner/.claude/skills/formato-curso-v6')
assert len(AULAS)==18
modulos=[('Fundamentos: reconhecer o que mudou','Distinguir RSI, revisêÂ£o de respostas e alegaêÂ§êÂµes sem evidêÂªncia.'),('Funcionamento: desenhar um ciclo','Objetivos, papêÂ©is, avaliaêÂ§êÂ£o, memêÂ³ria e adoêÂ§êÂ£o de melhorias.'),('Pesquisa: ler os casos reais','AlphaEvolve, DGM e as peêÂ§as da pesquisa automatizada.'),('AvaliaêÂ§êÂ£o: conferir antes de confiar','Casos reservados, manipulaêÂ§êÂ£o de medidas e dados gerados.'),('AplicaêÂ§êÂµes: usar no trabalho','Atendimento, educaêÂ§êÂ£o e sêÂ­ntese de documentos com referêÂªncias.'),('Projeto final: decidir com evidêÂªncias','Escolher implementaêÂ§êÂ£o, planejar um piloto e relatar seus limites.')]
cfg=dict(id='curso-rsi-v62',titulo='RSI v6.2 ê¢â¬â Entenda e aplique ciclos de melhoria em IA',titulo_html='Como uma IA pode <em>ajudar a melhorar outra?</em>',curso_curto='RSI v6.2',kicker='RSI v6.2 êÂ· 6 mêÂ³dulos êÂ· 18 aulas',lead='Entenda o autoaperfeiêÂ§oamento recursivo, examine estudos reais e monte um ciclo supervisionado de melhoria. Leitura curta, exemplos visêÂ­veis e uma prêÂ¡tica por aula.',imagem_trilha='assets/img/trilha.webp',alt_trilha='Gestora e educador comparam documentos e resultados de uma experiêÂªncia de melhoria numa mesa de trabalho.',rodape='RSI v6.2 êÂ· ARCKHê AI êÂ· <a href="landing.html">sobre o curso</a>',landing='landing.html',glossario=True,modulos=[dict(titulo=f'MêÂ³dulo {i+1} êÂ· {t}',resumo=r,aulas=list(range(i*3+1,i*3+4))) for i,(t,r) in enumerate(modulos)])
(B/'curso.json').write_text(json.dumps(cfg,ensure_ascii=False,indent=2)+'\n')

def visual(step,n,k):
 _,_,_,la,a,lb,b=step
 kind=(n+k)%3
 if n==1 and k==2: kind=1
 if kind==0:
  return f'<figure class="largo"><div class="lado"><div class="neutro"><span class="rot">{e(la)}</span><p>{e(a)}</p></div><div class="neutro"><span class="rot">{e(lb)}</span><p>{e(b)}</p></div></div><figcaption>Compare os dois registros. Exemplo didêÂ¡tico.</figcaption></figure>'
 if kind==1:
  return '<figure class="largo"><div class="tela"><div class="tela-top"><i></i><i></i><i></i><span>Fichas de comparaêÂ§êÂ£o êÂ· ilustraêÂ§êÂ£o</span></div>'+''.join(f'<div class="tela-caso" data-rotulo="{e(l)}"><div class="tela-body"><p class="msg ia"><span class="quem">{e(l)}</span>{e(t)}</p></div><p class="tela-nota">Registro didêÂ¡tico para comparar; nêÂ£o êÂ© execuêÂ§êÂ£o de uma ferramenta.</p></div>' for l,t in [(la,a),(lb,b)])+'</div><figcaption>Toque nos dois rêÂ³tulos para examinar os registros.</figcaption></figure>'
 return f'<figure class="largo"><div class="janela"><div class="tela-top"><i></i><i></i><i></i><span>Ficha de trabalho êÂ· exemplo</span></div><div class="janela-body"><div class="item doc"><span class="pin">1</span><span><b>{e(la)}</b><br>{e(a)}</span></div><div class="item doc"><span class="pin">2</span><span><b>{e(lb)}</b><br>{e(b)}</span></div></div></div><figcaption>Leia o primeiro registro e confira como o segundo se relaciona com ele.</figcaption></figure>'

tempos=[]
for n,a in enumerate(AULAS,1):
 words=len((' '.join(s[1]+' '+s[2].split('|')[1] for s in a['steps'])+' '+a['dor']+' '+a['promessa']).split())
 tempo=math.ceil(words/200+10+1);tempos.append(tempo)
 resumo=''.join('<li>'+e(r)+'</li>' for r in a['resumo'])
 alt=f'Profissionais examinam materiais de trabalho e comparam registros para a aula: {a["titulo"]}.'
 if n==13: alt='Gestora de papelaria compara dois cartêÂµes ao preparar um teste de respostas, diante de prateleiras de materiais.'
 s=f'''<section class="view" id="v-aula-{n}" data-aula="{n}" data-tempo="{tempo}min"><div class="aula">
<header class="a-hero"><p class="kicker">Aula {n} de 18</p><h1>{e(a['titulo'])}</h1>
<figure class="cena"><img src="assets/img/aula-{n}.webp" width="1280" height="720" alt="{e(alt)}"></figure>
<p class="promise">VocêÂª consegue {e(a['promessa'])}</p><p class="why">{e(a['dor'])}</p>
<div class="em1min"><p class="k">Em 1 minuto</p><ol>{resumo}</ol></div></header>'''
 for k,step in enumerate(a['steps'],1):
  title,body,ex,*_=step;prof,example=ex.split('|')
  term=f'<p><span class="gterm" data-def="{e(a["definicao"],quote=True)}">{e(a["termo"])}</span>: {e(a["definicao"])}</p>' if k==1 else ''
  s+=f'<section class="step" data-kind="fundamento"><h2><span class="n">{k}</span>{e(title)}</h2>{term}<p>{e(body)}</p><p data-ex="{prof}">{e(example)}</p>{visual(step,n,k)}'
  if k==3:
   q,correct,bad1,bad2=a['quiz'];opts=[(correct,True),(bad1,False),(bad2,False)]
   shift=n%3;opts=opts[shift:]+opts[:shift];answer='abc'[[v for _,v in opts].index(True)]
   s+=f'<div class="quiz" data-answer="{answer}"><p class="qk">Teste-se</p><p class="q">{e(q)}</p>'
   for key,(label,good) in zip('abc',opts):
    fb=('Correto. '+a['gabarito']) if good else ('Reveja a comparaêÂ§êÂ£o: '+correct.lower())
    s+=f'<button class="opt" data-k="{key}" data-fb="{e(fb)}">{e(label)}</button>'
   s+=' <p class="qfb" aria-live="polite"></p></div>'
   s+=f'<div class="calma"><p><span class="k">Se travou aqui, êÂ© normal</span>{e(CALMAS[n])}</p></div>'
  s+='</section>'
 mode='prompt' if n in [13,14,15] else 'tarefa' if n in [4,5,6,10,12,16,17,18] else 'analise'
 reserved = ('<details class="mais"><summary>Etapa 2 êÂ· abrir a validaêÂ§êÂ£o depois do desenvolvimento</summary><p>'+e(a['reservado'])+'</p><p>'+e(a['semchat'])+'</p></details>') if 'reservado' in a else ''
 checks=''.join(f'<li><label><input type="checkbox" data-ptask="{i}"><span>{e(c)}</span></label></li>' for i,c in enumerate(a['checks'],1))
 s+=f'''<section class="practice" data-mode="{mode}"><p class="pk">Pratique agora <span class="pcount">0/3</span></p><h3 class="ph">{e(a['pratica'])}</h3>
<p class="pgoal">Cerca de 10 minutos, no celular, computador ou papel. Pronto quando vocêÂª consegue {e(a['promessa'])}</p>
<p class="psafe">Use materiais fictêÂ­cios. NêÂ£o envie dados pessoais nem mensagens reais. Se algo sair estranho, compare com a referêÂªncia e registre a falha.</p>
<div class="pcodewrap"><button class="pcopy" type="button">copiar</button><pre class="pcode">{e(a['molde'])}</pre></div><ol class="psteps">{checks}</ol>{reserved}
<details class="gabarito"><summary>Conferir o resultado esperado</summary><p>{e(a['gabarito'])}</p></details><p class="pdone">Capacidade praticada: {e(a['promessa'])}</p></section>
<div class="fecho"><div class="cola"><p class="k">Cola da aula</p><h3>{e(a['pratica'])}</h3><ol>{''.join('<li><span>'+e(r)+'</span></li>' for r in a['resumo'])}</ol></div>
<div class="next-action"><p class="nak">Seu prêÂ³ximo passo</p><p class="na-win">VocêÂª jêÂ¡ sabe {e(a['promessa'])}</p><p class="na-action">Guarde o resultado nas suas notas como ê¢â¬ÅRSI êÂ· aula {n}ê¢â¬Â. Se pulou a prêÂ¡tica, use o molde desta pêÂ¡gina.</p><p class="na-hook">{e('Na prêÂ³xima aula: '+AULAS[n]['titulo']+'.' if n<18 else 'Seu prêÂ³ximo ciclo: escolha uma tarefa pequena e reaplique os critêÂ©rios que vocêÂª registrou.')}</p></div></div>
<details class="complementar"><summary>Material complementar<small>Aprofundamento e fontes. Fora do tempo da aula.</small></summary><section class="comp-sec"><h3>{e(a['extra'][0])}</h3><p>{e(a['extra'][1])}</p><h3>Fontes para conferir</h3><ul>{''.join('<li><a href="'+e(FONTES[f][1])+'" target="_blank" rel="noopener">'+e(FONTES[f][0])+'</a></li>' for f in a['fontes'])}</ul><p>Consulta: 25 de setembro de 2026. Exemplos profissionais e nêÂºmeros de exercêÂ­cios sêÂ£o fictêÂ­cios.</p></section></details>
<nav class="lnav"><a href="#trilha">voltar êÂ  trilha</a><a class="next" href="{'#aula-'+str(n+1) if n<18 else '#trilha'}">{'prêÂ³xima aula' if n<18 else 'rever a trilha'} ê¢â â</a></nav><p class="aula-pe">Aula {n} êÂ· RSI v6.2 êÂ· ARCKHê AI</p></div><script type="application/json" id="cards-{n}">{json.dumps([dict(front=f,back=b) for f,b in a['cartoes']],ensure_ascii=False)}</script></section>'''
 (B/f'aulas/aula-{n}.html').write_text(s+'\n')

lp=(S/'assets/landing-template.html').read_text()
replace={'[Nome do curso]':cfg['titulo'],'[1 frase: o que a pessoa sai fazendo]':'Entenda RSI, leia casos reais e monte um ciclo supervisionado de melhoria com avaliaêÂ§êÂ£o e limites. Curso aberto e gratuito.','[Nome curto]':'RSI v6.2','[Categoria ê¢â¬â ex.: IA no seu trabalho]':'AutoaperfeiêÂ§oamento recursivo êÂ· RSI v6.2','[Promessa em <em>poucas palavras</em>]':'Entenda a IA que <em>ajuda a melhorar a IA.</em>','[O que a pessoa sai fazendo, em 1ê¢â¬â2 frases. Sem vêÂ­deo, no seu tempo.]':'Dos conceitos ao seu primeiro ciclo supervisionado. Compare evidêÂªncias, reconheêÂ§a limites e teste melhorias em atendimento, educaêÂ§êÂ£o e documentos.','[N]':'18','[alt da trilha]':cfg['alt_trilha'],'[Resultado 1]':'Entender o mecanismo','[em uma linha, concreto]':'Distinguir revisêÂ£o de respostas, melhoria do sistema e recursêÂ£o.','[Resultado 2]':'Julgar as evidêÂªncias','[Resultado 3]':'Fazer um piloto','[profissêÂ£o-alvo 1]':'VocêÂª atua em gestêÂ£o ou educaêÂ§êÂ£o','[resultado]':'avaliar e melhorar rotinas com IA'}
for a,b in replace.items(): lp=lp.replace(a,b)
lp=lp.replace('[ê¢â¬Â¦]','Examinar casos reais e organizar uma comparaêÂ§êÂ£o verificêÂ¡vel.',1).replace('[ê¢â¬Â¦]','Registrar critêÂ©rios, resultados, custos e decisêÂ£o.',1)
lp=lp.replace('18 aulas de ~15 minutos êÂ· sem instalar nada êÂ· funciona no celular e no computador',f'18 aulas êÂ· 6 mêÂ³dulos êÂ· cerca de {sum(tempos)} minutos êÂ· gratuito êÂ· celular e computador')
lp=lp.replace('<h2>As aulas</h2>','<h2>Seis mêÂ³dulos, uma prêÂ¡tica por aula</h2>')
lp=lp.replace('<div class="aulas">\n<!--AULAS-->','<div>\n<!--AULAS-->')
lp=lp.replace('comeêÂ§ar pela aula 1 ê¢â â','abrir a trilha ê¢â â')
lp=lp.replace('</head>','<link rel="canonical" href="https://linnoff88-dev.github.io/arckhe-curso-rsi/ property="og:image" content="https://linnoff88-dev.github.io/arckhe-curso-rsi/
lp=lp.replace('</main>','''<section class="l-sec"><h2>Pesquisa com fonte e contexto</h2><p>AlphaEvolve, Darwin GêÂ¶del Machine, AI Scientist, DSec e estudos de avaliaêÂ§êÂ£o. Fontes originais junto de cada aula, consultadas em 25/09/2026.</p><p>Marina e êÂcaro sêÂ£o personagens fictêÂ­cios. As telas ilustram comparaêÂ§êÂµes; nêÂ£o apresentam resultados medidos de ferramentas.</p><p>As prêÂ¡ticas ensinam melhoria supervisionada. NêÂ£o prometem criar uma IA autêÂ´noma nem treinar um novo modelo.</p><p><a href="docs/pesquisa.md">Ler a pesquisa e as decisêÂµes editoriais</a> êÂ· <a href="materiais/ficha-experimento.txt" download>Baixar ficha de experimento</a> êÂ· <a href="materiais/casos-atendimento.csv" download>Baixar casos de treino</a> êÂ· <a href="materiais/conhecimento-aprovado.txt" download>Baixar ficha de conhecimento aprovado</a></p></section></main>''')
if (B/'context/portal.json').exists():
 meta=json.loads((B/'context/portal.json').read_text())
 lp=lp.replace('<!-- ARCKHê-backlink:v1 ê¢â¬â o link da ficha (/cursos/<id>-<slug>/) entra no cadastro do portal (atualiza-portal) -->', '<!-- ARCKHê-backlink:v1 -->'+'<p><a href="'+e(meta['ficha'])+'">Ficha completa deste curso no ARCKHê AI</a></p>')
(B/'landing.html').write_text(lp)
subprocess.run(['python3',str(S/'scripts/montar-curso.py'),str(B)],check=True)
(B/'index.html').write_text((B/'landing.html').read_text())
(B/'context/curriculo.md').write_text('# CurrêÂ­culo RSI v6.2\n\nPêÂºblico proposto: gestores de pequenas empresas e educadores iniciantes. Conhecimento esperado: leitura, notas e uso bêÂ¡sico de chat. Nenhuma programaêÂ§êÂ£o.\n\nDescoberta perguntada; perfil assumido e comunicado durante a execuêÂ§êÂ£o. SaêÂ­da: planejar e avaliar um ciclo supervisionado.\n\nFormato solicitado v6.2; motor local da famêÂ­lia v6 inclui refinamento compatêÂ­vel de mêÂ³dulos da v6.3. NêÂ£o foi alterado.\n\n'+ '\n'.join(f'{i}. **{a["titulo"]}** ({tempos[i-1]} min). Promessa: {a["promessa"]} Tipo: fundamento/aplicaêÂ§êÂ£o. Gancho: '+(AULAS[i]['titulo'] if i<18 else 'Repetir um piloto prêÂ³prio.') for i,a in enumerate(AULAS,1)))
print('ConteêÂºdo:',len(AULAS),'aulas;',sum(tempos),'minutos')

# Snapshot before language selectors and course-specific links are injected.
import importlib.util
spec=importlib.util.spec_from_file_location('tradutor_v6',S/'scripts/traduzir-curso.py')
tradutor=importlib.util.module_from_spec(spec);spec.loader.exec_module(tradutor)
(B/'i18n').mkdir(exist_ok=True)
(B/'i18n/unidades-pt.json').write_text(json.dumps(tradutor.unidades(str(B)),ensure_ascii=False,indent=1)+'\n')
