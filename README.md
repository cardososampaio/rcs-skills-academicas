# Skills Acadêmicas

> [!TIP]
> ## 👉 Nunca usou agentes de IA ou skills? [**CLIQUE AQUI**](#tutorial-para-iniciantes)
> Tutorial passo a passo, sem terminal e sem programação. Mostra como baixar e instalar no Claude, ChatGPT, Gemini, Antigravity e Copilot, e onde aprender mais.

> [!WARNING]
> **Estas skills são experimentais.** A IA pode errar, inventar ou se comportar de forma diferente em cada ferramenta, mesmo seguindo a skill.
> **Antes de usar, confira as regras sobre IA da sua instituição, do seu programa e do periódico ou editora** a que o texto se destina, inclusive sobre declaração de uso.
> Não envie manuscritos inéditos, dados de participantes ou material confidencial sem verificar como a ferramenta trata esses dados.
> Nenhum resultado dispensa a leitura, a conferência e a responsabilidade de quem pesquisa.

Coleção gratuita, em português, de **skills para agentes de inteligência artificial na pesquisa acadêmica**, criada por Rafael Cardoso Sampaio. São cinco skills para buscar literatura, fichar textos, escrever, avaliar manuscritos e melhorar prompts, com atenção à pesquisa brasileira e às Humanidades e Ciências Sociais.

Uma skill é uma pasta com instruções que ensina o agente a fazer um tipo de trabalho do jeito que um pesquisador cuidadoso faria. Você instala uma vez e o agente passa a seguir o procedimento quando o pedido combina. Todas as skills desta coleção seguem as mesmas regras de base.

- referência, página, citação e dado só entram no trabalho se vierem do material consultado
- o agente separa o que está no texto do que ele interpreta
- o que não pôde ser verificado aparece como lacuna, e não é preenchido com texto plausível
- o resultado é apoio ao seu julgamento, nunca substituto dele

## As skills

| Skill | Para quê | O que você recebe |
|---|---|---|
| [Busca Acadêmica](skills/busca-academica/) | Encontrar e revisar literatura brasileira e internacional | Revisão breve ou relatório aprofundado, planilha e arquivo BibTeX com todas as referências, gráficos e mapa de evidências |
| [Fichamento Acadêmico](skills/fichamento-academico/) | Ler e fichar artigos, capítulos, livros e teses | Fichamento detalhado com citações localizadas por página e, com várias fontes, mapa comparando o que cada uma sustenta |
| [Escrita Acadêmica](skills/escritaacademica/) | Planejar, redigir, revisar, condensar e traduzir textos acadêmicos | O texto pronto, preservando seu argumento, seus dados, suas citações e sua voz |
| [Parecerista Acadêmico](skills/parecerista-academico/) | Avaliar um manuscrito antes de submeter ou ao dar parecer | Parecer com problemas por gravidade, verificação das afirmações centrais e sugestões viáveis, sem notas ou chance de aceite |
| [Melhorar Prompts Acadêmicos](skills/melhorar-prompts-academicos/) | Criar ou melhorar uma instrução para a IA | Prompt revisado e explicação do que mudou |

## Qual usar

| Pedido | Skill |
|---|---|
| "Quero saber o que já se publicou sobre participação digital no Brasil" | Busca Acadêmica |
| "Preciso de um estado da arte com planilha e BibTeX para o Zotero" | Busca Acadêmica |
| "Faça o fichamento deste artigo em PDF" | Fichamento Acadêmico |
| "Compare o que estes três textos dizem sobre a mesma pergunta" | Fichamento Acadêmico |
| "Revise a discussão do meu artigo sem mudar meu estilo" | Escrita Acadêmica |
| "Traduza meu resumo para inglês" | Escrita Acadêmica |
| "Avalie meu manuscrito como um parecerista exigente" | Parecerista Acadêmico |
| "Me ajude a responder aos pareceristas" | Parecerista Acadêmico |
| "Este prompt para fichar artigos está bom?" | Melhorar Prompts Acadêmicos |

