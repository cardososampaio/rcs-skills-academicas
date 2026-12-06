# Mapa de evidências entre documentos

Procedimento do modo **mapa entre fichamentos** do `SKILL.md`. Colunas, valores, níveis de leitura e regras gerais estão em [`contrato-mapa-evidencias.md`](contrato-mapa-evidencias.md). Este arquivo descreve como o fichamento produz o mapa e só se aplica quando há mais de uma fonte fichada para a mesma pergunta.

## Quando construir

Construa o mapa quando o usuário fichar duas ou mais fontes para responder a uma mesma pergunta. Não construa o mapa para fichamento de fonte única, para fichamentos sem pergunta comum ou quando o usuário pedir apenas os fichamentos individuais.

## Pergunta comum

Antes de qualquer linha da tabela, registre a pergunta comum em uma frase e o recorte que ela impõe. O recorte define quais alegações entram no mapa. Uma alegação entra no mapa quando é relevante para a pergunta comum, mesmo que não seja central no seu próprio texto. Uma alegação central no texto, mas irrelevante para a pergunta, fica fora do mapa e permanece apenas no fichamento.

Exemplo de registro.

`Pergunta comum. O uso de agentes de IA por servidores públicos reduz o tempo de tramitação de processos administrativos?`

`Recorte. Apenas alegações sobre tempo de tramitação, qualidade da decisão e condições de uso. Alegações sobre custo de licenciamento ficam fora do mapa.`

## Passo 1. Reunir as matrizes

Para cada fonte, tome a matriz de alegações e evidências da seção 5 do seu fichamento. Liste as alegações que tocam a pergunta comum. Dê a cada fonte um identificador curto e estável, `F1`, `F2`, `F3`, e registre a correspondência com o fichamento.

```
F1. Fichamento do artigo empírico quantitativo sobre tramitação em um órgão federal.
F2. Fichamento do relatório técnico institucional sobre uso de agentes em três órgãos.
F3. Fichamento da revisão de literatura sobre automação de tarefas administrativas.
```

Não reescreva as matrizes. O mapa aponta para elas.

## Passo 2. Formular as afirmações do mapa

Reformule cada alegação relevante como uma afirmação avaliável, com escopo explícito. Uma afirmação sem escopo não pode ser julgada, porque fontes diferentes podem tratar de populações, períodos ou sentidos diferentes do mesmo termo.

Regras de formulação.

- Uma afirmação por linha de raciocínio. Não junte duas alegações em uma só frase.
- Inclua o escopo na própria afirmação, população, período, contexto ou condição.
- Registre em `claim_kind` o estatuto epistêmico do contrato, `observacao`, `inferencia` ou `hipotese`.
- Registre no início de `scope` o tipo da seção 5, descritiva, conceitual, causal, interpretativa, metodológica, normativa, comparativa ou preditiva, seguido do escopo.
- Uma recomendação não é evidência de um resultado e não entra como afirmação.

Exemplo de afirmação mal formulada.

`Agentes de IA agilizam processos.`

Exemplo de afirmação bem formulada.

`Afirmação A1, causal, escopo restrito. Em processos administrativos de baixa complexidade em um órgão federal, entre 2024 e 2025, o uso de agentes de IA para triagem reduziu o tempo médio de tramitação.`

## Passo 3. Atribuir a relação

Para cada par de afirmação e fonte, atribua um dos valores do contrato. Use `sem_fonte` quando nenhuma fonte fichada tratar da afirmação.

- `apoia`. A fonte apresenta evidência que sustenta a afirmação no escopo declarado. Exija que a evidência tenha sido inspecionada no fichamento, com localizador no documento original.
- `contradiz`. A fonte apresenta evidência que enfraquece ou refuta a afirmação no escopo declarado. Inclua aqui a fonte que sustenta uma afirmação incompatível com a mesma, com o conflito registrado na coluna de limites.
- `insuficiente`. A fonte trata do tema sem sustentar nem refutar a afirmação. Use este valor quando a fonte menciona o tema apenas de passagem, quando o acesso foi parcial, como resumo ou excerto, quando a evidência não permite decidir ou quando a fonte usa um sentido diferente do termo central.

Nunca atribua `apoia` ou `contradiz` a uma fonte que apenas menciona o tema. Silêncio da fonte não é apoio nem refutação. Quando a fonte não foi lida integralmente, registre o limite de acesso na coluna de limites.

## Passo 4. Registrar fonte e localizador

Cada linha aponta duas vezes, para o fichamento e para o documento original.

