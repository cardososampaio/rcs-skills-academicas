# Busca Acadêmica

Skill para buscar, verificar e revisar literatura acadêmica com prioridade à pesquisa brasileira e capacidade de pesquisa internacional. Depois da recuperação, a skill constrói um mapa de evidências que liga cada afirmação consequente da revisão às fontes que a apoiam, contradizem ou não sustentam, com localizador recuperável. O ponto de entrada é [`SKILL.md`](SKILL.md).

## Modos de uso

O modo simples entrega revisão breve, referências, CSV e BibTeX, e um mapa de evidências compacto quando a revisão faz afirmações comparativas, causais, de tendência ou de consenso. O modo aprofundado define o recorte com o usuário quando necessário e produz relatório com 2.000 a 5.000 palavras analíticas, resumo executivo, tabela resumo, estado da arte, avaliação inicial da robustez, tendências, mapa de evidências completo em `mapa_evidencias.csv`, validado pela auditoria, e até 20 referências destacadas. A bibliografia completa e os anexos ficam fora dessa contagem.

Os artigos de periódicos e artigos de revisão têm prioridade. Trabalhos de congressos e capítulos precisam ser recuperados em bases acadêmicas e fazer parte do recorte. BDTD é consultada somente mediante pedido explícito. O download de PDFs é oferecido ao final e exige aceite.

## Fontes e ferramentas

OpenAlex, SciELO e DOAJ vêm primeiro. Crossref e Semantic Scholar são utilizados na recuperação complementar e na conferência de metadados. Integrações disponíveis de Consensus, Scite, SciSpace e serviços semelhantes devem ser usadas quando pertinentes.

A SciELO é buscada em três camadas declaradas no manifesto e na procedência de cada registro. A primeira é o portal direto, que costuma recusar buscas automatizadas. A segunda recupera pelo OpenAlex os periódicos listados na SciELO, identificada como recuperação indireta. A terceira consulta DOAJ e Crossref por ISSN dos periódicos nomeados no plano. Nenhuma camada indireta é apresentada como busca direta no portal.

O OpenAlex funciona sem chave, com uma cota diária pequena e compartilhada por rede. Cada pessoa que usa a skill cria a própria chave gratuita e a define em `OPENALEX_API_KEY` no próprio computador. Nenhuma chave acompanha este repositório.

O pacote mantém o conjunto de registros recuperados nas exportações, com seleção, motivos de exclusão, URLs, fontes e pendências. Pesquisa sobre o Brasil, afiliação brasileira, periódico brasileiro e idioma português são dimensões distintas.

## Arquivos da skill

- `SKILL.md` contém os fluxos e as regras de execução
- `references/` contém orientações sobre fontes, integrações, qualidade, relatório aprofundado, mapa de evidências, BDTD e easyScieloPack
- `assets/` contém modelos de plano, registros e relatórios
- `scripts/` contém busca, importação, consolidação, enriquecimento, exportação, gráficos e auditoria
- `tests/` contém testes automatizados com exemplos explicitamente sintéticos
- `agents/openai.yaml` contém os metadados de interface

Copiar a pasta inteira quando for utilizar a skill em um agente. Publicar a pasta no repositório não instala a skill em nenhum ambiente.

## Requisitos e validação

O fluxo central usa Python 3.10 ou superior e a biblioteca padrão. R e easyScieloPack são opcionais. `pypdf` é opcional para validação estrutural mais detalhada dos PDFs. A skill pode usar outras ferramentas expostas pelo ambiente para pesquisa e leitura.

Executar os testes a partir desta pasta

```bash
python -m unittest discover -s tests -v
```

Para um diagnóstico pequeno de acesso às bases

```bash
python scripts/academic_search.py doctor --out diagnostico
```

Na versão 1.3.0, os 114 testes passaram em Linux com Python 3.12, incluindo os 14 testes novos do compilador, da poda e das rotas novas e os 10 testes do contrato do mapa de evidências. Na versão 1.2.0, os 100 testes passaram em Linux com Python 3.13. Na versão 1.1.0, os 89 testes passaram em Windows com Python 3.14.

Na preparação da versão 1.0.0, os 75 testes passaram, inclusive na cópia descompactada do pacote. Foram realizados testes de busca em OpenAlex, DOAJ, Crossref e Semantic Scholar, de enriquecimento por DOI e um uso independente com registros fornecidos. O acesso direto à SciELO retornou bloqueio neste ambiente e foi registrado como tal.

A documentação e o código do easyScieloPack foram examinados, e seu formato de importação possui testes. O pacote R não foi executado no ambiente de preparação porque R não estava disponível. Consulte [`references/easyscielopack.md`](references/easyscielopack.md).

## Histórico do procedimento de busca

Mudanças no modo de procurar alteram os resultados mesmo quando a literatura é a mesma. O CSV e o manifesto registram a versão da skill e a data das consultas para que buscas feitas em momentos diferentes possam ser comparadas.

