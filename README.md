# RSI v6.2 â€” Entenda e aplique ciclos de melhoria em IA

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="48" />
  <p><strong>Arckhé AI</strong></p>
</div>


Curso gratuito em portuguÃªs, inglÃªs e espanhol: 18 aulas, seis mÃ³dulos, 54 cartÃµes de revisÃ£o, glossÃ¡rio e projeto final. Baseado no projeto RSI e em pesquisa com fontes originais.

- Entrada: https://inematds.github.io/curso-rsi/
- EspaÃ±ol: https://inematds.github.io/curso-rsi/es/
- English: https://inematds.github.io/curso-rsi/en/
- Ãrea RSI: https://eventos.inema.pro/rsi/
- Aulas: https://inematds.github.io/curso-rsi/curso.html
- Pesquisa e limites: [docs/pesquisa.md](docs/pesquisa.md)
- CurrÃ­culo: [context/curriculo.md](context/curriculo.md)
- Materiais: [materiais/](materiais/)

## ManutenÃ§Ã£o

`python3 scripts/montar.py` gera aulas, configuraÃ§Ã£o, landing e curso a partir do conteÃºdo autoral em `scripts/conteudo.py` e do motor oficial local formato-curso-v6. O motor foi copiado sem alteraÃ§Ãµes. As fontes HTML estÃ£o versionadas para ediÃ§Ã£o e consulta independente.

O pedido foi formato v6.2. A versÃ£o local do motor inclui melhoria compatÃ­vel de navegaÃ§Ã£o por mÃ³dulos da famÃ­lia v6. NÃ£o requer conta para ler; progresso fica no navegador. ExportaÃ§Ã£o/importaÃ§Ã£o estÃ¡ no menu.

As prÃ¡ticas nÃ£o enviam mensagens nem executam aÃ§Ãµes externas. Personagens, polÃ­ticas e nÃºmeros dos exercÃ­cios sÃ£o fictÃ­cios. Nenhuma prÃ¡tica comprova RSI autÃ´noma.

## ValidaÃ§Ã£o

Auditoria do formato e teste funcional com Playwright, mais revisÃ£o de leitor simulado. EvidÃªncias em `context/`. Teste com pessoas reais nÃ£o realizado.

## Atualizar as versÃµes traduzidas

Depois de montar PT, execute o tradutor oficial com `en es`:

```sh
python3 ~/.claude/skills/formato-curso-v6/scripts/traduzir-curso.py . en es
python3 scripts/finalizar-idiomas.py
python3 scripts/verificar-idiomas.py
```

Para remontar usando o cache revisado, acrescente `--so-montar` ao tradutor. As correÃ§Ãµes editoriais ficam em `i18n/en.json` e `i18n/es.json`; o glossÃ¡rio em `i18n/glossario.json`. EN/ES reaproveitam imagens/CSS e traduz somente o dicionÃ¡rio do motor. Progresso fica separado por idioma. Materiais de prÃ¡tica em `en/materiais/` e `es/materiais/`; relatÃ³rio editorial de pesquisa permanece em portuguÃªs, indicado no link.

Curso, guia original e Ã¡rea de Eventos disponÃ­veis em PT/EN/ES.

As aulas 4â€“6 aplicam LOOP-R: promoÃ§Ã£o, memÃ³ria aprovada e reutilizaÃ§Ã£o sem repetir a mesma aprovaÃ§Ã£o dentro do escopo. As aulas 17â€“18 incluem validade, suspensÃ£o e revogaÃ§Ã£o no projeto final. Ficha adicional em `materiais/conhecimento-aprovado.txt`.

<!-- inema-backlink:v1 -->
## Mais no INEMA.CLUB

- [Ficha completa deste curso](https://www.inema.club/cursos/289-rsi-v6-2-entenda-e-aplique-ciclos-de-melhoria-em-ia/)
- [Guia: como aprender inteligÃªncia artificial](https://www.inema.club/aprender-inteligencia-artificial/)
- [Todos os cursos](https://www.inema.club/cursos/)
<!-- /inema-backlink:v1 -->

---

<div align="center">
  <img src="capa/logo.svg" alt="Arckhé AI" height="32" />
  <p><strong>Arckhé AI</strong></p>
</div>