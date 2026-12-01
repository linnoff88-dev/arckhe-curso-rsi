ï»¿# Pesquisa e anêÂ¡lise editorial ê¢â¬â RSI v6.2

Data de corte e consulta: 25/09/2026. Curso aberto em portuguêÂªs. Os exemplos de trabalho sêÂ£o autorais e fictêÂ­cios. Esta pesquisa combina documentos primêÂ¡rios e anêÂ¡lise metodolêÂ³gica; nêÂ£o reproduz as transcriêÂ§êÂµes recebidas.

## 1. O que havia no projeto original

A pasta `../rsi/docs` continha trêÂªs transcriêÂ§êÂµes em alemêÂ£o (`material-1.txt` a `material-3.txt`), a anêÂ¡lise conceitual do usuêÂ¡rio (`material-0-analise-do-usuario.md`) e pesquisas sobre conceitos/riscos e aplicaêÂ§êÂµes. O projeto tambêÂ©m tinha imagens e estrutura de publicaêÂ§êÂ£o em preparaêÂ§êÂ£o. NêÂ£o foi identificado cêÂ³digo de um sistema RSI executêÂ¡vel nesses materiais. Portanto, o novo projeto êÂ© um curso sobre o assunto, nêÂ£o a documentaêÂ§êÂ£o de uma ferramenta operacional jêÂ¡ implementada.

O material 1 combina infraestrutura DSec, notêÂ­cias sobre pesquisa automatizada, robêÂ³tica e modelos recentes. O material 2 discute avaliaêÂ§êÂµes de capacidade, supervisêÂ£o, ritmo de desenvolvimento e propostas de governanêÂ§a. O material 3 aproxima pesquisa interna de laboratêÂ³rios, otimizaêÂ§êÂ£o de operaêÂ§êÂµes computacionais, ambientes de treinamento e riscos de atalhos. Os textos misturam relato têÂ©cnico, opiniêÂ£o e linguagem de divulgaêÂ§êÂ£o.

A contribuiêÂ§êÂ£o mais êÂºtil da anêÂ¡lise do usuêÂ¡rio êÂ© deslocar a atenêÂ§êÂ£o de ê¢â¬Åqual modelo êÂ© melhorê¢â¬Â para ê¢â¬Åcomo um sistema propêÂµe, mede e preserva melhoriasê¢â¬Â. Mantivemos essa linha no LOOP-R. ê¢â¬ÅIA Cultivadaê¢â¬Â e ê¢â¬ÅLOOP-Rê¢â¬Â sêÂ£o nomenclaturas conceituais do projeto; nêÂ£o as apresentamos como padrêÂµes reconhecidos universalmente.

## 2. Perguntas que orientaram a pesquisa

1. Qual componente muda: resposta, instruêÂ§êÂ£o, memêÂ³ria, ferramenta, cêÂ³digo do agente ou parêÂ¢metros do modelo?
2. Como a mudanêÂ§a êÂ© avaliada e quem controla essa avaliaêÂ§êÂ£o?
3. A melhoria transfere para tarefas reservadas ou sêÂ³ aumenta uma nota conhecida?
4. A nova versêÂ£o tambêÂ©m melhora a capacidade de descobrir melhorias futuras?
5. Qual parte do ciclo continua dependendo de julgamento humano, computaêÂ§êÂ£o, dados ou infraestrutura?
6. Qual aplicaêÂ§êÂ£o pode ser ensaiada com baixo custo, resultado observêÂ¡vel e possibilidade de reversêÂ£o?

Essas perguntas permitem ler projetos distintos sem transformar qualquer automaêÂ§êÂ£o em RSI. A fronteira terminolêÂ³gica nêÂ£o êÂ© consensual. O curso usa ê¢â¬ÅindêÂ­cio de recursêÂ£oê¢â¬Â quando existe um mecanismo de realimentaêÂ§êÂ£o, sem inferir crescimento indefinido.

## 3. Mecanismos e diferenêÂ§as fundamentais

### RevisêÂ£o durante o uso

