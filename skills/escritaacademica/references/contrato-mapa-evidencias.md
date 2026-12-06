# Contrato do mapa de evidências

Versão do contrato 1.0. Este arquivo é idêntico nas skills `busca-academica`, `fichamento-academico`, `escritaacademica` e `parecerista-academico`. Um teste do repositório confere a identidade. Alterar uma cópia exige alterar todas.

## Finalidade

O mapa de evidências liga cada afirmação consequente a cada fonte que a apoia, contradiz ou não permite decidir, com localizador recuperável. A matriz de evidências e o fichamento descrevem documentos. O mapa descreve afirmações. Ele impede que uma síntese afirme mais do que o material inspecionado permite e torna visível a lacuna que mais poderia mudar a resposta.

## Papéis por skill

| Skill | Papel | Origem de `source_id` |
|---|---|---|
| `busca-academica` | Produz o mapa da revisão em `mapa_evidencias.csv`, validado por `scripts/audit_delivery.py` | `record_id` de `registros.json` |
| `fichamento-academico` | Produz o mapa entre fichamentos de várias fontes sobre a mesma pergunta | Identificador do fichamento, como `F1`, com remissão à seção |
| `escritaacademica` | Consome o mapa para calibrar a força de cada afirmação do texto | O identificador recebido, sem alteração |
| `parecerista-academico` | Produz o mapa das afirmações centrais do manuscrito avaliado e o usa na nota de verificação | Tabela, figura, trecho ou referência do manuscrito |

## Colunas

As colunas abaixo valem para o CSV e para a tabela em Markdown, nesta ordem e com estes nomes.

| Coluna | Conteúdo |
|---|---|
| `claim_id` | Identificador estável da afirmação, como `A1`. Todas as linhas da mesma afirmação repetem o mesmo identificador e o mesmo texto |
| `claim` | Texto exato da afirmação, na forma em que aparece na síntese, no texto ou no manuscrito |
| `claim_kind` | `observacao`, `inferencia` ou `hipotese` |
| `scope` | População ou corpus, período, contexto e desenho a que a afirmação se refere |
| `source_id` | Identificador da fonte. Vazio somente quando `relation` é `sem_fonte` |
| `evidence_group` | Rótulo comum a fontes que dependem do mesmo estudo, conjunto de dados ou análise. Vazio quando a fonte é independente |
| `locator` | Seção, tabela, figura, página, parágrafo ou trecho pesquisável. Obrigatório para `apoia` e `contradiz` |
| `reading_level` | `metadata`, `abstract`, `partial_text`, `full_text` ou `unavailable` |
| `relation` | `apoia`, `contradiz`, `insuficiente` ou `sem_fonte` |
| `limits` | Limite concreto de amostra, método, mensuração, acesso ou escopo, ou o que resolveria a afirmação |

Uma linha por par de afirmação e fonte. Uma afirmação aparece em tantas linhas quantas forem as fontes que a tratam. Uma afirmação sem nenhuma fonte inspecionada recebe uma linha com `relation` igual a `sem_fonte`.

## Valores

- **`observacao`** é o que uma fonte relata. **`inferencia`** é o que se conclui a partir do observado, com as premissas escritas em `limits`. **`hipotese`** é proposição a testar e nunca é achado. Recomendação não é evidência e não entra como afirmação.
- **`apoia`** quando o trecho inspecionado sustenta a afirmação no escopo declarado. **`contradiz`** quando o trecho inspecionado sustenta a negação ou uma conclusão incompatível. **`insuficiente`** quando a fonte trata do tema sem permitir concluir, por amostra, método, acesso parcial ou escopo diferente. **`sem_fonte`** quando nenhuma fonte inspecionada trata da afirmação.
- Silêncio de uma fonte não é apoio nem refutação. A relação nunca é atribuída a partir de título.

## O que cada nível de leitura pode sustentar