- **1.3.0** O plano pode trazer blocos conceituais em vez de consultas prontas, e um compilador gera as consultas de cada base com as perdas de tradução declaradas. A SciELO passou a ser buscada em três camadas, portal direto, OpenAlex restrito a periódicos listados na SciELO e DOAJ e Crossref por ISSN dos periódicos nomeados no plano. O enriquecimento passou a consultar várias bases por campo, sem sobrescrever conflito de metadados. A busca por citações e referências ganhou Semantic Scholar além do OpenAlex, com profundidade e orçamento declarados. Um conjunto de avaliação em `assets/avaliacao-busca.json` e o comando `evaluate` medem a recuperação de trabalhos esperados por pergunta de referência.

  As consultas compiladas são podadas com critério registrado no plano executado e no manifesto. Base que aceita expressão booleana ou por campos recebe uma consulta só, com os blocos conceituais e os idiomas que ela indexa reunidos numa expressão. A matriz de idiomas é português, inglês e espanhol em OpenAlex, SciELO e DOAJ, e português e inglês em Crossref e Semantic Scholar. O Crossref aceita só texto de relevância e mantém uma consulta por idioma da matriz. Na execução, uma família de consultas para quando só repete registro, quando a base responde limite de cota ou quando há bloqueio, e a consulta pulada fica listada no manifesto com o motivo. A camada SciELO por ISSN roda uma vez por busca. O plano pode desligar a parada com `query_pruning: false`.

  O teste com teto de 50 fontes entregues por pergunta comparou a versão anterior e a nova em três perguntas, democracia digital no Brasil, análise temática e polarização política e redes sociais no Brasil, com critério mecânico de pertinência fixado antes da contagem. Sem poda, a nova entregou 111 pertinentes em 150 contra 93 em 150 da anterior, e 4 registros SciELO no teto contra nenhum, gastando 72 consultas contra 21. Com a poda, as consultas caíram de 72 para 39. Na rodada comparável do reteste, com o OpenAlex fora nas duas versões por limite de cota compartilhada e sem chave própria no ambiente, a primeira forma da poda entregou 110 pertinentes em 150 com 36 consultas. O ajuste de devolver ao Crossref uma consulta por idioma atacou a perda de um pertinente localizada em democracia digital no Brasil, e a rodada seguinte não confirmou a recuperação desse registro porque o OpenAlex voltou a responder no meio do teste. O custo continua maior que o da versão anterior, 39 consultas contra 21. O portal da SciELO seguiu bloqueado nas duas versões em todas as tentativas, e o ganho SciELO veio da camada por ISSN e da recuperação indireta pelo OpenAlex quando ele respondeu. O índice local da SciELO por colheita de metadados de periódicos nomeados fica fora desta versão e entra como etapa seguinte, com cobertura declarada por periódico e data.
- **1.2.0** O procedimento de recuperação não mudou. O mapa de evidências passou a ter contrato próprio em `references/contrato-mapa-evidencias.md`, comum às quatro skills da coleção que usam o mapa, e a ser entregue em `mapa_evidencias.csv`, criado pela exportação e preenchido pelo agente. A auditoria passou a impor o contrato, bloqueando apoio de registro lido só em metadados, fonte fora do corpus e evidência sem localizador, sem verificar se o trecho citado de fato sustenta a afirmação. No modo simples, o mapa passou a ser exigido quando a revisão faz afirmações comparativas, causais, de tendência ou de consenso. No modo aprofundado, o mapa auditado passou a ser obrigatório na entrega.
- **1.1.0** No OpenAlex, a busca padrão passou de texto completo para título e resumo, e os tipos documentais do plano passaram a ser filtrados na própria base. Ambas as mudanças reduzem o número de registros recuperados em relação à 1.0.0. Foram acrescentados os recortes brasileiros opcionais, a busca por citações e referências e a recuperação indireta da SciELO quando o portal bloqueia a busca. As exportações passaram a registrar versão e datas de consulta.
- **1.0.0** Primeira versão publicada.

## Limites

Disponibilidade, cotas, credenciais e esquemas das bases podem mudar. A skill distingue falhas, bloqueios, truncamento e recuperação vazia. Um relatório aprofundado não é automaticamente uma revisão sistemática. Os gráficos descrevem os documentos recuperados e selecionados, sem estimar toda a produção do campo.

Os scripts não substituem a triagem, a conferência das referências nem a análise do agente. A auditoria verifica consistência e estrutura, sem demonstrar que as conclusões científicas estão sustentadas. A auditoria do mapa de evidências impõe seu contrato, por exemplo bloqueando apoio de registros lidos só em metadados, fontes fora do corpus e evidência sem localizador, mas não verifica se o trecho citado de fato sustenta a afirmação. Resumos, trechos e textos integrais devem ser identificados pelo nível efetivo de leitura.

## Citação e licença

Consulte [`CITATION.cff`](CITATION.cff) para citar esta skill e a [licença MIT do repositório](../../LICENSE). O pacote externo easyScieloPack mantém sua própria autoria e licença e não é redistribuído aqui.