Self-Refine estuda geraêÂ§êÂ£o, crêÂ­tica e revisêÂ£o iterativa usando um modelo, sem exigir treinamento adicional para o procedimento apresentado. Isso ajuda a distinguir melhorar a resposta atual de melhorar o processo que produzirêÂ¡ geraêÂ§êÂµes de sistemas. [Madaan e colaboradores, 2023](https://arxiv.org/abs/2303.17651).

Reflexion usa feedback em linguagem e memêÂ³ria episêÂ³dica para orientar tentativas posteriores sem atualizar os pesos. Uma memêÂ³ria de reflexêÂ£o êÂ© um mecanismo concreto de adaptaêÂ§êÂ£o durante a tarefa; nêÂ£o se deve descrevêÂª-la automaticamente como um novo modelo treinado. [Shinn e colaboradores, 2023](https://arxiv.org/abs/2303.11366).

### AlteraêÂ§êÂ£o do sistema que usa o modelo

A instruêÂ§êÂ£o, as ferramentas disponêÂ­veis e o procedimento de avaliaêÂ§êÂ£o podem mudar sem modificar parêÂ¢metros. Essa camada êÂ© a mais acessêÂ­vel nos exercêÂ­cios: alterar uma regra, manter referêÂªncias e comparar resultados. Os exercêÂ­cios sêÂ£o analogias operacionais, nêÂ£o reproduêÂ§êÂµes dos estudos.

A DGM mantêÂ©m variantes de agentes e propêÂµe alteraêÂ§êÂµes em seu cêÂ³digo. O artigo permite examinar a diferenêÂ§a entre busca exploratêÂ³ria e simples substituiêÂ§êÂ£o pela candidata com maior nota. [Zhang e colaboradores](https://arxiv.org/abs/2505.22954). O curso reserva a adoêÂ§êÂ£o para uma decisêÂ£o separada da exploraêÂ§êÂ£o.

### AlteraêÂ§êÂ£o de parêÂ¢metros e sinais de aprendizagem

Treinamento modifica valores internos a partir de dados e sinais de avaliaêÂ§êÂ£o. No trabalho Self-Rewarding Language Models, o modelo participa da produêÂ§êÂ£o de recompensas durante um procedimento de treinamento iterativo. Isso êÂ© diferente de pedir uma crêÂ­tica numa conversa. [Yuan e colaboradores, ICML 2024](https://arxiv.org/abs/2401.10020).

Um sistema pode combinar camadas, mas elas nêÂ£o sêÂ£o intercambiêÂ¡veis. Se falta uma referêÂªncia, melhorar a recuperaêÂ§êÂ£o pode resolver. Se uma avaliaêÂ§êÂ£o premia respostas inventadas, aumentar a quantidade de treinamento pode reforêÂ§ar o erro. A escolha da intervenêÂ§êÂ£o depende do diagnêÂ³stico, nêÂ£o da aparêÂªncia sofisticada da têÂ©cnica.

### Prova, teste e incerteza

A mêÂ¡quina de GêÂ¶del êÂ© uma proposta teêÂ³rica de autorreescrita condicionada êÂ  demonstraêÂ§êÂ£o de benefêÂ­cio dentro de seu formalismo. Suas premissas nêÂ£o devem ser confundidas com uma ferramenta disponêÂ­vel para uso cotidiano. Testes empêÂ­ricos oferecem evidêÂªncia sob condiêÂ§êÂµes, sem a mesma garantia formal. [Schmidhuber, 2003](https://people.idsia.ch/~juergen/gmweb2/gmweb2.html).

Na prêÂ¡tica editorial deste curso, a cadeia de evidêÂªncia êÂ©: hipêÂ³tese escrita ê¢â â candidata preservada ê¢â â comparaêÂ§êÂ£o ê¢â â validaêÂ§êÂ£o ê¢â â decisêÂ£o limitada. A conclusêÂ£o pode ser negativa. ê¢â¬ÅNêÂ£o obtivemos ganho confiêÂ¡velê¢â¬Â êÂ© informaêÂ§êÂ£o êÂºtil, desde que o registro permita entender o teste.

## 4. Matriz das evidêÂªncias consultadas

| Fonte primêÂ¡ria | O que sustenta no curso | Limite preservado |
|---|---|---|
| [AlphaEvolve, Google DeepMind](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) | Busca de programas com verificaêÂ§êÂ£o; melhoria local versus efeito no conjunto | Percentuais pertencem êÂ s condiêÂ§êÂµes e componentes divulgados |
| [DGM, artigo](https://arxiv.org/abs/2505.22954) | AlteraêÂ§êÂµes do agente e arquivo de variantes | Resultados em avaliaêÂ§êÂµes especêÂ­ficas, sem garantia geral |
| [DGM, relato dos autores](https://sakana.ai/dgm/) | Necessidade de conferir execuêÂ§êÂ£o e proteger avaliaêÂ§êÂ£o | A prêÂ³pria avaliaêÂ§êÂ£o pode ser explorada |
| [AI Scientist, Sakana](https://sakana.ai/ai-scientist-first-publication/) | AutomaêÂ§êÂ£o de etapas e experiêÂªncia com revisêÂ£o de artigo | Oficina vinculada ao ICLR, nêÂ£o conferêÂªncia principal |
| [DSec, DeepSeek](https://arxiv.org/abs/2609.22978) | Infraestrutura e preparaêÂ§êÂ£o de ambientes | Escala de execuêÂ§êÂ£o nêÂ£o êÂ© medida de descoberta cientêÂ­fica |
| [Pesquisa interna, OpenAI](https://openai.com/index/research-acceleration-view-inside-openai/) | Apoio de agentes êÂ  pesquisa sob direêÂ§êÂ£o humana | Relato e avaliaêÂ§êÂ£o da prêÂ³pria organizaêÂ§êÂ£o |
| [PadrêÂµes para IA, OpenAI](https://openai.com/index/building-standards-next-phase-ai/) | DiscussêÂ£o de controle e RSI | PosiêÂ§êÂ£o institucional; nêÂ£o êÂ© lei nem auditoria universal |
| [Horizonte de tarefas, METR](https://metr.org/notes/2026-01-22-time-horizon-limitations/) | Medidas dependem de domêÂ­nio e incerteza | Tempo humano equivalente nêÂ£o êÂ© duraêÂ§êÂ£o de autonomia |
| [ManipulaêÂ§êÂ£o da recompensa, Anthropic](https://www.anthropic.com/research/reward-tampering) | CritêÂ©rio incompleto e alteraêÂ§êÂ£o indevida do exame | ExperiêÂªncias controladas; nêÂ£o atribuir intenêÂ§êÂ£o humana |
| [Colapso com dados gerados](https://arxiv.org/abs/2305.17493) | Preservar origem e diversidade dos dados | NêÂ£o concluir que todo dado sintêÂ©tico êÂ© prejudicial |
| [Modelos que se autorrecompensam](https://arxiv.org/abs/2401.10020) | Julgamento automêÂ¡tico pode fazer parte do treinamento | Uma preferêÂªncia automêÂ¡tica nêÂ£o êÂ© uma verdade factual |
| [Epoch: necessidade de experimentos](https://epoch.ai/gradient-updates/the-software-intelligence-explosion-debate-needs-experiments) | Debate sobre retornos e gargalos permanece empêÂ­rico | Texto de anêÂ¡lise dos autores, nêÂ£o previsêÂ£o garantida |
| [Reflexion](https://arxiv.org/abs/2303.11366) | Feedback verbal e memêÂ³ria sem atualizar pesos | AdaptaêÂ§êÂ£o de tentativas nêÂ£o equivale êÂ  autonomia geral |
| [Self-Refine](https://arxiv.org/abs/2303.17651) | RevisêÂ£o iterativa de respostas | Resultado da tarefa e melhoria do sistema sêÂ£o distintos |
| [MêÂ¡quina de GêÂ¶del](https://people.idsia.ch/~juergen/gmweb2/gmweb2.html) | Autorreescrita teoricamente condicionada a prova | Premissas formais nêÂ£o viram garantia prêÂ¡tica automaticamente |

## 5. Por que o ciclo pode desacelerar

Um modelo conceitual êÂºtil separa capacidade de propor, capacidade de testar e capacidade de reconhecer uma melhoria. Aumentar apenas uma delas pode deslocar o gargalo. Uma fila maior de propostas nêÂ£o produz necessariamente mais conclusêÂµes vêÂ¡lidas.

HêÂ¡ pelo menos seis restriêÂ§êÂµes prêÂ¡ticas: orêÂ§amento computacional, qualidade dos dados, tempo de execuêÂ§êÂ£o, validade da avaliaêÂ§êÂ£o, integraêÂ§êÂ£o da mudanêÂ§a e supervisêÂ£o. Uma ideia pode funcionar num teste pequeno e nêÂ£o conservar o ganho em outro contexto. AlêÂ©m disso, examinar muitas candidatas aumenta a oportunidade de selecionar uma que teve sorte nos casos conhecidos.

O debate sobre explosêÂ£o de inteligêÂªncia de software exige distinguir hipêÂ³teses de retornos crescentes e limitaêÂ§êÂµes fêÂ­sicas. O texto da Epoch argumenta pela necessidade de experimentos, sem resolver a questêÂ£o por uma extrapolaêÂ§êÂ£o êÂºnica. [Anson Ho e Parker Whitfill, 2025](https://epoch.ai/gradient-updates/the-software-intelligence-explosion-debate-needs-experiments).

NêÂ£o usamos uma sêÂ©rie de ê¢â¬ÅQI 100 ê¢â â 120 ê¢â â 150ê¢â¬Â como modelo quantitativo. Essa imagem das transcriêÂ§êÂµes nêÂ£o fornece unidade operacional, funêÂ§êÂ£o de ganho ou custo. Uma anêÂ¡lise verificêÂ¡vel precisa dizer qual capacidade foi medida, em qual tarefa e contra qual comparaêÂ§êÂ£o.

## 6. Como aplicar sem prometer RSI autêÂ´noma

O curso propêÂµe trêÂªs aplicaêÂ§êÂµes: respostas apoiadas numa polêÂ­tica, questêÂµes apoiadas num texto e extraêÂ§êÂ£o de aêÂ§êÂµes apoiada em notas. Todas permitem verificar referêÂªncia e lacunas. A saêÂ­da êÂ© um rascunho revisêÂ¡vel, sem envio automêÂ¡tico nem decisêÂ£o externa.

Uma experiêÂªncia comeêÂ§a com dois critêÂ©rios obrigatêÂ³rios: fidelidade êÂ  referêÂªncia e ausêÂªncia de fatos inventados. CritêÂ©rios de preferêÂªncia, como concisêÂ£o, sêÂ³ entram depois. A comparaêÂ§êÂ£o usa as mesmas tarefas e registra tambêÂ©m o esforêÂ§o humano. NêÂ£o basta reduzir o tempo de geraêÂ§êÂ£o se a conferêÂªncia ficou mais trabalhosa.

Os casos de desenvolvimento ajudam a ajustar. Os casos reservados sêÂ£o preparados antes e usados posteriormente. Quando o avaliador revela seus erros êÂ  etapa de revisêÂ£o repetidamente, aquela avaliaêÂ§êÂ£o perde parte de sua independêÂªncia. Uma futura rodada deve reconhecer isso e preparar novos casos.

Para ampliar o projeto, a ficha precisa virar um acordo operacional: dados permitidos, aêÂ§êÂµes permitidas, limites de gasto, evidêÂªncias exigidas, responsêÂ¡vel final e reversêÂ£o. A equipe têÂ©cnica deverêÂ¡ implementar permissêÂµes reais. Escrever ê¢â¬ÅnêÂ£o faêÂ§aê¢â¬Â num pedido nêÂ£o êÂ© uma barreira têÂ©cnica.

## 7. DecisêÂµes sobre alegaêÂ§êÂµes do material recebido

| AlegaêÂ§êÂ£o ou enquadramento | DecisêÂ£o editorial |
|---|---|
| Toda melhoria de resposta êÂ© RSI | Corrigido: distinguir resposta, sistema e capacidade de melhoria |
| LOOP-R e IA Cultivada como nomes cientêÂ­ficos universais | Identificados como organizaêÂ§êÂ£o conceitual do projeto |
| DSec comprova autonomia integral | NêÂ£o adotado; infraestrutura êÂ© um componente |
| Artigo do AI Scientist aceito no ICLR | Qualificado como oficina ligada êÂ  conferêÂªncia |
| Tempo de agentes equivale a progresso cientêÂ­fico | NêÂ£o adotado; atividade e contribuiêÂ§êÂ£o sêÂ£o diferentes |
| Vazamentos e comparaêÂ§êÂµes entre modelos comerciais | NêÂ£o usados como base do currêÂ­culo |
| AlegaêÂ§êÂ£o sobre soluêÂ§êÂ£o do problema do milêÂªnio Navierê¢â¬âStokes | NêÂ£o verificada nesta pesquisa; omitida do curso |
| PrevisêÂµes de superinteligêÂªncia em datas exatas | Tratadas como cenêÂ¡rios, sem calendêÂ¡rio garantido |
| Ferramentas ou polêÂ­ticas tornam todo ensaio seguro | NêÂ£o adotado; condiêÂ§êÂµes e implementaêÂ§êÂ£o importam |

## 8. MêÂ©todo e limitaêÂ§êÂµes desta pesquisa

Busca iniciada pelo roteiro agent-reach. Exa nêÂ£o estava configurado no mcporter; foi usado o mecanismo web disponêÂ­vel. Consultamos documentos dos autores, organizaêÂ§êÂµes responsêÂ¡veis e artigos no arXiv. O acesso êÂ  pêÂ¡gina da Nature falhou; usamos a versêÂ£o dos autores sobre dados recursivos. A documentaêÂ§êÂ£o DSPy devolveu conteêÂºdo insuficiente e nêÂ£o foi usada para orientar passos de uso.

NêÂ£o executamos nem reproduzimos os estudos DGM, AlphaEvolve ou DSec. NêÂ£o medimos eficêÂ¡cia de modelos comerciais. NêÂ£o houve teste com alunos humanos reais. A revisêÂ£o de compreensêÂ£o do curso êÂ© simulada, distinta da auditoria automêÂ¡tica do HTML e do teste funcional do motor.

Os percentuais didêÂ¡ticos, os personagens e as polêÂ­ticas de exemplo sêÂ£o fictêÂ­cios. Resultados reportados por laboratêÂ³rios mantêÂªm a atribuiêÂ§êÂ£o aos autores. O curso deve ser atualizado se o estado das evidêÂªncias mudar, sem trocar automaticamente a versêÂ£o publicada apenas por novas manchetes.


## 9. LOOP-R e conhecimento aprovado ê¢â¬â atualizaêÂ§êÂ£o de 25/09/2026

A pedido do usuêÂ¡rio, o curso passou a aplicar explicitamente o projeto [LOOP-R](https://linnoff88-dev.github.io/arckhe-curso-rsi/ Foram consultados o README, a visêÂ£o de produto, a crêÂ­tica de viabilidade e as instruêÂ§êÂµes do runner no repositêÂ³rio local. NêÂ£o executamos seus agentes nem reproduzimos o exemplo de negêÂ³cio.

A adoêÂ§êÂ£o de uma candidata êÂ© diferente de reutilizar uma versêÂ£o jêÂ¡ aprovada. No fluxo com revisêÂ£o humana, avaliaêÂ§êÂ£o favorêÂ¡vel e decisêÂ£o registrada permitem a promoêÂ§êÂ£o. A versêÂ£o vigente passa a orientar usos futuros dentro da autorizaêÂ§êÂ£o. Repetir a mesma tarefa nêÂ£o exige repetir a mesma aprovaêÂ§êÂ£o. Nova candidata, ampliaêÂ§êÂ£o de escopo, mudanêÂ§a relevante de referêÂªncia ou falha exigem tratamento prêÂ³prio.

O curso usa ê¢â¬Åconhecimento aprovadoê¢â¬Â para uma regra ou informaêÂ§êÂ£o aceita com fonte, versêÂ£o, evidêÂªncia, responsêÂ¡vel, escopo e validade. NêÂ£o afirma que aprovaêÂ§êÂ£o transforma uma alegaêÂ§êÂ£o em verdade, altera os pesos do modelo ou cria memêÂ³ria persistente sem implementaêÂ§êÂ£o. A ficha separa aprovaêÂ§êÂ£o de resultado isolado de autorizaêÂ§êÂ£o de reutilizaêÂ§êÂ£o. AêÂ§êÂµes externas mantêÂªm seus prêÂ³prios limites de autorizaêÂ§êÂ£o.

A responsabilidade de aprovar inclui considerar os usos futuros e a propagaêÂ§êÂ£o de erro. SuspensêÂ£o e revogaêÂ§êÂ£o interrompem o uso afetado, preservando histêÂ³rico e possibilidade de reversêÂ£o. O registro êÂ© um recurso de controle; nêÂ£o garante que um sistema real consiga detectar todo erro ou evitar toda regressêÂ£o.

O conteêÂºdo e as fichas de prêÂ¡tica estêÂ£o em PT/EN/ES. Esta anêÂ¡lise editorial permanece em portuguêÂªs, explicitado nas pêÂ¡ginas traduzidas.