| `reading_level` | Pode sustentar |
|---|---|
| `metadata` | Nada sobre conteúdo. Só identifica a publicação. Relação máxima `insuficiente` |
| `abstract` | Apenas o que o resumo declara, com atribuição explícita |
| `partial_text` | Apenas o que está nos trechos efetivamente consultados |
| `full_text` | Método, resultados e limites examinados no texto |
| `unavailable` | Nada. A fonte pode ser inventariada, nunca sustenta nem contradiz. Relação máxima `insuficiente` |

## Regras de julgamento

1. **Contar a evidência subjacente.** Preprint, trabalho de congresso e artigo do mesmo estudo recebem o mesmo `evidence_group` e contam como uma evidência. Uma revisão que cita um estudo não é segunda evidência desse estudo.
2. **Comparar conflitos por método e aplicabilidade.** Maioria não decide. Uma fonte forte com desenho adequado pode pesar mais que várias fracas. Registrar em `limits` o que resolveria o conflito e preservar a contradição quando o material não a resolve.
3. **Associação não é causalidade.** Associação observada não sustenta afirmação causal sem desenho ou estratégia de identificação que a autorize. Cenário, projeção e expectativa não sustentam resultado observado. Aumento de publicações sobre um tema não sustenta afirmação sobre o fenômeno estudado.
4. **Fonte inacessível é lacuna.** Uma URL com aparência válida não demonstra sustentação.
5. **Escopo diferente é limite.** Uma fonte sobre outro contexto, período ou população só sustenta a afirmação com a diferença registrada em `limits`, e em geral com relação `insuficiente`.
6. **Não ajustar a afirmação em silêncio.** Se a evidência não sustenta a formulação, reformular a afirmação no texto de origem e no mapa, ou mantê-la como sem resolução.
7. **Parar e declarar.** Encerrar quando o padrão de evidência for atingido, o orçamento acabar ou novas buscas e leituras não acrescentarem informação material. Nomear a lacuna cuja resolução mais mudaria a resposta. Nunca preencher lacuna com texto plausível. Sem resolução é desfecho válido.
8. **Não fabricar abrangência.** Um mapa pode ter uma única fonte forte por afirmação. Poucas fontes não autorizam alegação de exaustividade.

## Situação de cada afirmação

A situação deriva das linhas e não é coluna própria.

- **Sustentada** quando há ao menos uma linha `apoia` e nenhuma `contradiz`.
- **Disputada** quando há linhas `apoia` e `contradiz`.
- **Contradita** quando há `contradiz` sem `apoia`.
- **Sem resolução** quando só há `insuficiente` ou `sem_fonte`.

O apoio independente de uma afirmação é o número de valores distintos de `evidence_group` entre suas linhas `apoia`, contando cada linha sem grupo como um grupo próprio.

## Uso por quem consome o mapa

Quem escreve ou revisa um texto a partir do mapa ajusta a força verbal à situação da afirmação.

| Situação | Formulação compatível |
|---|---|
| Sustentada com apoio independente múltiplo | Afirmação direta, com escopo e citações |
| Sustentada por uma única evidência | Atribuição ao estudo, com escopo explícito |
| Disputada | Apresentação das duas posições com seus métodos, sem veredito não sustentado |
| Contradita | Retirada ou reformulação da afirmação |
| Sem resolução | Hipótese, pergunta em aberto ou lacuna declarada |

## Verificação de fechamento

- Toda afirmação consequente tem linha no mapa.
- Toda linha `apoia` ou `contradiz` tem `source_id`, `locator` e `reading_level` compatível com a tabela de níveis.
- Toda inferência traz suas premissas em `limits`.
- A evidência contrária mais forte está visível.
- Fontes dependentes compartilham `evidence_group`.
- A lacuna principal está nomeada, com o que poderia resolvê-la.

## Atribuição

Contrato derivado das skills `research-evidence`, `research-frame` e `research-verify` do projeto research-loop-skills, licença MIT, https://github.com/wrencanfly/research-loop-skills, e do esquema de registro `run.json` do mesmo projeto. A tabela de níveis de leitura, os papéis por skill e a tabela de formulação são deste repositório.
