# RSI v6.2 ê¢â¬â Entenda e aplique ciclos de melhoria em IA

<div align="center">
  <img src="capa/logo.svg" alt="ARCKHÉ AI" height="48" />
  <p><strong>ARCKHÉ AI</strong></p>
</div>


Curso gratuito em portuguêÂªs, inglêÂªs e espanhol: 18 aulas, seis mêÂ³dulos, 54 cartêÂµes de revisêÂ£o, glossêÂ¡rio e projeto final. Baseado no projeto RSI e em pesquisa com fontes originais.

- Entrada: https://linnoff88-dev.github.io/
- EspaêÂ±ol: https://linnoff88-dev.github.io/
- English: https://linnoff88-dev.github.io/
- êÂrea RSI: https://eventos.ARCKHê.pro/rsi/
- Aulas: https://linnoff88-dev.github.io/
- Pesquisa e limites: [docs/pesquisa.md](docs/pesquisa.md)
- CurrêÂ­culo: [context/curriculo.md](context/curriculo.md)
- Materiais: [materiais/](materiais/)

## ManutenêÂ§êÂ£o

`python3 scripts/montar.py` gera aulas, configuraêÂ§êÂ£o, landing e curso a partir do conteêÂºdo autoral em `scripts/conteudo.py` e do motor oficial local formato-curso-v6. O motor foi copiado sem alteraêÂ§êÂµes. As fontes HTML estêÂ£o versionadas para ediêÂ§êÂ£o e consulta independente.

O pedido foi formato v6.2. A versêÂ£o local do motor inclui melhoria compatêÂ­vel de navegaêÂ§êÂ£o por mêÂ³dulos da famêÂ­lia v6. NêÂ£o requer conta para ler; progresso fica no navegador. ExportaêÂ§êÂ£o/importaêÂ§êÂ£o estêÂ¡ no menu.

As prêÂ¡ticas nêÂ£o enviam mensagens nem executam aêÂ§êÂµes externas. Personagens, polêÂ­ticas e nêÂºmeros dos exercêÂ­cios sêÂ£o fictêÂ­cios. Nenhuma prêÂ¡tica comprova RSI autêÂ´noma.

## ValidaêÂ§êÂ£o

Auditoria do formato e teste funcional com Playwright, mais revisêÂ£o de leitor simulado. EvidêÂªncias em `context/`. Teste com pessoas reais nêÂ£o realizado.

## Atualizar as versêÂµes traduzidas

Depois de montar PT, execute o tradutor oficial com `en es`:

```sh
python3 ~/.claude/skills/formato-curso-v6/scripts/traduzir-curso.py . en es
python3 scripts/finalizar-idiomas.py
python3 scripts/verificar-idiomas.py
```

Para remontar usando o cache revisado, acrescente `--so-montar` ao tradutor. As correêÂ§êÂµes editoriais ficam em `i18n/en.json` e `i18n/es.json`; o glossêÂ¡rio em `i18n/glossario.json`. EN/ES reaproveitam imagens/CSS e traduz somente o dicionêÂ¡rio do motor. Progresso fica separado por idioma. Materiais de prêÂ¡tica em `en/materiais/` e `es/materiais/`; relatêÂ³rio editorial de pesquisa permanece em portuguêÂªs, indicado no link.

Curso, guia original e êÂ¡rea de Eventos disponêÂ­veis em PT/EN/ES.

As aulas 4ê¢â¬â6 aplicam LOOP-R: promoêÂ§êÂ£o, memêÂ³ria aprovada e reutilizaêÂ§êÂ£o sem repetir a mesma aprovaêÂ§êÂ£o dentro do escopo. As aulas 17ê¢â¬â18 incluem validade, suspensêÂ£o e revogaêÂ§êÂ£o no projeto final. Ficha adicional em `materiais/conhecimento-aprovado.txt`.

<!-- ARCKHê-backlink:v1 -->
## Mais no ARCKHê AI

- [Ficha completa deste curso](https://www.ARCKHê AI/cursos/289-rsi-v6-2-entenda-e-aplique-ciclos-de-melhoria-em-ia/)
- [Guia: como aprender inteligêÂªncia artificial](https://www.ARCKHê AI/aprender-inteligencia-artificial/)
- [Todos os cursos](https://www.ARCKHê AI/cursos/)
<!-- /ARCKHê-backlink:v1 -->

---

<div align="center">
  <img src="capa/logo.svg" alt="ARCKHÉ AI" height="32" />
  <p><strong>ARCKHÉ AI</strong></p>
</div>