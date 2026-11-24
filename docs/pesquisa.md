# Pesquisa e anÃ¡lise editorial â€” RSI v6.2

Data de corte e consulta: 25/09/2026. Curso aberto em portuguÃªs. Os exemplos de trabalho sÃ£o autorais e fictÃ­cios. Esta pesquisa combina documentos primÃ¡rios e anÃ¡lise metodolÃ³gica; nÃ£o reproduz as transcriÃ§Ãµes recebidas.

## 1. O que havia no projeto original

A pasta `../rsi/docs` continha trÃªs transcriÃ§Ãµes em alemÃ£o (`material-1.txt` a `material-3.txt`), a anÃ¡lise conceitual do usuÃ¡rio (`material-0-analise-do-usuario.md`) e pesquisas sobre conceitos/riscos e aplicaÃ§Ãµes. O projeto tambÃ©m tinha imagens e estrutura de publicaÃ§Ã£o em preparaÃ§Ã£o. NÃ£o foi identificado cÃ³digo de um sistema RSI executÃ¡vel nesses materiais. Portanto, o novo projeto Ã© um curso sobre o assunto, nÃ£o a documentaÃ§Ã£o de uma ferramenta operacional jÃ¡ implementada.

O material 1 combina infraestrutura DSec, notÃ­cias sobre pesquisa automatizada, robÃ³tica e modelos recentes. O material 2 discute avaliaÃ§Ãµes de capacidade, supervisÃ£o, ritmo de desenvolvimento e propostas de governanÃ§a. O material 3 aproxima pesquisa interna de laboratÃ³rios, otimizaÃ§Ã£o de operaÃ§Ãµes computacionais, ambientes de treinamento e riscos de atalhos. Os textos misturam relato tÃ©cnico, opiniÃ£o e linguagem de divulgaÃ§Ã£o.

A contribuiÃ§Ã£o mais Ãºtil da anÃ¡lise do usuÃ¡rio Ã© deslocar a atenÃ§Ã£o de â€œqual modelo Ã© melhorâ€ para â€œcomo um sistema propÃµe, mede e preserva melhoriasâ€. Mantivemos essa linha no LOOP-R. â€œIA Cultivadaâ€ e â€œLOOP-Râ€ sÃ£o nomenclaturas conceituais do projeto; nÃ£o as apresentamos como padrÃµes reconhecidos universalmente.

## 2. Perguntas que orientaram a pesquisa

1. Qual componente muda: resposta, instruÃ§Ã£o, memÃ³ria, ferramenta, cÃ³digo do agente ou parÃ¢metros do modelo?
2. Como a mudanÃ§a Ã© avaliada e quem controla essa avaliaÃ§Ã£o?
3. A melhoria transfere para tarefas reservadas ou sÃ³ aumenta uma nota conhecida?
4. A nova versÃ£o tambÃ©m melhora a capacidade de descobrir melhorias futuras?
5. Qual parte do ciclo continua dependendo de julgamento humano, computaÃ§Ã£o, dados ou infraestrutura?
6. Qual aplicaÃ§Ã£o pode ser ensaiada com baixo custo, resultado observÃ¡vel e possibilidade de reversÃ£o?

Essas perguntas permitem ler projetos distintos sem transformar qualquer automaÃ§Ã£o em RSI. A fronteira terminolÃ³gica nÃ£o Ã© consensual. O curso usa â€œindÃ­cio de recursÃ£oâ€ quando existe um mecanismo de realimentaÃ§Ã£o, sem inferir crescimento indefinido.

## 3. Mecanismos e diferenÃ§as fundamentais

### RevisÃ£o durante o uso

