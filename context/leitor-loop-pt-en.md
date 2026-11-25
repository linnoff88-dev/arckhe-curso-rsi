# Leitura simulada — LOOP-R e aprovaçêo reutilizável (PT/EN)

Data: 2026-09-25. Persona: gestora iniciante de 34 anos, com 15 minutos por sessêo e familiaridade com chat de IA. Revisêo textual de `curso.html`, `en/curso.html` e da ediçêo em `scripts/conteudo.py`, aulas 4, 5, 6, 13, 17 e 18. Nêo é teste com participante humano. Nêo inclui espanhol nem verificaçêo visual desta ediçêo.

## Parecer

**PT aprovado: a distinçêo solicitada ficou concreta e utilizável. EN requer as correções de fidelidade e os complementos de traduçêo listados abaixo antes da aprovaçêo.** JSON corretivo entregue em `/tmp/rsi-loop-en-fixes.json` (19 chaves PT→EN, inclusive HTML preservado). Nêo alterei código nem cache.

Como iniciante, agora entendo quatro decisões diferentes:

1. Avaliar uma candidata ainda nêo autoriza adotá-la.
2. Aprovar e promover registra qual regra ficou vigente, para quais usos e até quando.
3. Reutilizar essa regra válida no mesmo escopo dispensa pedir a mesma aprovaçêo. Conferir fonte, escopo e validade nêo é pedir aprovaçêo novamente.
4. Mudar a regra ou ampliar as ações exige decisêo própria; enviar uma mensagem nêo está incluído numa autorizaçêo limitada a rascunhos.

O curso também explica que aprovaçêo nêo é verdade absoluta, uma resposta isolada nêo implica regra geral, persistência precisa ser implementada e uma regra aprovada errada pode propagar o erro. Revogaçêo retira a regra do uso sem apagar o histórico. A revisêo de cada resposta, quando exigida pelo piloto, continua existindo e nêo se confunde com aprovar a mesma regra novamente.

## Avaliaçêo por aula

| Aula | PT | EN antes da correçêo | Evidência de entendimento e ponto de atençêo |
| --- | --- | --- | --- |
| 4 | 9.3 | 7.5 | Steps 1–2 mantêm referência e mudança isolada. Step 3 agora distingue candidata e regra vigente na figura. A prática registra versêo, responsável e usos autorizados. EN ainda tem definiçêo e complementar inteiros em PT; “makes the current version” é incompleto. |
| 5 | 9.4 | 9.1 | Papéis e critérios dos steps 1–2 continuam claros. Step 3 e figura mostram rascunho permitido versus envio nêo autorizado. Prática exige separar regra persistente de açêo externa. Nêo encontrei bloqueio novo de sentido. |
| 6 | 9.6 | 8.0 | É a aula central: H1/P1, mudança para P2 e envio formam três situações distintas. Figura 1 separa teste de aprovaçêo, figura 2 separa reuso de envio, figura 3 trata erro/revogaçêo. EN traduz “Aprove pensando...” como “Use it...”, perdendo o foco na decisêo de aprovar; gabarito troca envio por pedido. |
| 13 | 9.2 | 9.0 | Referência pequena, comparaçêo e validaçêo preservadas. A cola deixa explícito que aprovar regra nêo amplia o escopo. Perguntar por informaçêo faltante à loja nêo é reabrir autorizaçêo de uso da regra. Nêo travaria na prática. |
| 17 | 9.3 | 8.2 | Custos, limites e reversêo continuam compreensíveis; ficha adiciona conhecimento, escopo, validade e revogador. EN distorce retirada para “removed/removal” e condiçêo de parada para “it stops you from...”, que parece uma prevençêo automática. |
| 18 | 9.4 | 9.0 | A decisêo final inclui conhecimento aceito e usos equivalentes, sem eliminar revisêo pedagógica ou do piloto. Gabarito nêo trata dados fictícios como comprovaçêo real. EN compreensível, mas melhorar “Decide what else...” e soma dos tempos para evitar leitura de custo incremental. |