- `source_id` recebe o identificador do fichamento, por exemplo `F2`.
- `locator` recebe primeiro a seção e a alegação do fichamento e depois o localizador no documento original, copiado do fichamento, por exemplo `seção 5, alegação 4; p. 12, Tabela 2`.
- `reading_level` recebe o nível efetivo de leitura registrado no fichamento. Fichamento feito sobre resumo ou excerto é `abstract` ou `partial_text`, nunca `full_text`.

Sem o localizador no documento original, a linha não é rastreável. Sem o ponteiro para o fichamento, a linha duplica conteúdo em vez de reutilizá-lo.

## Passo 5. Agrupar fontes dependentes

Antes de contar quantas fontes apoiam ou contradizem uma afirmação, verifique dependências.

- Duas fontes que analisam o mesmo conjunto de dados contam como uma evidência.
- Uma revisão que cita um estudo e o estudo original contam como uma evidência para a alegação que vem do estudo.
- Um relatório que republica resultados de outro documento conta como uma evidência, com o documento de origem identificado.
- Duas análises independentes do mesmo fenômeno, com dados e métodos próprios, contam como duas evidências.

Registre o agrupamento no bloco de dependências que acompanha a tabela, indicando o motivo do agrupamento. Na tabela, preencha `evidence_group` com o mesmo identificador nas linhas agrupadas, por exemplo `D1`.

## Passo 6. Comparar conflitos pelo método

Quando as fontes divergem sobre uma afirmação, não decida por voto majoritário. Compare, para cada lado, método, amostra ou corpus, medida, incerteza e limites. Registre a comparação na coluna de limites ou conflito.

Perguntas que orientam a comparação.

- As fontes medem a mesma coisa, com o mesmo indicador, no mesmo período.
- As populações ou os contextos são comparáveis, ou a divergência pode vir da diferença de contexto.
- Uma das fontes tem acesso mais direto ao dado, amostra maior, período mais longo ou método mais adequado à pergunta.
- Alguma fonte reconhece o limite que explicaria a divergência.

Uma única fonte forte pode pesar mais que várias fracas. Registre o julgamento e o motivo, sem converter o julgamento em nota numérica.

## Passo 7. Identificar a lacuna principal

Depois da tabela, nomeie a lacuna cuja resolução mais mudaria a resposta. A lacuna principal não é tudo o que falta, e sim o ponto específico em que uma nova evidência teria maior efeito sobre a conclusão.

Registre três elementos.

- O que falta, em uma frase.
- Que tipo de material poderia resolver, por exemplo um estudo com outro desenho, dados de outro órgão, acesso ao texto completo de uma fonte parcial.
- Por que essa lacuna importa mais que as demais.

Exemplo de registro.

`Lacuna principal. Nenhuma fonte fichada mede o tempo de tramitação com revisão humana incluída no tempo total. Um estudo que registre o tempo de ponta a ponta, incluindo a revisão, poderia confirmar ou reverter a afirmação A1.`

## Passo 8. Declarar a cobertura

Feche o mapa com uma declaração curta de cobertura, indicando quantas fontes foram fichadas, que tipos de material elas representam e o que o conjunto não cobre. Não afirme exaustividade a partir de poucos fichamentos. Um exame de poucas fontes é parcial, não uma revisão sistemática.

Exemplo de declaração.

`Cobertura. Três fontes fichadas, um estudo empírico, um relatório institucional e uma revisão de literatura. O conjunto não inclui estudos sobre órgãos estaduais e municipais nem avaliações independentes dos sistemas usados.`

## Exemplo trabalhado

Exemplo fictício, construído apenas para demonstrar o procedimento. As fontes abaixo não correspondem a publicações reais. Não as cite como bibliografia. Os identificadores `F1`, `F2` e `F3` representam fichamentos já produzidos segundo o protocolo da skill.

Pergunta comum. O uso de agentes de IA por servidores públicos reduz o tempo de tramitação de processos administrativos?

Recorte. Apenas alegações sobre tempo de tramitação, qualidade da decisão e condições de uso.

Fontes fichadas.

- `F1`. Fichamento de estudo empírico quantitativo sobre tramitação em um órgão federal.
- `F2`. Fichamento de relatório técnico institucional sobre uso de agentes em três órgãos.
- `F3`. Fichamento de revisão de literatura sobre automação de tarefas administrativas.

Tabela.

