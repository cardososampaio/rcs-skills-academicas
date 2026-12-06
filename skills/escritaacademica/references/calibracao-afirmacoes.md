# Calibração de afirmações

Garantir que cada afirmação central do manuscrito corresponda à natureza, à qualidade e ao alcance da sustentação disponível, sem enfraquecer proposições bem fundadas nem exagerar inferências.

## Percurso

- Quando usar e quando não usar
- Princípio
- Tipos de afirmação
- Procedimento de calibração
- Mapa de afirmações
- Mapa de evidências recebido
- Exemplos contrastivos
- Verbos e modalidade em português e inglês
- Quando a afirmação não tem sustentação
- Encaminhamentos

## Quando usar e quando não usar

Usar este módulo em manuscritos substantivos, resumos, abstracts, discussões, conclusões e sempre que uma revisão puder alterar a força de uma afirmação material.

Não produzir mapa de afirmações para correção gramatical de frase isolada. Em trecho curto, aplicar o procedimento apenas mentalmente.

## Princípio

Não existe escada universal de verbos que represente níveis de qualidade científica. Uma interpretação qualitativa bem sustentada não é inferior a uma associação estatística. Um argumento normativo não se avalia como descrição empírica.

A calibração considera a natureza da proposição, o material examinado, o desenho, o passo inferencial, o escopo, as condições de validade, as contraevidências e a modalidade epistêmica. O verbo escolhido resulta dessas decisões, não de uma hierarquia fixa.

## Tipos de afirmação

| Natureza | Sustentação pertinente | Erro recorrente |
|---|---|---|
| Descritiva | Dados, registros, corpus ou observações compatíveis com a unidade examinada | Generalizar amostra local para população ou confundir unidade de observação e de inferência |
| Associativa | Covariação empírica estimada ou padrão observado com medida de incerteza | Converter associação observacional em efeito causal |
| Causal | Desenho de identificação causal, mecanismo documentado ou controle de alternativas plausíveis | Inferir causalidade apenas por inclusão de controles ou correlação temporal |
| Interpretativa | Excertos contextualizados, análise de sentidos, categorias explícitas e variação interna | Apresentar relato individual como fato externo ou consenso de grupo |
| Conceitual | Definições precisas, reconstrução fiel de tradições, distinções e coerência lógica | Confundir definição estipulada com achado empírico |
| Normativa | Premissas de valor explícitas, justificação racional e exame de conflitos entre princípios | Derivar juízo de valor apenas de indicador empírico sem explicitar o princípio |
| Histórica | Fontes datadas, proveniência verificável, contextualização e crítica documental | Preencher lacuna de arquivo com narrativa plausível ou tratar silêncio como inexistência |
| Metodológica | Demonstração analítica, comparação controlada ou avaliação documentada de desempenho | Generalizar vantagem de procedimento fora das condições avaliadas |
| Bibliográfica | Leitura verificada da fonte, distinguindo metadados, atribuição e sustentação do argumento | Alegar consenso, lacuna absoluta ou posição de autor apenas por título ou resumo |
| Preditiva | Modelo ou base empírica com validação fora da amostra e condições declaradas | Apresentar projeção ou cenário condicional como ocorrência certa |

## Procedimento de calibração

1. Identificar exatamente o que a afirmação diz, incluindo sujeito, relação e alcance.
2. Identificar a natureza da afirmação na tabela acima.
3. Localizar no manuscrito ou nos materiais a sustentação concreta correspondente.
4. Examinar o passo inferencial entre o material e a proposição, verificando eventuais saltos de nível de análise.
5. Verificar condições de tempo, espaço, população, corpus, contexto institucional e domínio conceitual.
6. Examinar contraevidências, casos negativos, variação interna e resultados divergentes presentes no material.
7. Identificar extrapolações de escopo, força causal, frequência ou consenso.
8. Formular a proposição compatível com a base efetiva.
9. Preservar a assertividade original quando a sustentação já a justifica.
10. Registrar conflitos sem solução sem escolher arbitrariamente uma das versões.

Não reduzir automaticamente a assertividade de afirmações bem sustentadas. Não acrescentar cautela verbal, como "pode" ou "sugere", para tornar aceitável uma afirmação sem base.

## Mapa de afirmações

Em textos extensos ou revisões substantivas, organizar internamente um mapa apenas para as afirmações prioritárias. Priorizar afirmações de contribuição, resultados centrais, interpretação principal, explicação, resumo, abstract, conclusão e posicionamento bibliográfico. Não mapear todas as frases do manuscrito.

| Campo | Conteúdo operacional |
|---|---|
| Identificador | Código curto da afirmação, como AF-01 |
| Afirmação pretendida | Proposição tal como aparece no texto ou nas notas |
| Natureza | Classificação conforme os dez tipos de afirmação |
| Base | Dado, excerto, documento, premissa ou referência disponível |
| Localização | Seção, tabela, nota ou fonte onde a base está |
| Inferência | Passo que liga a base à afirmação e eventuais condições |
| Escopo | População, corpus, período, espaço ou domínio conceitual válido |
| Contraevidência | Exceções, desvios ou objeções presentes no material |
| Estado | Sustentada, parcial, ambígua ou não sustentada |
| Formulação admissível | Redação calibrada compatível com a base |
| Destino textual | Onde a afirmação aparece (título, resumo, introdução, análise, conclusão) |