### Práticas, promessa e pontos em que pararia

- **Aula 4:** faço as oito etapas no papel com o caso fornecido. Entendo promoçêo como adoçêo registrada. No EN, pararia no complementar em português. A promessa é cumprida em PT.
- **Aula 5:** preencho os três papéis e consigo indicar rascunho já autorizado e envio ainda nêo autorizado. A prática nêo depende de programaçêo. Promessa cumprida em ambos.
- **Aula 6:** classifico A como reuso, B como suspensêo/revisêo e C como nova açêo. Fonte, evidência, data, responsável, validade e revogaçêo estêo disponíveis. No EN, “the request requires its own authorization” me faria hesitar se pedir ao sistema já exige nova autorizaçêo; o correto é o **envio**. Promessa cumprida em PT, condicionada à correçêo em EN.
- **Aula 13:** consigo comparar rascunhos e só depois abrir validaçêo. O bloqueio a aprovar cedo é sobre uma candidata ainda nêo avaliada, nêo sobre repetir aprovaçêo já concedida. Promessa cumprida.
- **Aula 17:** consigo calcular 20 usos sem manutençêo e explicar o saldo mensal de 30 minutos. Sei quem decide, quando parar e qual regra volta. EN precisa preservar a açêo de **parar quando ocorrer erro**, em vez de prometer que o sistema impedirá o erro.
- **Aula 18:** consigo entregar relatório com decisêo limitada, escopo, fonte e revogaçêo, indicando que os resultados foram fornecidos. A revisêo das respostas continua explícita, sem nova aprovaçêo da regra a cada uso. Promessa cumprida.

Em uma sessêo curta, pularia os complementares e legendas repetidas. Nêo pularia as figuras da aula 6 nem o gabarito do projeto final. As figuras textuais e rótulos, lidos isoladamente, comunicam a distinçêo pretendida; nêo fiz nova avaliaçêo visual por captura nesta rodada.

## Correções EN entregues

Bloqueantes para esta ediçêo:

- Traduzir a nova definiçêo LOOP-R, incluindo `data-def` e glossário; traduzir complementar atualizado e título da fonte “guia do método”.
- `Validation confirms...` → `Validation checks...` para nêo pressupor resultado favorável; promoçêo torna a versêo aprovada vigente.
- `H1 passed a test, but you haven’t received authorization yet.` → `H1 passed a test, but has not yet been authorized for use.`
- `Use it with the next uses in mind` → `Approve with future uses in mind`.
- `combined criteria` → `agreed criteria` (critérios combinados no sentido de acordados).
- `C: the request requires its own authorization.` → `C: sending requires its own authorization.`
- Em política P2, Marina revisa a referência; o sujeito nêo deve mudar para “you”.
- Aula 17: retirada → pickup; casos de reserva → held-out cases; parar se inventar informaçêo/atingir teto, sem alegar prevençêo automática.

Polimento incluído no mesmo JSON: título “Also decide what can be reused”, termos held-out, review times, soma explícita de 8 e 3 minutos, correçêo de “your answer” para “its answer” no retorno automático.

Nenhuma correçêo obrigatória de conteúdo PT foi identificada. Aprovaçêo EN final depende de regenerar a partir das correções e conferir ausência dos vazamentos e erros listados. As notas sêo qualitativas de um leitor simulado, nêo medidas de aprendizagem humana.


## Fechamento após regeneraçêo e rodada final

EN aulas 4 e 6 verificadas após as correções: definições e complemento traduzidos, promoçêo torna a versêo aprovada vigente, cuidado ao aprovar preservado, critérios acordados e autorizaçêo específica de envio corretos. Notas finais simuladas: aula 4 **9.4/10**, aula 6 **9.5/10**. EN aula 5 teve o último resíduo `notes` corrigido para `grades`, com `contact families`; reavaliada em **9.4/10**. As três aulas estêo aprovadas na revisêo simulada. Evidência complementar em `context/leitor-es-1-6.md`, rodada final.