Self-Refine estuda geraÃ§Ã£o, crÃ­tica e revisÃ£o iterativa usando um modelo, sem exigir treinamento adicional para o procedimento apresentado. Isso ajuda a distinguir melhorar a resposta atual de melhorar o processo que produzirÃ¡ geraÃ§Ãµes de sistemas. [Madaan e colaboradores, 2023](https://arxiv.org/abs/2303.17651).

Reflexion usa feedback em linguagem e memÃ³ria episÃ³dica para orientar tentativas posteriores sem atualizar os pesos. Uma memÃ³ria de reflexÃ£o Ã© um mecanismo concreto de adaptaÃ§Ã£o durante a tarefa; nÃ£o se deve descrevÃª-la automaticamente como um novo modelo treinado. [Shinn e colaboradores, 2023](https://arxiv.org/abs/2303.11366).

### AlteraÃ§Ã£o do sistema que usa o modelo

A instruÃ§Ã£o, as ferramentas disponÃ­veis e o procedimento de avaliaÃ§Ã£o podem mudar sem modificar parÃ¢metros. Essa camada Ã© a mais acessÃ­vel nos exercÃ­cios: alterar uma regra, manter referÃªncias e comparar resultados. Os exercÃ­cios sÃ£o analogias operacionais, nÃ£o reproduÃ§Ãµes dos estudos.

A DGM mantÃ©m variantes de agentes e propÃµe alteraÃ§Ãµes em seu cÃ³digo. O artigo permite examinar a diferenÃ§a entre busca exploratÃ³ria e simples substituiÃ§Ã£o pela candidata com maior nota. [Zhang e colaboradores](https://arxiv.org/abs/2505.22954). O curso reserva a adoÃ§Ã£o para uma decisÃ£o separada da exploraÃ§Ã£o.

### AlteraÃ§Ã£o de parÃ¢metros e sinais de aprendizagem

Treinamento modifica valores internos a partir de dados e sinais de avaliaÃ§Ã£o. No trabalho Self-Rewarding Language Models, o modelo participa da produÃ§Ã£o de recompensas durante um procedimento de treinamento iterativo. Isso Ã© diferente de pedir uma crÃ­tica numa conversa. [Yuan e colaboradores, ICML 2024](https://arxiv.org/abs/2401.10020).

Um sistema pode combinar camadas, mas elas nÃ£o sÃ£o intercambiÃ¡veis. Se falta uma referÃªncia, melhorar a recuperaÃ§Ã£o pode resolver. Se uma avaliaÃ§Ã£o premia respostas inventadas, aumentar a quantidade de treinamento pode reforÃ§ar o erro. A escolha da intervenÃ§Ã£o depende do diagnÃ³stico, nÃ£o da aparÃªncia sofisticada da tÃ©cnica.

### Prova, teste e incerteza

A mÃ¡quina de GÃ¶del Ã© uma proposta teÃ³rica de autorreescrita condicionada Ã  demonstraÃ§Ã£o de benefÃ­cio dentro de seu formalismo. Suas premissas nÃ£o devem ser confundidas com uma ferramenta disponÃ­vel para uso cotidiano. Testes empÃ­ricos oferecem evidÃªncia sob condiÃ§Ãµes, sem a mesma garantia formal. [Schmidhuber, 2003](https://people.idsia.ch/~juergen/gmweb2/gmweb2.html).

Na prÃ¡tica editorial deste curso, a cadeia de evidÃªncia Ã©: hipÃ³tese escrita â†’ candidata preservada â†’ comparaÃ§Ã£o â†’ validaÃ§Ã£o â†’ decisÃ£o limitada. A conclusÃ£o pode ser negativa. â€œNÃ£o obtivemos ganho confiÃ¡velâ€ Ã© informaÃ§Ã£o Ãºtil, desde que o registro permita entender o teste.

## 4. Matriz das evidÃªncias consultadas

| Fonte primÃ¡ria | O que sustenta no curso | Limite preservado |
|---|---|---|
| [AlphaEvolve, Google DeepMind](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) | Busca de programas com verificaÃ§Ã£o; melhoria local versus efeito no conjunto | Percentuais pertencem Ã s condiÃ§Ãµes e componentes divulgados |
| [DGM, artigo](https://arxiv.org/abs/2505.22954) | AlteraÃ§Ãµes do agente e arquivo de variantes | Resultados em avaliaÃ§Ãµes especÃ­ficas, sem garantia geral |
| [DGM, relato dos autores](https://sakana.ai/dgm/) | Necessidade de conferir execuÃ§Ã£o e proteger avaliaÃ§Ã£o | A prÃ³pria avaliaÃ§Ã£o pode ser explorada |
| [AI Scientist, Sakana](https://sakana.ai/ai-scientist-first-publication/) | AutomaÃ§Ã£o de etapas e experiÃªncia com revisÃ£o de artigo | Oficina vinculada ao ICLR, nÃ£o conferÃªncia principal |
| [DSec, DeepSeek](https://arxiv.org/abs/2609.22978) | Infraestrutura e preparaÃ§Ã£o de ambientes | Escala de execuÃ§Ã£o nÃ£o Ã© medida de descoberta cientÃ­fica |
| [Pesquisa interna, OpenAI](https://openai.com/index/research-acceleration-view-inside-openai/) | Apoio de agentes Ã  pesquisa sob direÃ§Ã£o humana | Relato e avaliaÃ§Ã£o da prÃ³pria organizaÃ§Ã£o |
| [PadrÃµes para IA, OpenAI](https://openai.com/index/building-standards-next-phase-ai/) | DiscussÃ£o de controle e RSI | PosiÃ§Ã£o institucional; nÃ£o Ã© lei nem auditoria universal |
| [Horizonte de tarefas, METR](https://metr.org/notes/2026-01-22-time-horizon-limitations/) | Medidas dependem de domÃ­nio e incerteza | Tempo humano equivalente nÃ£o Ã© duraÃ§Ã£o de autonomia |
| [ManipulaÃ§Ã£o da recompensa, Anthropic](https://www.anthropic.com/research/reward-tampering) | CritÃ©rio incompleto e alteraÃ§Ã£o indevida do exame | ExperiÃªncias controladas; nÃ£o atribuir intenÃ§Ã£o humana |
| [Colapso com dados gerados](https://arxiv.org/abs/2305.17493) | Preservar origem e diversidade dos dados | NÃ£o concluir que todo dado sintÃ©tico Ã© prejudicial |
| [Modelos que se autorrecompensam](https://arxiv.org/abs/2401.10020) | Julgamento automÃ¡tico pode fazer parte do treinamento | Uma preferÃªncia automÃ¡tica nÃ£o Ã© uma verdade factual |
| [Epoch: necessidade de experimentos](https://epoch.ai/gradient-updates/the-software-intelligence-explosion-debate-needs-experiments) | Debate sobre retornos e gargalos permanece empÃ­rico | Texto de anÃ¡lise dos autores, nÃ£o previsÃ£o garantida |
| [Reflexion](https://arxiv.org/abs/2303.11366) | Feedback verbal e memÃ³ria sem atualizar pesos | AdaptaÃ§Ã£o de tentativas nÃ£o equivale Ã  autonomia geral |
| [Self-Refine](https://arxiv.org/abs/2303.17651) | RevisÃ£o iterativa de respostas | Resultado da tarefa e melhoria do sistema sÃ£o distintos |
| [MÃ¡quina de GÃ¶del](https://people.idsia.ch/~juergen/gmweb2/gmweb2.html) | Autorreescrita teoricamente condicionada a prova | Premissas formais nÃ£o viram garantia prÃ¡tica automaticamente |

## 5. Por que o ciclo pode desacelerar

Um modelo conceitual Ãºtil separa capacidade de propor, capacidade de testar e capacidade de reconhecer uma melhoria. Aumentar apenas uma delas pode deslocar o gargalo. Uma fila maior de propostas nÃ£o produz necessariamente mais conclusÃµes vÃ¡lidas.

HÃ¡ pelo menos seis restriÃ§Ãµes prÃ¡ticas: orÃ§amento computacional, qualidade dos dados, tempo de execuÃ§Ã£o, validade da avaliaÃ§Ã£o, integraÃ§Ã£o da mudanÃ§a e supervisÃ£o. Uma ideia pode funcionar num teste pequeno e nÃ£o conservar o ganho em outro contexto. AlÃ©m disso, examinar muitas candidatas aumenta a oportunidade de selecionar uma que teve sorte nos casos conhecidos.

O debate sobre explosÃ£o de inteligÃªncia de software exige distinguir hipÃ³teses de retornos crescentes e limitaÃ§Ãµes fÃ­sicas. O texto da Epoch argumenta pela necessidade de experimentos, sem resolver a questÃ£o por uma extrapolaÃ§Ã£o Ãºnica. [Anson Ho e Parker Whitfill, 2025](https://epoch.ai/gradient-updates/the-software-intelligence-explosion-debate-needs-experiments).

NÃ£o usamos uma sÃ©rie de â€œQI 100 â†’ 120 â†’ 150â€ como modelo quantitativo. Essa imagem das transcriÃ§Ãµes nÃ£o fornece unidade operacional, funÃ§Ã£o de ganho ou custo. Uma anÃ¡lise verificÃ¡vel precisa dizer qual capacidade foi medida, em qual tarefa e contra qual comparaÃ§Ã£o.

## 6. Como aplicar sem prometer RSI autÃ´noma

O curso propÃµe trÃªs aplicaÃ§Ãµes: respostas apoiadas numa polÃ­tica, questÃµes apoiadas num texto e extraÃ§Ã£o de aÃ§Ãµes apoiada em notas. Todas permitem verificar referÃªncia e lacunas. A saÃ­da Ã© um rascunho revisÃ¡vel, sem envio automÃ¡tico nem decisÃ£o externa.

Uma experiÃªncia comeÃ§a com dois critÃ©rios obrigatÃ³rios: fidelidade Ã  referÃªncia e ausÃªncia de fatos inventados. CritÃ©rios de preferÃªncia, como concisÃ£o, sÃ³ entram depois. A comparaÃ§Ã£o usa as mesmas tarefas e registra tambÃ©m o esforÃ§o humano. NÃ£o basta reduzir o tempo de geraÃ§Ã£o se a conferÃªncia ficou mais trabalhosa.

Os casos de desenvolvimento ajudam a ajustar. Os casos reservados sÃ£o preparados antes e usados posteriormente. Quando o avaliador revela seus erros Ã  etapa de revisÃ£o repetidamente, aquela avaliaÃ§Ã£o perde parte de sua independÃªncia. Uma futura rodada deve reconhecer isso e preparar novos casos.

Para ampliar o projeto, a ficha precisa virar um acordo operacional: dados permitidos, aÃ§Ãµes permitidas, limites de gasto, evidÃªncias exigidas, responsÃ¡vel final e reversÃ£o. A equipe tÃ©cnica deverÃ¡ implementar permissÃµes reais. Escrever â€œnÃ£o faÃ§aâ€ num pedido nÃ£o Ã© uma barreira tÃ©cnica.

## 7. DecisÃµes sobre alegaÃ§Ãµes do material recebido

| AlegaÃ§Ã£o ou enquadramento | DecisÃ£o editorial |
|---|---|
| Toda melhoria de resposta Ã© RSI | Corrigido: distinguir resposta, sistema e capacidade de melhoria |
| LOOP-R e IA Cultivada como nomes cientÃ­ficos universais | Identificados como organizaÃ§Ã£o conceitual do projeto |
| DSec comprova autonomia integral | NÃ£o adotado; infraestrutura Ã© um componente |
| Artigo do AI Scientist aceito no ICLR | Qualificado como oficina ligada Ã  conferÃªncia |
| Tempo de agentes equivale a progresso cientÃ­fico | NÃ£o adotado; atividade e contribuiÃ§Ã£o sÃ£o diferentes |
| Vazamentos e comparaÃ§Ãµes entre modelos comerciais | NÃ£o usados como base do currÃ­culo |
| AlegaÃ§Ã£o sobre soluÃ§Ã£o do problema do milÃªnio Navierâ€“Stokes | NÃ£o verificada nesta pesquisa; omitida do curso |
| PrevisÃµes de superinteligÃªncia em datas exatas | Tratadas como cenÃ¡rios, sem calendÃ¡rio garantido |
| Ferramentas ou polÃ­ticas tornam todo ensaio seguro | NÃ£o adotado; condiÃ§Ãµes e implementaÃ§Ã£o importam |

## 8. MÃ©todo e limitaÃ§Ãµes desta pesquisa

Busca iniciada pelo roteiro agent-reach. Exa nÃ£o estava configurado no mcporter; foi usado o mecanismo web disponÃ­vel. Consultamos documentos dos autores, organizaÃ§Ãµes responsÃ¡veis e artigos no arXiv. O acesso Ã  pÃ¡gina da Nature falhou; usamos a versÃ£o dos autores sobre dados recursivos. A documentaÃ§Ã£o DSPy devolveu conteÃºdo insuficiente e nÃ£o foi usada para orientar passos de uso.

NÃ£o executamos nem reproduzimos os estudos DGM, AlphaEvolve ou DSec. NÃ£o medimos eficÃ¡cia de modelos comerciais. NÃ£o houve teste com alunos humanos reais. A revisÃ£o de compreensÃ£o do curso Ã© simulada, distinta da auditoria automÃ¡tica do HTML e do teste funcional do motor.

Os percentuais didÃ¡ticos, os personagens e as polÃ­ticas de exemplo sÃ£o fictÃ­cios. Resultados reportados por laboratÃ³rios mantÃªm a atribuiÃ§Ã£o aos autores. O curso deve ser atualizado se o estado das evidÃªncias mudar, sem trocar automaticamente a versÃ£o publicada apenas por novas manchetes.


## 9. LOOP-R e conhecimento aprovado â€” atualizaÃ§Ã£o de 25/09/2026

A pedido do usuÃ¡rio, o curso passou a aplicar explicitamente o projeto [LOOP-R](https://linnoff88-dev.github.io/ Foram consultados o README, a visÃ£o de produto, a crÃ­tica de viabilidade e as instruÃ§Ãµes do runner no repositÃ³rio local. NÃ£o executamos seus agentes nem reproduzimos o exemplo de negÃ³cio.

A adoÃ§Ã£o de uma candidata Ã© diferente de reutilizar uma versÃ£o jÃ¡ aprovada. No fluxo com revisÃ£o humana, avaliaÃ§Ã£o favorÃ¡vel e decisÃ£o registrada permitem a promoÃ§Ã£o. A versÃ£o vigente passa a orientar usos futuros dentro da autorizaÃ§Ã£o. Repetir a mesma tarefa nÃ£o exige repetir a mesma aprovaÃ§Ã£o. Nova candidata, ampliaÃ§Ã£o de escopo, mudanÃ§a relevante de referÃªncia ou falha exigem tratamento prÃ³prio.

O curso usa â€œconhecimento aprovadoâ€ para uma regra ou informaÃ§Ã£o aceita com fonte, versÃ£o, evidÃªncia, responsÃ¡vel, escopo e validade. NÃ£o afirma que aprovaÃ§Ã£o transforma uma alegaÃ§Ã£o em verdade, altera os pesos do modelo ou cria memÃ³ria persistente sem implementaÃ§Ã£o. A ficha separa aprovaÃ§Ã£o de resultado isolado de autorizaÃ§Ã£o de reutilizaÃ§Ã£o. AÃ§Ãµes externas mantÃªm seus prÃ³prios limites de autorizaÃ§Ã£o.

A responsabilidade de aprovar inclui considerar os usos futuros e a propagaÃ§Ã£o de erro. SuspensÃ£o e revogaÃ§Ã£o interrompem o uso afetado, preservando histÃ³rico e possibilidade de reversÃ£o. O registro Ã© um recurso de controle; nÃ£o garante que um sistema real consiga detectar todo erro ou evitar toda regressÃ£o.

O conteÃºdo e as fichas de prÃ¡tica estÃ£o em PT/EN/ES. Esta anÃ¡lise editorial permanece em portuguÃªs, explicitado nas pÃ¡ginas traduzidas.