Regra de coerência. Título, resumo, abstract, introdução e conclusão devem afirmar a mesma proposição com a mesma força. Se divergirem entre si, alinhar pelo corpo do manuscrito. Se o próprio corpo contiver conflito sem resolução, localizar a divergência e não escolher uma versão por conta própria.

O mapa de afirmações é instrumento interno. Mostrar ao usuário somente quando ele pedir ou quando uma decisão material depender de sua escolha.

## Mapa de evidências recebido

Quando o usuário fornecer `mapa_evidencias.csv` ou tabela equivalente produzida pela busca acadêmica, pelo fichamento acadêmico ou por outra fonte com as colunas de [`contrato-mapa-evidencias.md`](contrato-mapa-evidencias.md), usar o mapa como base do mapa de afirmações em vez de reconstruí-lo.

- Preservar `claim_id`, `source_id` e `locator`. Não converter o identificador da fonte em referência sem conferir que ele corresponde à entrada bibliográfica fornecida.
- Derivar o estado da afirmação a partir da situação definida no contrato e ajustar a formulação pela tabela de formulação compatível do contrato.
- Linha apoiada só por `abstract` sustenta apenas o que o resumo declara, e a redação atribui o achado ao estudo.
- Afirmação disputada aparece com as posições e seus métodos. Afirmação contradita sai do texto ou é reformulada. Afirmação sem resolução vira hipótese, pergunta ou lacuna declarada.
- Contar o apoio pelo número de `evidence_group` distintos. Duas citações do mesmo estudo não autorizam formulação de consenso.
- Quando o texto do usuário afirmar algo mais forte que o mapa, ajustar a formulação e registrar a mudança entre as alterações substantivas. Quando a afirmação não constar do mapa, tratá-la como afirmação sem base conhecida e seguir a seção seguinte.
- Não alterar o mapa recebido. Se uma linha parecer incorreta, apontar a linha e o motivo como pendência.

## Exemplos contrastivos

Todos os exemplos abaixo são sintéticos, sem estudo real correspondente.

### 1. Associação e causalidade
Material. Regressão observacional indica associação negativa entre tempo em redes sociais e confiança institucional em amostra transversal.
Inadequado. "O uso de redes sociais reduz a confiança institucional."
Admissível. "Na amostra observada, maior tempo de uso de redes sociais esteve associado a menor confiança institucional."
Por quê. O desenho transversal não exclui causalidade reversa nem fatores omitidos.

### 2. Relato e fato externo
Material. Uma entrevistada afirma que a secretaria não oferece capacitação em ferramentas digitais, sem documentos administrativos no corpus.
Inadequado. "A secretaria não oferece capacitação em ferramentas digitais."
Admissível. "A entrevistada relatou a ausência de capacitação em ferramentas digitais na secretaria."
Por quê. O relato sustenta a percepção ou fala da participante, não a verificação institucional externa.

### 3. Escopo qualitativo
Material. Quinze entrevistas com servidores de um município fictício mostram que propostas compatíveis com programas já orçados recebem prioridade.
Inadequado. "Servidores públicos brasileiros priorizam propostas já orçadas em plataformas digitais."
Admissível. "Entre os servidores entrevistados no município estudado, a compatibilidade com programas já orçados orientou a priorização das propostas."
Por quê. O desenho de caso único não autoriza generalização nacional.

### 4. Pesquisa conceitual
Material. Artigo teórico distingue engajamento em plataformas de participação política a partir de critérios analíticos de influência decisória.
Inadequado. "Os dados comprovam que engajamento digital não gera participação política."
Admissível. "Argumenta-se que métricas de engajamento em plataformas não equivalem conceitualmente à participação em processos decisórios."
Por quê. A sustentação é conceitual, não empírica.

### 5. Argumento normativo
Material. Sistema automatizado reduz tempo médio de resposta e eleva indeferimentos sem justificativa. O texto adota o princípio de que decisões que afetam direitos exigem contestabilidade.
Inadequado. "Os indicadores demonstram que o sistema automatizado é injusto."
Admissível. "Sob o princípio de que decisões sobre direitos devem ser contestáveis, o ganho de velocidade não legitima o aumento de indeferimentos sem explicação."
Por quê. O juízo normativo depende da premissa explicitada, não apenas dos indicadores.

### 6. Ausência documental
Material. Atas preservadas de um conselho entre 2018 e 2022 não mencionam audiências sobre orçamento participativo. Faltam atas de seis reuniões.
Inadequado. "O conselho não discutiu orçamento participativo entre 2018 e 2022."
Admissível. "Nas atas preservadas e consultadas do período, não há registro de discussão sobre orçamento participativo, ressalvada a lacuna documental de seis reuniões."
Por quê. Ausência em arquivo incompleto não equivale a inexistência do evento.