| claim_id | claim | claim_kind | scope | source_id | evidence_group | locator | reading_level | relation | limits |
|---|---|---|---|---|---|---|---|---|---|
| A1 | Em processos de baixa complexidade em um órgão federal, entre 2024 e 2025, o uso de agentes de IA para triagem reduziu o tempo médio de tramitação | observacao | Causal. Processos de baixa complexidade, um órgão federal, 2024 a 2025 | F1 | D1 | seção 5, alegação 2; p. 8, Tabela 2 | full_text | apoia | Um órgão. Tempo medido até a triagem, sem a revisão humana posterior |
| A1 | Em processos de baixa complexidade em um órgão federal, entre 2024 e 2025, o uso de agentes de IA para triagem reduziu o tempo médio de tramitação | observacao | Causal. Mesmo recorte | F2 | D1 | seção 5, alegação 4; p. 12, Tabela 3 | full_text | apoia | F2 republica os dados de F1 para um dos três órgãos |
| A1 | Em processos de baixa complexidade em um órgão federal, entre 2024 e 2025, o uso de agentes de IA para triagem reduziu o tempo médio de tramitação | observacao | Causal. Mesmo recorte | F3 | | seção 5, alegação 1; seção de resultados | full_text | insuficiente | Não separa triagem por agente de IA de automação por regras fixas |
| A2 | A redução de tempo se mantém quando a revisão humana é incluída no tempo total | inferencia | Causal. Mesmos processos de A1, tempo de ponta a ponta | F1 | D1 | seção 5, alegação 3; p. 9 | full_text | insuficiente | F1 declara que a revisão humana não foi medida. Ver seção 15 de F1 |
| A2 | A redução de tempo se mantém quando a revisão humana é incluída no tempo total | inferencia | Causal. Tempo de ponta a ponta em três órgãos | F2 | | seção 5, alegação 5; p. 14 | full_text | contradiz | Em dois dos três órgãos o tempo total com revisão foi igual ou maior que o anterior |
| A3 | O uso de agentes exige capacitação prévia dos servidores para produzir o ganho de tempo | observacao | Interpretativa. Condição de uso, órgãos federais | F2 | | seção 5, alegação 7; p. 18 | full_text | apoia | Relato de dois órgãos, sem grupo de comparação |
| A3 | O uso de agentes exige capacitação prévia dos servidores para produzir o ganho de tempo | observacao | Interpretativa. Condição de uso | F3 | | seção 5, alegação 6; seção de discussão | full_text | apoia | Convergência de estudos qualitativos reunidos na revisão, sem medida de efeito |

Dependências entre fontes.

- Grupo D1. F2 republica os dados de F1 para um dos três órgãos que avalia. Para a afirmação A1, F1 e F2 contam como uma única evidência, não como duas. F2 acrescenta evidência própria apenas para os outros dois órgãos, onde o resultado não foi o mesmo.

Lacuna principal.

`Nenhuma fonte fichada mede o tempo de tramitação com revisão humana incluída no tempo total. Um estudo que registre o tempo de ponta a ponta, incluindo a revisão, poderia confirmar ou reverter a afirmação A1.`

Cobertura.

`Três fontes fichadas, um estudo empírico, um relatório institucional e uma revisão de literatura. O conjunto não inclui estudos sobre órgãos estaduais e municipais nem avaliações independentes dos sistemas usados.`

Leitura do exemplo.

- A1 tem duas linhas de apoio, mas o agrupamento D1 reduz o apoio a uma única evidência subjacente. Sem o agrupamento, o mapa pareceria ter duas confirmações independentes quando há apenas uma.
- A2 mostra o uso correto de `insuficiente` e de `contradiz`. F1 não mediu a revisão, então é insuficiente, não contrária. F2 mediu e encontrou resultado contrário à expectativa, então contradiz a afirmação A2, sem contradizer F1.
- A3 mostra que o mapa aceita afirmações interpretativas sobre condições de uso, não apenas causais, e que o apoio pode vir de observação qualitativa, desde que o limite esteja registrado.

## Erros comuns

- Contar recontagens como confirmações independentes. Verifique dependências antes de contar.
- Atribuir `apoia` a fonte que apenas menciona o tema. Mencionar não é sustentar.
- Atribuir `contradiz` a fonte que apenas não mediu o fenômeno. Ausência de medição é `insuficiente`.
- Copiar resumão e citações para o mapa. O mapa aponta para o fichamento, não o repete.
- Formular afirmações sem escopo. Sem escopo, fontes sobre contextos diferentes parecem concordar ou discordar quando tratam de coisas diferentes.
- Decidir conflitos por contagem de fontes. Compare método e aplicabilidade.
- Preencher lacunas com texto plausível. Registre a lacuna e o que poderia resolvê-la.
- Afirmar exaustividade com poucas fontes. Declare a cobertura do conjunto fichado.

## Atribuição

Este procedimento adapta a skill `research-evidence` do repositório research-loop-skills, licença MIT, disponível em https://github.com/wrencanfly/research-loop-skills
