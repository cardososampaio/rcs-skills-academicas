# Escrita Acadêmica

Skill em português para planejar, redigir, corrigir, revisar, reescrever, reestruturar, condensar, expandir, traduzir e auditar textos acadêmicos em Humanidades e Ciências Sociais.

## O que faz

A skill foi desenhada para tarefas que vão de uma frase ou seção isolada a manuscritos completos. Ela distingue o grau de intervenção editorial da base de trabalho disponível e procura usar o menor nível de alteração suficiente para cumprir o pedido.

O núcleo preserva argumento, dados, citações, conceitos, qualificadores e voz autoral. Os módulos auxiliares acrescentam protocolos específicos para argumentação, gêneros e seções, integridade de fontes, revisão de literatura, pesquisa qualitativa, pesquisa quantitativa, teoria e história, prosa e estilo, tradução, internacionalização, textos longos e auditoria final.

A skill não impõe IMRaD, hipóteses, saturação, acordo entre codificadores ou outros critérios incompatíveis com o desenho do trabalho. Pesquisa externa, múltiplos agentes e ferramentas auxiliares não são exigidos por padrão.

## O que muda na versão 1.3.0

A versão 1.3.0 permite usar um mapa de evidências recebido da busca acadêmica ou do fichamento acadêmico como base da calibração de afirmações. O mapa segue o contrato comum do repositório, em `references/contrato-mapa-evidencias.md`, e a skill ajusta a força de cada afirmação à situação registrada, sustentada, disputada, contradita ou sem resolução, contando o apoio pela evidência subjacente e não pelo número de citações. Um caso comportamental novo foi acrescentado, totalizando 40 cenários. O caso ainda não foi executado e não há medição de desempenho entre versões.

## O que muda na versão 1.2.0

A versão 1.2.0 acrescenta cinco módulos operacionais voltados ao planejamento de manuscrito, roteamento retórico, calibração de afirmações, movimentos retóricos e desenvolvimento de discussão, contribuição e conclusão. O núcleo passa a organizar as tarefas em três fluxos distintos (operação delimitada, operação substantiva e preparação internacional como camada complementar) e explicita uma ordem de precedência entre integridade científica, pedido do usuário, fidelidade aos materiais, requisitos editoriais e escolhas retóricas. Os módulos de gêneros e seções, internacionalização, tradução, argumentação, auditoria e avaliação foram ampliados com procedimentos concretos, sem impor fórmulas fixas nem listas universais de palavras proibidas ao texto do usuário. Um banco de 25 exemplos didáticos sintéticos foi criado em `assets/exemplos-retoricos/`, acompanhado de onze modelos opcionais novos em `assets/modelos.md`. Sete casos novos foram acrescentados a `assets/casos-avaliacao.json`, totalizando 39 cenários comportamentais. Os casos novos ainda não foram executados e não há medição de desempenho que comprove ganho empírico entre versões.

## Versões anteriores

A versão 1.1.0 introduziu diagnóstico interno proporcional antes de revisões substantivas de manuscritos completos, registro de mudanças substantivas, critérios condicionais de preparação internacional, módulos de métodos mistos e texto como dado/IA e recusa a notas ou probabilidades de aceite. A versão 1.1.0 permanece acessível integralmente na tag [`escritaacademica-v1.1.0`](https://github.com/cardososampaio/rcs-skills-academicas/tree/escritaacademica-v1.1.0/skills/escritaacademica) do repositório.

## Estrutura

- [`SKILL.md`](SKILL.md) contém o protocolo principal, a ordem de precedência, os três fluxos e o roteamento entre módulos.
- [`references/`](references/) contém 22 módulos especializados carregados conforme a tarefa, incluindo planejamento de manuscrito, roteamento retórico, calibração de afirmações, movimentos retóricos e discussão e contribuição.
- [`assets/exemplos-retoricos/`](assets/exemplos-retoricos/indice.md) reúne o índice e quatro arquivos com 25 exemplos didáticos sintéticos por gênero e operação.
- [`assets/modelos.md`](assets/modelos.md) reúne modelos opcionais de apoio.
- [`assets/casos-avaliacao.json`](assets/casos-avaliacao.json) contém 39 casos sintéticos para avaliação comportamental.
- [`scripts/check_package.py`](scripts/check_package.py) verifica estrutura, links e regressões determinísticas.
- [`scripts/compare_text.py`](scripts/compare_text.py) auxilia a detectar alterações em números, citações e fragmentos protegidos.
- [`agents/openai.yaml`](agents/openai.yaml) fornece metadados de interface para ambientes compatíveis.

## Instalação

Copie a pasta inteira para o diretório de skills do agente. Não copie apenas o `SKILL.md`, porque o protocolo referencia módulos, assets e scripts do próprio pacote.

Exemplo

```text
.agents/skills/escritaacademica/
```

O mecanismo exato de descoberta depende do agente utilizado.

## Uso

```text
Use $escritaacademica para revisar este artigo preservando argumento, dados, citações e voz autoral.
```

Também é possível pedir operações delimitadas, como correção de um parágrafo, reestruturação de uma seção, tradução acadêmica, revisão para leitores internacionais ou auditoria de um manuscrito completo.

## Verificação do pacote

O pacote inclui testes locais sem dependências externas. A partir da raiz da skill

```bash
python scripts/check_package.py --root . --self-test
```

O verificador cobre integridade estrutural, referências internas e regressões do comparador textual. Ele não substitui validação científica ou semântica do conteúdo produzido pelo agente.

## Limites

A skill não autoriza inventar dados, referências, páginas, citações, procedimentos, resultados, documentos ou regras editoriais. Quando uma afirmação externa exige verificação e a tarefa não autoriza ou não permite pesquisa, o limite deve permanecer visível.

## Citação

> Sampaio, Rafael Cardoso. *Escrita Acadêmica*. Skill para agentes de IA. Versão 1.3.0. 2026.

Licença MIT conforme o arquivo LICENSE da raiz do repositório.
