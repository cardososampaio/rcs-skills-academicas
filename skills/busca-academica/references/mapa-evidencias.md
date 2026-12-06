# Mapa de evidências na busca acadêmica

Colunas, valores, níveis de leitura e regras de julgamento estão em [`contrato-mapa-evidencias.md`](contrato-mapa-evidencias.md). Este arquivo descreve apenas como a busca produz e audita o mapa.

## Quando construir

- **Modo deep.** Sempre. A auditoria falha sem `mapa_evidencias.csv` ou com o arquivo vazio.
- **Modo simples.** Quando a revisão breve fizer afirmações comparativas, causais, de tendência ou de consenso sobre o campo. Em geral, de três a dez linhas. Uma revisão breve apenas descritiva, que inventaria linhas de pesquisa sem atribuir resultados, dispensa o mapa. Pedido de lista de referências sem síntese também dispensa.

## Arquivo

A exportação cria `mapa_evidencias.csv` só com o cabeçalho, ao lado da `matriz_evidencias.csv`, e nunca sobrescreve um mapa já preenchido. O agente preenche as linhas. `source_id` recebe o `record_id` do registro, o mesmo de `registros.json`, do CSV e da chave BibTeX. O relatório inclui a tabela, ou um resumo por afirmação quando ela for longa.

## Procedimento

1. **Extrair as afirmações consequentes** do rascunho da revisão, aquelas que sustentam conclusão, recomendação ou caracterização do campo. A descrição da pergunta e da estratégia de busca não entra. Atribuir identificadores sequenciais, como `A1` e `A2`, com o texto exato do rascunho.
2. **Partir da matriz.** A matriz é por documento e o mapa é por afirmação. Os campos `supports`, `contradicts`, `limitations` e `locator` da matriz indicam candidatos. A relação só é atribuída depois de abrir o trecho correspondente.
3. **Registrar o nível de leitura efetivo.** Se a leitura foi além do que o registro indica, por exemplo texto integral aberto pelo navegador quando o registro diz `abstract`, atualizar também o registro. A auditoria avisa quando os níveis divergem.
4. **Agrupar versões e recontagens** em `evidence_group`, usando também as possíveis versões do mesmo estudo já sinalizadas na matriz.
5. **Reformular o rascunho** sempre que o mapa contradizer ou não sustentar uma afirmação. O texto do relatório e a coluna `claim` precisam coincidir.
6. **Aplicar a regra de parada registrada no plano** e escrever no resumo executivo, não só em anexo, se o padrão de evidência não foi atingido e qual lacuna mais mudaria a resposta.
7. **Auditar** com `python scripts/audit_delivery.py --directory PASTA --report RELATORIO --mode deep`.

## O que a auditoria confere

A auditoria impõe o contrato, não a verdade das afirmações.

| Erro | Situação |
|---|---|
| `evidence_map_header_mismatch` | Colunas diferentes do contrato |
| `evidence_map_unknown_source` | `source_id` ausente de `registros.json` |
| `evidence_map_metadata_cannot_apoia` e variantes | `metadata` ou `unavailable` usados para apoiar ou contradizer |
| `evidence_map_missing_locator` | `apoia` ou `contradiz` sem localizador |
| `evidence_map_out_of_scope_record_as_evidence` | Registro `outside_scope` ou `excluded` usado como evidência |
| `evidence_map_claim_text_differs` | Mesma afirmação com textos diferentes |
| `evidence_map_invalid_relation`, `evidence_map_invalid_claim_kind`, `evidence_map_invalid_reading_level` | Valor fora do vocabulário |
| `evidence_map_sem_fonte_with_source` | `sem_fonte` com fonte preenchida |
| `empty_evidence_map` | Modo deep sem nenhuma afirmação |

Avisos não bloqueiam a entrega, mas exigem atenção: afirmações sem resolução e divergência entre o nível de leitura do mapa e o do registro. As estatísticas em `auditoria_entrega.json` informam afirmações, afirmações disputadas, afirmações sem resolução e apoio independente por afirmação.

## Exemplo trabalhado

Registros fictícios, apenas para demonstrar o formato. Não são referências reais e não devem ser citados. Pergunta do exemplo: a adoção de IA generativa reduz o tempo de elaboração de minutas em órgãos públicos.

| claim_id | claim | claim_kind | scope | source_id | evidence_group | locator | reading_level | relation | limits |
|---|---|---|---|---|---|---|---|---|---|
| A1 | Servidores que usam IA generativa elaboram minutas mais rápido que servidores que não usam | observacao | Órgãos federais, 2024, quase-experimento com comparação | R-S1 | almeida-2024 | Tabela 3 | full_text | apoia | 2 órgãos e 40 servidores, minutas padronizadas |
| A1 | Servidores que usam IA generativa elaboram minutas mais rápido que servidores que não usam | observacao | Mesmo estudo, versão preprint | R-S3 | almeida-2024 | Resumo | abstract | apoia | Mesmo estudo de R-S1, não soma evidência |
| A1 | Servidores que usam IA generativa elaboram minutas mais rápido que servidores que não usam | observacao | Órgão estadual, 2023, antes e depois sem comparação | R-S2 | | Resultados, p. 12 | full_text | insuficiente | Sem grupo de comparação, não sustenta formulação comparativa |
| A2 | O ganho de tempo se mantém em minutas com revisão normativa | inferencia | Minutas normativas | R-S1 | almeida-2024 | Discussão, p. 8 | full_text | contradiz | Premissa testada, revisão normativa domina o tempo. O estudo relata revisão humana integral nessas minutas |
| A3 | A redução ocorre em todos os tipos de documento administrativo | observacao | Todos os tipos de documento | R-S4 | | | abstract | insuficiente | Resumo não discrimina por tipo |
| A3 | A redução ocorre em todos os tipos de documento administrativo | observacao | Todos os tipos de documento | R-S5 | | | unavailable | insuficiente | Texto atrás de paywall, inventariado sem sustentação |

Leitura do exemplo. A1 fica sustentada com apoio independente igual a 1, porque R-S1 e R-S3 são o mesmo estudo. A2 fica contradita e precisa sair do rascunho ou virar hipótese. A3 fica sem resolução, e a lacuna principal é a ausência de estudos que comparem tipos de documento.

## Atribuição

Procedimento adaptado de `research-evidence` e `research-frame`, do projeto research-loop-skills, licença MIT, https://github.com/wrencanfly/research-loop-skills.