### 7. Contagem qualitativa
Material. Notas de entrevistas com 12 gestores registram relatos de retrabalho em alguns casos, sem contagem sistemática de frequência por tarefa.
Inadequado. "A maioria dos gestores enfrenta retrabalho frequente ao revisar respostas automáticas."
Admissível. "Relatos de gestores indicam ocorrência de retrabalho na conferência de respostas automáticas, sem base para estimar sua proporção no conjunto."
Por quê. Expressões quantitativas como "a maioria" exigem base de contagem verificável.

### 8. Resultado nulo
Material. Modelo linear com 95 observações estima coeficiente próximo de zero e intervalo de confiança amplo, de -0,32 a 0,28.
Inadequado. "A intervenção não teve efeito sobre o comparecimento."
Admissível. "Na amostra analisada, a estimativa não permite distinguir o efeito de zero, com intervalo de confiança amplo compatível com variações positivas e negativas."
Por quê. Falta de evidência contra a hipótese nula não demonstra ausência real de efeito.

### 9. Classificação automática sem avaliação
Material. Um modelo de linguagem classificou 3.000 postagens em quatro categorias temáticas sem validação manual relatada.
Inadequado. "Metade das postagens do corpus tratou de saúde pública."
Admissível. "A classificação automatizada atribuiu metade das 3.000 postagens à categoria de saúde pública, resultado que depende de avaliação de acurácia não relatada no material."
Por quê. Saída de classificador não validado não equivale a medição verificada do fenômeno.

## Verbos e modalidade em português e inglês

| Verbo PT | Verbo EN | Uso adequado | Uso inadequado |
|---|---|---|---|
| Identificar | identify | Localizar padrão, categoria, caso ou relação no material | Sugerir explicação causal não examinada |
| Descrever | describe | Expor características, sequências ou distribuições observadas | Encobrir interpretação ou juízo normativo como dado bruto |
| Observar | observe | Relatar ocorrência diretamente registrada no corpus ou dados | Atribuir observação direta a mecanismos inferidos |
| Argumentar | argue | Sustentar tese conceitual, interpretativa ou normativa com razões | Tratar como verbo fraco ou menos científico |
| Interpretar | interpret | Explicitar sentidos e relações em pesquisa qualitativa ou documental | Substituir evidência ausente por leitura arbitrária |
| Indicar | indicate | Apontar direção consistente com a evidência delimitada | Mascarar falta de sustentação com aparência de cautela |
| Sugerir | suggest | Formular hipótese ou leitura plausível vinculada ao material | Legitimar especulação desconectada dos dados |
| Mostrar | show | Apresentar resultado ou relação diretamente verificável no texto | Generalizar além do desenho ou do corpus |
| Demonstrar | demonstrate | Derivar formalmente ou sustentar proposição excluindo alternativas pertinentes | Empregar em desenho exploratório ou associacional simples |
| Estabelecer | establish | Firmar relação ou distinção com sustentação convergente e consistente no escopo | Declarar fechamento de debate controverso |
| Explicar | explain | Articular mecanismo, condição ou relação causal sustentada | Substituir descrição ou correlação por explicação não testada |

A escolha do verbo depende da natureza da proposição. "Argumentar" é o verbo adequado para uma tese conceitual e não é mais fraco do que "demonstrar". "Demonstrar" exige derivação rigorosa ou evidência capaz de excluir alternativas pertinentes.

## Quando a afirmação não tem sustentação

Diagnosticar a origem exata do problema antes de reescrever. Não classificar automaticamente toda afirmação problemática como limitação metodológica.

- **Erro de redação.** A base existe no manuscrito, mas a frase exagerou escopo ou causalidade. Reescrever para refletir o material.
- **Extrapolação.** A afirmação vai além da amostra, do período ou do desenho. Delimitar o escopo ao que o estudo cobre.
- **Informação ausente.** Falta dado, procedimento ou fonte no material recebido. Registrar pendência sem fabricar sustentação.
- **Interpretação não desenvolvida.** O material comporta a leitura, mas o passo analítico não foi explicitado. Desenvolver a ligação quando autorizado.
- **Necessidade de consultar o autor.** Resolver o problema exige alterar a tese ou escolher entre leituras incompatíveis. Apresentar alternativas ao autor.
- **Limitação real da pesquisa.** O desenho ou o corpus efetivamente não sustentam a pretensão. Recalibrar a afirmação e explicitar a limitação na discussão.

## Encaminhamentos

- Estimativas, incerteza e causalidade estatística em [pesquisa quantitativa](quantitativa.md).
- Excertos, variação e generalização analítica em [pesquisa qualitativa](qualitativa.md).
- Proposições conceituais, normativas e documentais em [teoria e história](teoria-historia.md).
- Verificação de citações e atribuições em [integridade de fontes](integridade-fontes.md).
- Validação de classificadores e operações automatizadas em [texto como dado e IA](texto-dados-ia.md).