As skills conversam entre si. A busca e o fichamento produzem um **mapa de evidências**, uma tabela que liga cada afirmação às fontes que a apoiam, contradizem ou não permitem decidir, com a página ou seção de onde veio. A escrita usa esse mapa para não afirmar mais do que as fontes permitem, e o parecerista o usa para conferir revisões de literatura.

## Instalação para quem usa terminal

Nunca usou o terminal? Vá ao [tutorial para iniciantes](#tutorial-para-iniciantes).

```bash
git clone --depth 1 https://github.com/cardososampaio/rcs-skills-academicas.git
```

Copie a pasta inteira da skill desejada, de `skills/`, para o local que o seu agente lê e abra uma sessão nova. Não copie só o `SKILL.md`, porque as pastas `references`, `assets` e `scripts` fazem parte do procedimento.

| Agente | Onde instalar |
|---|---|
| Claude Code | `~/.claude/skills/` ou `.claude/skills/` no projeto |
| Codex | `~/.agents/skills/` ou `.agents/skills/` no projeto |
| OpenCode | `.opencode/skills/`, `.agents/skills/` ou `.claude/skills/` |
| Antigravity | `~/.gemini/config/skills/` ou `.agents/skills/` no projeto |

Os caminhos mudam com as versões das ferramentas. Confira a documentação vigente.

Os pacotes ZIP prontos ficam em [`baixar/`](baixar). Depois de alterar uma skill, regrave-os com `python scripts/empacotar.py --baixar`.

### Requisitos técnicos

- Busca Acadêmica, Parecerista e Escrita trazem scripts em Python 3.10 ou superior, só com a biblioteca padrão.
- A Busca Acadêmica consulta OpenAlex, SciELO, DOAJ, Crossref e Semantic Scholar e por isso funciona melhor em agentes com acesso à internet. Sem esse acesso, ela usa a pesquisa do próprio agente ou planilhas exportadas das bases.
- Fichamento e Melhorar Prompts são só instruções e funcionam em qualquer ferramenta que aceite skills.

## Versões

| Skill | Versão |
|---|---|
| Busca Acadêmica | 1.2.0 |
| Fichamento Acadêmico | 3.1.0 |
| Escrita Acadêmica | 1.3.0 |
| Parecerista Acadêmico | 2.2.0 |
| Melhorar Prompts Acadêmicos | 1.0.0 |

Coleção na versão 1.5.0, de 6 de dezembro de 2026. O que mudou em cada skill está no `README.md` da pasta correspondente.

### Estado de verificação

- A Busca Acadêmica tem 100 testes automatizados, todos aprovados em Linux com Python 3.13.
- Parecerista e Escrita têm verificadores de integridade do pacote, aprovados.
- Um teste da raiz, `tests/test_contrato_mapa.py`, confere que o contrato do mapa de evidências é idêntico nas quatro skills que o usam.
- Os casos de comportamento em `assets/casos-avaliacao.json` descrevem o que se espera das skills, mas os casos mais recentes ainda não foram executados com modelo. Não há medição que comprove ganho de qualidade entre versões.
- A instalação não foi testada em todas as plataformas listadas no tutorial.

## Estrutura do repositório

```text
skills/     as cinco skills, uma pasta por skill
baixar/     pacotes ZIP prontos para instalar
scripts/    empacotador dos ZIPs
tests/      teste do contrato comum do mapa de evidências
```

## Como citar

> Sampaio, Rafael Cardoso. *Skills Acadêmicas*. Coleção de skills para agentes de IA. Versão 1.5.0. 2026. https://github.com/cardososampaio/rcs-skills-academicas

Para citar uma skill específica, use o `CITATION.cff` da pasta dela.

## Licença e procedência

MIT. Consulte [`LICENSE`](LICENSE). O mapa de evidências e o módulo de verificação adaptam padrões do projeto [research-loop-skills](https://github.com/wrencanfly/research-loop-skills), também sob licença MIT. A atribuição detalhada está em cada arquivo adaptado.

---

## Tutorial para iniciantes

### Primeiro, o que é isso?

- **Agente de IA** é o programa ou site de inteligência artificial com que você conversa e que também executa tarefas, como ler arquivos, pesquisar e criar documentos. Exemplos são Claude, ChatGPT, Gemini, Antigravity e Copilot.
- **Skill**, ou "habilidade", é um pacote de instruções que ensina o agente a fazer um tipo de trabalho do jeito certo. Pense nela como um protocolo de pesquisa que o agente consulta sozinho quando o pedido combina.
- **ZIP** é uma pasta compactada em um único arquivo. Nas instalações abaixo, normalmente **você não precisa abri-lo**.

Você não precisa saber programar nem instalar as cinco. Comece por uma.

### Passo 1. Baixar

#### Jeito mais fácil, baixe só a skill que você quer

Escolha a coluna do seu agente e clique em **Baixar**. O arquivo vai para a pasta **Downloads**.

| Skill | Para Claude, ChatGPT e Antigravity | Para Gemini e Copilot |
|---|---|---|
| **Busca Acadêmica**. Encontrar e revisar literatura | [⬇️ Baixar](https://github.com/cardososampaio/rcs-skills-academicas/raw/main/baixar/claude-chatgpt-antigravity/busca-academica.zip) | [⬇️ Baixar](https://github.com/cardososampaio/rcs-skills-academicas/raw/main/baixar/gemini-copilot/busca-academica-gemini-copilot.zip) |
| **Fichamento Acadêmico**. Fichar textos | [⬇️ Baixar](https://github.com/cardososampaio/rcs-skills-academicas/raw/main/baixar/claude-chatgpt-antigravity/fichamento-academico.zip) | [⬇️ Baixar](https://github.com/cardososampaio/rcs-skills-academicas/raw/main/baixar/gemini-copilot/fichamento-academico-gemini-copilot.zip) |
| **Escrita Acadêmica**. Escrever, revisar e traduzir | [⬇️ Baixar](https://github.com/cardososampaio/rcs-skills-academicas/raw/main/baixar/claude-chatgpt-antigravity/escritaacademica.zip) | [⬇️ Baixar](https://github.com/cardososampaio/rcs-skills-academicas/raw/main/baixar/gemini-copilot/escritaacademica-gemini-copilot.zip) |
| **Parecerista Acadêmico**. Avaliar manuscritos | [⬇️ Baixar](https://github.com/cardososampaio/rcs-skills-academicas/raw/main/baixar/claude-chatgpt-antigravity/parecerista-academico.zip) | [⬇️ Baixar](https://github.com/cardososampaio/rcs-skills-academicas/raw/main/baixar/gemini-copilot/parecerista-academico-gemini-copilot.zip) |
| **Melhorar Prompts Acadêmicos**. Melhorar instruções para a IA | [⬇️ Baixar](https://github.com/cardososampaio/rcs-skills-academicas/raw/main/baixar/claude-chatgpt-antigravity/melhorar-prompts-academicos.zip) | [⬇️ Baixar](https://github.com/cardososampaio/rcs-skills-academicas/raw/main/baixar/gemini-copilot/melhorar-prompts-academicos-gemini-copilot.zip) |

As duas colunas têm o mesmo conteúdo. Muda só a forma como o ZIP é organizado, porque cada plataforma exige um formato.

<details>
<summary><b>Outro jeito, baixar o repositório inteiro pelo botão Code</b></summary>

1. Suba até o topo desta página.
2. Clique no botão verde **Code**.
3. No menu que abre, clique em **Download ZIP**.
4. Vá à pasta **Downloads**, clique no arquivo com o botão direito e escolha **Extrair tudo**. No Mac, dê dois cliques.
5. Abra a pasta extraída e entre em **baixar**. Ali estão os ZIPs prontos de cada skill.

**Atenção.** O ZIP grande, do repositório inteiro, não é o que se envia ao agente. Envie o ZIP de uma skill, que está dentro de `baixar`.

</details>

### Passo 2. O atalho que costuma funcionar

Em muitos agentes basta **anexar o ZIP na conversa**, pelo botão de clipe ou **+**, e escrever

> Instale a skill que está neste arquivo ZIP. Depois me confirme se ela aparece na minha lista de skills.

Depois confira na tela de skills do seu agente se ela realmente apareceu. Se o agente só leu o arquivo, sem instalar, use o passo a passo abaixo.

### Passo 3. Passo a passo por ferramenta

Clique no nome da sua ferramenta. Os passos seguem a documentação oficial consultada em dezembro de 2026. Nomes de botões, planos e telas mudam com frequência e podem aparecer em inglês ou português.

<details>
<summary><b>Claude, site (claude.ai), aplicativo e Cowork</b></summary>

Use o ZIP da coluna **Claude, ChatGPT e Antigravity**. A instalação de skills está disponível inclusive no plano gratuito.

1. Entre em [claude.ai](https://claude.ai) ou abra o aplicativo do Claude.
2. Em **Settings / Configurações → Capabilities / Capacidades**, ligue a execução de código e criação de arquivos (*Code execution and file creation*).
3. Abra **Customize / Personalizar → Skills** ([atalho](https://claude.ai/customize/skills)).
4. Clique em **+**, depois em **Create skill** e depois em **Upload a skill**.
5. Escolha o ZIP baixado e confira se a skill ficou ligada.

**Cowork, o modo de tarefas,** está disponível em planos pagos. As skills ligadas na sua conta podem ser usadas nele. É a opção mais indicada para a Busca Acadêmica, que precisa rodar scripts e consultar bases.

**Em universidades com plano Team ou Enterprise,** o administrador precisa habilitar skills. Se o botão não aparecer, fale com a área de TI.

Fontes. [Usar skills no Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) e [Começar no Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork).

</details>

<details>
<summary><b>ChatGPT, site, Work e aplicativo de computador</b></summary>

Use o ZIP da coluna **Claude, ChatGPT e Antigravity**. O que você consegue fazer depende do plano.

**Planos Business, Enterprise e Edu, pelo site**

1. Entre em [chatgpt.com](https://chatgpt.com).
2. Na barra lateral, clique em **Plugins**.
3. Abra a aba **Skills**.
4. Clique em **Add** (em algumas telas, **Create** ou **New skill**) e depois em **Upload from your computer**.
5. Escolha o ZIP. O ChatGPT verifica o arquivo antes de liberar a skill.
6. Para usar, descreva a tarefa ou digite **@** e escolha a skill.

**Planos pessoais (gratuito, Go, Plus, Pro).** Pela documentação da OpenAI, skills avulsas funcionam no **aplicativo do ChatGPT para computador** e no Codex, e o envio pelo site pode não aparecer.

1. Instale e abra o aplicativo do ChatGPT.
2. Em uma tarefa (Work ou Codex), anexe o ZIP e peça *"Instale esta skill na minha pasta de skills."*
3. Confira em **Skills**, na barra lateral.

Também é possível pedir, sem baixar nada, *"$skill-installer instale a skill de https://github.com/cardososampaio/rcs-skills-academicas/tree/main/skills/fichamento-academico"*, trocando o nome no fim pela skill desejada.

Fontes. [Skills no ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) e [Build skills](https://learn.chatgpt.com/docs/build-skills).

</details>

<details>
<summary><b>Gemini, site (gemini.google.com), tarefas e celular</b></summary>

Use o ZIP da coluna **Gemini e Copilot**. É preciso ter 18 anos ou mais e estar conectado.

1. No computador, entre em [gemini.google.com](https://gemini.google.com).
2. Na barra lateral, clique em **Personalizar**. Se não aparecer, clique antes em **Mais**.
3. No alto, clique em **Habilidades**.
4. Clique em **Criar → Fazer upload**.
5. Escolha o ZIP, clique em **Abrir**, revise e clique em **Criar**.
6. Em uma conversa ou tarefa, digite **@** ou **/** e escolha a habilidade. O Gemini também pode usá-la sozinho quando for pertinente.

**Limite importante.** No Gemini, os scripts das habilidades não acessam a internet. Na Busca Acadêmica, o agente precisa usar a pesquisa dele ou uma planilha exportada das bases que você enviar.

Fonte. [Criar e gerenciar habilidades no Gemini](https://support.google.com/gemini/answer/17094296?hl=pt-BR).

</details>

<details>
<summary><b>Antigravity (Google), aplicativo de computador</b></summary>

Use o ZIP da coluna **Claude, ChatGPT e Antigravity**.

1. Baixe o aplicativo em [antigravity.google/download](https://antigravity.google/download), instale e entre com sua conta.
2. Crie um projeto apontando para uma pasta do seu computador, ou comece a conversar pela tela inicial.
3. Anexe o ZIP, ou coloque-o na pasta do projeto, e peça

> Descompacte este ZIP em ~/.gemini/config/skills/ para que a skill fique disponível em todos os meus projetos. Confirme o caminho final do arquivo SKILL.md.

4. O agente pode pedir permissão para mexer em arquivos. Leia antes de aprovar.
5. Abra uma conversa nova. Para chamar a skill, digite **/** seguido do nome, como `/fichamento-academico`.

**Fazendo à mão no Windows.** Extraia o ZIP e mova a pasta da skill para `C:\Users\SEU_USUARIO\.gemini\config\skills\`. No fim deve existir `...\skills\fichamento-academico\SKILL.md`.

Fonte. [Agent skills no Antigravity](https://antigravity.google/docs/skills/).

</details>

<details>
<summary><b>Microsoft 365 Copilot, criando um agente</b></summary>

Use o ZIP da coluna **Gemini e Copilot**. Requer assinatura do Microsoft 365 com Copilot Chat, e a universidade pode restringir a função.

1. Abra o [Copilot](https://m365.cloud.microsoft).
2. Clique em **Agents & Skills** (Agentes) e depois em **New agent** (Novo agente).
3. Na aba **Configure**, abra **Skills** e clique em **Add**.
4. Envie o ZIP completo, sem extrair.
5. Revise e teste na aba **Try it**.

**Limites.** Cada agente aceita até 8 skills e os scripts não acessam a internet. As instruções principais da Busca Acadêmica e do Fichamento Acadêmico passam do limite de 20 mil caracteres do Copilot, e o envio dessas duas pode ser recusado. Escrita, Parecerista e Melhorar Prompts ficam dentro do limite.

Fonte. [Adicionar skills no Agent Builder](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-add-skills).

</details>

<details>
<summary><b>Claude Code, Codex e OpenCode</b></summary>

Anexe ou indique o ZIP e peça ao agente para instalá-lo na pasta de skills dele. Os caminhos estão em [Instalação para quem usa terminal](#instalação-para-quem-usa-terminal).

</details>

### Passo 4. Testar

Abra uma conversa nova e faça um pedido citando a skill.

| Skill | Pedido de teste |
|---|---|
| Busca Acadêmica | "Use a skill busca-academica e faça uma busca simples sobre orçamento participativo no Brasil." |
| Fichamento Acadêmico | "Use a skill fichamento-academico e fiche este artigo." (anexe um PDF) |
| Escrita Acadêmica | "Use a skill escritaacademica e revise este parágrafo sem mudar meu estilo." |
| Parecerista Acadêmico | "Use a skill parecerista-academico e avalie este manuscrito." (anexe um texto seu, não um manuscrito alheio confidencial) |
| Melhorar Prompts Acadêmicos | "Use a skill melhorar-prompts-academicos e melhore este prompt." |

Nem toda ferramenta executa todos os scripts. Se o agente disser que não conseguiu rodar uma conferência, trate aquele ponto como **não verificado**.

### Antes de usar no seu trabalho

- **Leia o que a IA entregou.** Confira referências, páginas e citações no original antes de usá-las. Um DOI com aparência correta não prova que o artigo existe ou diz o que a IA afirma.
- **Manuscritos de terceiros.** Pareceres para periódicos envolvem texto confidencial. Muitas editoras proíbem enviá-lo a ferramentas de IA. Verifique a política antes.
- **Dados de pesquisa.** Entrevistas, questionários e dados pessoais seguem as regras do comitê de ética e da LGPD. Em chat na nuvem, anexar um arquivo já o envia ao fornecedor.
- **Declaração de uso.** Periódicos e programas de pós-graduação têm regras próprias sobre declarar o uso de IA. Consulte-as.
- **Instale skills só de fontes em que confia.** Uma skill é um conjunto de instruções que o agente segue. Se tiver dúvida, abra o `SKILL.md` e leia o que ele pede.

### Para aprender mais

Escrevi alguns textos que explicam, sem jargão técnico, o que são skills e agentes e como usá-los na pesquisa.

1. [De um prompt a um artigo inteiro, o que são skills para agentes de IA na pesquisa acadêmica](https://cardososampaio.substack.com/p/de-um-prompt-a-um-artigo-inteiro) explica o que é uma skill e por que vale guardar seus procedimentos de pesquisa.
2. [Transformei meus procedimentos de pesquisa em cinco skills abertas para agentes de IA](https://cardososampaio.substack.com/p/transformei-meus-procedimentos-de) apresenta esta coleção e cada uma das cinco skills.
3. [Análise qualitativa com agentes de IA sem programação](https://cardososampaio.substack.com/p/analise-qualitativa-com-agentes-de) mostra uma skill de análise temática reflexiva e um teste do seu efeito no rigor das análises. A skill fica no repositório [analise-tematica-reflexiva](https://github.com/labiia-lab/analise-tematica-reflexiva).
4. [Quando uma IA vira uma equipe de trabalho, o que são subagentes e como utilizá-los na pesquisa acadêmica](https://cardososampaio.substack.com/p/quando-uma-ia-vira-uma-equipe-de) explica como um agente pode dividir uma tarefa entre outros, por exemplo para fichar vários textos em paralelo.

#### Curso introdutório sobre agentes de IA para a pesquisa acadêmica

Dei um curso inicial sobre agentes de IA para a pesquisa acadêmica, com quase quatro horas de duração. A [pasta do curso](https://drive.google.com/drive/folders/1wBcRtzD20xWZuUMbYMUSRARZphxcXPtI) reúne tudo o que é preciso para acompanhá-lo, e as aulas estão no YouTube.

- [Aula 1](https://www.youtube.com/watch?v=rY4V-SKqSZE)
- [Aula 2](https://www.youtube.com/watch?v=6-KDVicu02Y)

O material está disponível por tempo limitado, porque o curso será regravado.

### Deu errado?

| Problema | O que tentar |
|---|---|
| A opção de skills não aparece | Verifique o plano, ligue a execução de código (Claude) ou fale com o administrador |
| O envio do ZIP falha | Confira se baixou o ZIP da coluna certa e não o do repositório inteiro |
| O agente não usa a skill | Confira se ela está ligada e cite o nome dela no pedido |
| A busca não encontra nada | O agente pode estar sem acesso à internet. Peça para ele usar a pesquisa própria ou envie uma planilha exportada de uma base |
| Nada funciona | Anexe o ZIP na conversa e peça para o agente ler o arquivo `SKILL.md` e seguir as instruções. Não é uma instalação, mas permite experimentar |

[⬆️ Voltar ao início](#skills-acadêmicas)
