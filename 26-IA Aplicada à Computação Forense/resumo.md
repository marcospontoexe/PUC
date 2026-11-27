# Resumo: IA Aplicada à Computação Forense

Este resumo cobre as 8 unidades da disciplina **IA Aplicada à Computação Forense** (PUCPR EAD), na ordem do material e com os mesmos exemplos dos PDFs. Ele foi escrito para quem já conhece programação e o básico de machine learning, mas está chegando agora à perícia digital, por isso os termos de forense e de direito são explicados na primeira vez que aparecem. Ao terminar, você deve conseguir descrever uma perícia da coleta ao laudo e dizer em que etapa cada técnica de IA ajuda o perito.

## Índice

- [Como usar este resumo](#como-usar-este-resumo)
- [A ideia central da disciplina](#a-ideia-central-da-disciplina)
- [Unidade 1: objetivo da computação forense](#unidade-1-objetivo-da-computação-forense)
  - [Vestígio, evidência e indício](#vestígio-evidência-e-indício)
  - [Crimes cibernéticos próprios e impróprios](#crimes-cibernéticos-próprios-e-impróprios)
- [Unidade 2: o processo de computação forense](#unidade-2-o-processo-de-computação-forense)
  - [1. Coleta](#1-coleta)
  - [2. Exame](#2-exame)
  - [3. Análise](#3-análise)
  - [4. Resultados](#4-resultados)
- [Unidade 3: modalidades de perícia e suítes forenses](#unidade-3-modalidades-de-perícia-e-suítes-forenses)
  - [Seis modalidades de perícia](#seis-modalidades-de-perícia)
  - [Quatro suítes conhecidas](#quatro-suítes-conhecidas)
- [Unidade 4: a IA na investigação forense](#unidade-4-a-ia-na-investigação-forense)
  - [Os cinco passos para aplicar IA](#os-cinco-passos-para-aplicar-ia)
  - [Onde a IA mais ajuda: na análise](#onde-a-ia-mais-ajuda-na-análise)
- [Unidade 5: árvore de decisão, sistemas especialistas, lógica fuzzy e tipos de perícia](#unidade-5-árvore-de-decisão-sistemas-especialistas-lógica-fuzzy-e-tipos-de-perícia)
  - [Árvore de decisão](#árvore-de-decisão)
  - [Sistema especialista](#sistema-especialista)
  - [Lógica fuzzy](#lógica-fuzzy)
  - [Perícias forenses no meio digital](#perícias-forenses-no-meio-digital)
  - [Exercício: Forensic Lab, case #404](#exercício-forensic-lab-case-404)
- [Unidade 6: visão computacional e dispositivos móveis](#unidade-6-visão-computacional-e-dispositivos-móveis)
  - [Como funciona uma CNN](#como-funciona-uma-cnn)
  - [Detecção de objetos com YOLO](#detecção-de-objetos-com-yolo)
  - [Forense em dispositivos móveis e portáteis](#forense-em-dispositivos-móveis-e-portáteis)
- [Unidade 7: machine learning, mineração de processos, laudo e antiforense](#unidade-7-machine-learning-mineração-de-processos-laudo-e-antiforense)
  - [Machine learning](#machine-learning)
  - [Principais algoritmos](#principais-algoritmos)
  - [Métricas de avaliação](#métricas-de-avaliação)
  - [Mineração de processos](#mineração-de-processos)
  - [Laudo pericial](#laudo-pericial)
  - [Erros comuns numa perícia](#erros-comuns-numa-perícia)
  - [Antiforense](#antiforense)
  - [Os notebooks da unidade](#os-notebooks-da-unidade)
- [Unidade 8: fechamento](#unidade-8-fechamento)
- [Mapa: técnicas de IA e usos forenses](#mapa-técnicas-de-ia-e-usos-forenses)
- [Glossário](#glossário)

## Como usar este resumo

- Cada unidade começa com uma linha **Fonte**, com o link do PDF e as páginas de cada tema. Use-a para voltar ao texto original.
- Cada unidade termina com perguntas "Para fixar". A resposta fica escondida: tente responder antes de clicar.
- Os blocos marcados com **Nota do resumo** não estão nos PDFs. Trazem exemplos numéricos, termos que o material só cita e ligações entre unidades. As definições curtas entre parênteses, para termos que o material usa sem explicar, também são complementos do resumo.
- Quando um exemplo de nota não vem de nenhuma fonte, ele aparece marcado como hipotético.
- Videoaulas e podcasts não estão nos PDFs. Quando um tema só aparece neles, o resumo avisa.
- Os diagramas usam Mermaid. No GitHub eles aparecem desenhados. Na pré-visualização do VS Code, só com uma extensão de Mermaid instalada.

---

## A ideia central da disciplina

Quatro ideias atravessam todas as unidades:

1. **Preservar vem antes de investigar.** É a "dica de ouro" do fechamento (Unidade 8). Uma evidência alterada, mesmo sem querer, pode anular a perícia inteira. Por isso a cadeia de custódia (o registro de quem teve acesso à evidência, quando e por quê), as cópias bit a bit e os hashes (a "impressão digital" de um arquivo, explicada na Unidade 2) aparecem em quase todas as unidades.
2. **A perícia segue um processo em quatro etapas:** coleta, exame, análise e resultados. A cada etapa o material fica mais refinado: as mídias apreendidas viram dados, os dados viram informações e as informações viram evidências. O produto final é o laudo pericial, o documento técnico em que o perito conta o que fez e o que encontrou.
3. **A IA apoia, mas não decide.** Ela entra sobretudo na análise, para fazer triagem de grandes volumes, achar padrões e anomalias e correlacionar eventos. Interpretar, decidir e assinar continua sendo trabalho do perito.
4. **Imparcialidade e clareza.** O perito não pode julgar com base em opinião pessoal nem ter vínculo com as partes do processo. O laudo precisa ser técnico e, ao mesmo tempo, compreensível para juízes e advogados.

```mermaid
flowchart LR
    C["Coleta<br/>mídias"] --> E["Exame<br/>dados"]
    E --> A["Análise<br/>informações"]
    A --> R["Resultados<br/>evidências e laudo"]
    A -.->|achou algo novo| E
    IA["Técnicas de IA<br/>Unidades 4 a 7"] --> A
```

Leia da esquerda para a direita: cada caixa é uma etapa, com o material que ela trata logo abaixo do nome. A seta pontilhada mostra que a análise pode mandar o perito de volta ao exame quando aparece algo novo. A caixa das técnicas de IA mostra em que etapa elas entram.

As Unidades 1 a 3 dão a base de computação forense: conceitos, processo, modalidades e ferramentas. As Unidades 4 a 7 mostram onde a IA ajuda: árvores de decisão, sistemas especialistas, lógica fuzzy, visão computacional, machine learning (aprendizado de máquina) e mineração de processos. A Unidade 7 termina no laudo, onde todo o trabalho vira prova, e a Unidade 8 revisa a disciplina.

---

## Unidade 1: objetivo da computação forense

**Fonte:** [PDF da Unidade 1](1-Objetivo%20da%20Computa%C3%A7%C3%A3o%20Forense.pdf), 12 páginas. Definições (p. 3), as quatro perguntas e os sete objetivos (pp. 4–6), vestígio, evidência e indício (pp. 6–7), princípios (p. 8), crimes cibernéticos (p. 9) e aplicações (p. 10).

### Ciência forense e computação forense

- "Forense" é o que é próprio dos tribunais e do foro jurídico. "Ciência" indica um estudo sistemático, com procedimentos rigorosos e verificáveis.
- A **ciência forense** usa métodos científicos para investigar fatos, analisar evidências e subsidiar decisões da justiça. Ela reúne áreas como criminologia, medicina legal e psicologia, conforme o caso. Para Athayde (2019), é "a busca pela verdade", em apoio à justiça civil e criminal.
- A **computação forense** leva esse rigor científico para dispositivos, redes e dados eletrônicos. Seu objetivo é identificar, preservar, analisar e apresentar evidências digitais de forma tecnicamente confiável e juridicamente válida. Ela combina direito e ciência da computação.
- A mesma área também é chamada de perícia digital, forense digital e forense computacional.
- Para Dalla Vecchia (2019), forense computacional é o exame técnico, feito por um especialista, de informações armazenadas em mídias digitais, incluindo o hardware quando necessário. A perícia pode ser criminal, cível ou particular, quando uma empresa investiga sem envolver a justiça, ao menos no início.

**Crime cibernético**, segundo a Norton (2021), é todo crime executado on-line ou principalmente on-line: roubo de identidade, violações de segurança, pornografia de vingança, cyberstalking, assédio, bullying, exploração sexual infantil e até terrorismo. A perícia também examina ataques como ransomware, phishing e negação de serviço (DoS).

### As quatro perguntas do cientista forense

Segundo Arnes (2018), o cientista forense estabelece fatos que respondem a quatro perguntas:

1. O que aconteceu?
2. Como aconteceu?
3. Quem esteve envolvido?
4. Quando aconteceu?

Nem sempre dá para responder com certeza total. Nesses casos, o profissional usa estatística e expressa os resultados em termos de probabilidade.

### Os sete objetivos da computação forense

| Objetivo | O que significa |
|---|---|
| Coleta de evidências | Identificar, preservar e coletar dados eletrônicos garantindo sua integridade |
| Análise forense | Examinar os dados para achar padrões, relações e informações relevantes |
| Recuperação de dados | Recuperar dados apagados, corrompidos ou ocultos para reconstruir eventos |
| Identificação de atividades suspeitas | Detectar comportamentos suspeitos em sistemas e redes, e a origem das ameaças |
| Autenticação de evidências | Garantir que as evidências são autênticas, não foram alteradas e valem em tribunal |
| Relatórios técnicos | Apresentar os resultados de forma que juristas e leigos entendam |
| Colaboração com a justiça | Integrar peritos, advogados, polícia e demais agentes do processo |

### Vestígio, evidência e indício

Os três termos parecem sinônimos, mas não são (Athayde, 2019):

| Termo | Definição | Em que momento aparece |
|---|---|---|
| **Vestígio** | Objeto ou material encontrado no local do crime que pode ser relevante | Na coleta. Tudo é tratado como importante até que se prove o contrário |
| **Evidência** | O vestígio que, depois de avaliado, analisado ou examinado, comprovou vínculo direto com o fato. No processo, é a **prova material** | Depois do exame e da análise |
| **Indício** | Circunstância conhecida, provada e relacionada ao fato, que permite, combinada com outros elementos, uma conclusão indutiva | No raciocínio sobre o caso |

- Toda evidência é um indício, mas nem todo indício é uma evidência. O indício pode ter natureza subjetiva e abrange todos os demais meios de prova.
- Os **indícios objetivos** nascem de uma evidência e sempre decorrem de um procedimento pericial. Na justiça, são chamados de **prova indiciária**.

> **Nota do resumo:** um exemplo hipotético para fixar. Num caso de vazamento, o pendrive encontrado na mesa do suspeito é um **vestígio**. Se o exame mostrar que ele contém os arquivos sigilosos copiados na data do vazamento, vira **evidência**. O fato provado de que o suspeito pediu demissão dois dias depois é um **indício**: sozinho não prova nada, mas reforça a conclusão quando combinado com a evidência.

### Dois princípios vindos da criminalística

- **Juízo de valor:** o perito precisa se despir de preconceitos. Se deixar a opinião pessoal sobre alguém guiar a análise, chega a conclusões sem fundamento e prejudica a busca pela verdade.
- **Princípio da troca de Locard:** quando coisas ou pessoas entram em contato, sempre há transferência entre elas. Na forense digital, o alerta é que a evidência pode não ser só de quem a produziu: o próprio perito pode contaminá-la durante a investigação.

### Crimes cibernéticos próprios e impróprios

Um cibercrime é qualquer delito que use computador, rede ou dispositivo de hardware. O dispositivo pode ser o agente, o facilitador ou o alvo. Muitos são crimes clássicos que só ganharam o poder da tecnologia (Velho, 2016).

| Tipo | Definição | Exemplos do material |
|---|---|---|
| **Próprio** (exclusivamente cibernético) | Só existe em ambiente computacional: a tecnologia é meio e objeto do delito | Criar e disseminar vírus e códigos maliciosos |
| **Impróprio** (aberto) | Usa a tecnologia, mas poderia acontecer sem ela | Ameaças e furtos |

### Para que serve a forense

- **Fins legais:** espionagem industrial ou política, roubo de identidade, extorsão, ameaças.
- **Ações disciplinares internas:** uso indevido de recursos da empresa, como acesso a sites ou e-mails indevidos, inclusive por quem caiu em engenharia social.
- **Investigação de ações ilegais**, intencionais ou não: tratamento de evidências, produção de laudos e validação de casos criminais.

O podcast da unidade trata da ética "ilibada" exigida do perito e dos cuidados práticos na perícia. Esse conteúdo está só no áudio.

### Para fixar

<details>
<summary>1. Qual a diferença entre vestígio e evidência?</summary>

O vestígio é tudo o que foi encontrado e pode ser relevante. A evidência é o vestígio que, depois de examinado, comprovou vínculo direto com o fato investigado. Na justiça, a evidência é a prova material.
</details>

<details>
<summary>2. Por que o princípio de Locard preocupa o perito digital?</summary>

Porque todo contato transfere algo. Ao manipular um dispositivo, o perito pode alterar dados (datas de acesso, arquivos temporários) e contaminar a evidência. Por isso a preservação vem antes de qualquer análise.
</details>

<details>
<summary>3. Um golpe combinado por mensagem de celular é crime próprio ou impróprio?</summary>

Impróprio. O golpe usa a tecnologia, mas poderia ser praticado sem ela (por telefone fixo ou pessoalmente). Crime próprio é o que só existe no ambiente computacional, como criar um vírus.
</details>

<details>
<summary>4. O que o perito faz quando não consegue responder a uma das quatro perguntas com certeza?</summary>

Usa estatística e expressa o resultado em termos de probabilidade, em vez de afirmar algo que não pode provar.
</details>

---

## Unidade 2: o processo de computação forense

**Fonte:** [PDF da Unidade 2](2-Processo%20de%20Computa%C3%A7%C3%A3o%20Forense.pdf), 11 páginas. Modelos de processo (p. 3), diagrama das etapas (p. 4), coleta (pp. 4–6), exame (pp. 7–8), análise (pp. 8–9), resultados (pp. 9–10) e podcast (p. 10).

### Vários modelos, mesma lógica

Cada autor divide o processo à sua maneira, e não há modelo certo ou errado:

| Fonte | Etapas |
|---|---|
| SWGDE (grupo de trabalho científico sobre evidência digital), da IOCE (organização internacional de provas de computador) | Obtenção e coleta, identificação, preservação, análise e apresentação |
| Jordaan (2013), do DFIRLABS da África do Sul | Identificação, preservação, exame e análise, e apresentação em tribunal |
| Dalla Vecchia (2019) | Identificação, coleta, exame, análise e resultados |
| **Esta disciplina** | **Coleta, exame, análise e resultados** |

O termo "forense computacional" também é usado para qualquer investigação de ataque, mesmo quando a justiça não está envolvida.

### O fluxo de mídias a evidências

O diagrama da unidade (p. 4) detalha o mesmo fluxo do [diagrama da ideia central](#a-ideia-central-da-disciplina), agora com as atividades de cada etapa:

| Etapa | Material | Atividades |
|---|---|---|
| **Coleta** | Mídias | Identificar, isolar a área, preservar dados, coletar evidências, garantir integridade, embalar, etiquetar e registrar a cadeia de custódia |
| **Exame** | Dados | Identificar, extrair, filtrar e documentar |
| **Análise** | Informações | Identificar e correlacionar pessoas, locais e eventos, reconstruir a cena e documentar |
| **Resultados** | Evidências | Redigir o laudo e anexar evidências e documentos |

No original, uma seta volta do fim para o começo: as etapas podem se repetir quantas vezes forem necessárias.

### 1. Coleta

É a primeira etapa, feita na cena do crime ou no local de busca e apreensão. Os dados do material não podem ser alterados de forma alguma.

A **cadeia de custódia** é uma das principais obrigações do perito: garantir a proteção e a integridade da prova, para que ninguém questione sua origem ou seu estado inicial. Qualquer suspeita pode anular a prova.

A primeira atitude é preservar os dados digitais, e os equipamentos não podem ser usados. O que fazer depende do estado em que o equipamento é encontrado:

| Situação | Nome | O que fazer | Por quê |
|---|---|---|---|
| Desligado | **Post mortem** ("após a morte") | Manter desligado e proteger as mídias contra gravação para duplicá-las | Ligar o equipamento altera arquivos e datas de último acesso e cria arquivos temporários, mesmo sem nenhuma ação |
| Ligado | **Live forensics** (forense ao vivo) | Antes de qualquer ação, copiar a memória RAM | A RAM tem informações voláteis, que se perdem ao desligar |

A data e a hora do equipamento precisam ser registradas, porque ajudam a explicar inconsistências de horário nos arquivos (Dalla Vecchia, 2019):

1. Se o equipamento estiver ligado, verifique a data e a hora antes de desligar e retirar as mídias.
2. Se estiver desligado, retire as mídias, ligue a máquina sem nenhuma mídia e confira a data e a hora no setup (a tela de configuração da placa-mãe, a BIOS).

Às vezes é preciso apreender o equipamento inteiro, e não só as mídias. Isso acontece quando há **quesitos** (as perguntas que a autoridade ou as partes fazem ao perito) sobre o próprio equipamento, como suspeita de componentes falsificados. Também acontece quando ele grava num sistema de arquivos proprietário, como alguns gravadores de vídeo (DVR).

Cuidados físicos na coleta:

- Identificar no local o que é útil: gabinetes, notebooks, tablets, HDs, pendrives, cartões de memória.
- Usar embalagens antiestáticas e com proteção contra quedas para mídias sensíveis.
- Fotografar ou filmar os itens e todo o ambiente. Depois, etiquetar, embalar e lacrar.
- Descrever cada item em detalhe, para o caso de as etiquetas ou as fotos se perderem.

Antes da análise, faz-se uma cópia fiel do original, bit a bit, incluindo a **área não alocada** (o espaço que o sistema de arquivos marca como livre, onde costumam ficar restos de arquivos apagados). Essa cópia se chama **espelhamento** ou duplicação, e o arquivo gerado é a **imagem forense**. O disco de destino precisa ter capacidade igual ou maior que o original. A análise é feita na cópia, e dá até para recuperar arquivos excluídos nela. Analisar a mídia original poderia alterar dados e comprometer a prova.

O fluxo da coleta, juntando o que foi dito acima:

```mermaid
flowchart TD
    A[Equipamento encontrado] --> B{Está ligado?}
    B -->|Sim| C[Copiar a memória RAM]
    C --> D[Anotar data e hora do equipamento]
    D --> E[Desligar e retirar as mídias]
    B -->|Não| F[Manter desligado e retirar as mídias]
    F --> G[Ligar sem mídia e ver data e hora no setup]
    E --> H["Fotografar, etiquetar, embalar e lacrar"]
    G --> H
    H --> I[Registrar na cadeia de custódia]
    I --> J[Fazer a cópia bit a bit]
    J --> K[Examinar e analisar só a cópia]
```

Comece pelo topo. O losango é a única decisão: o caminho da esquerda é o do equipamento ligado (live forensics), e o da direita, o do desligado (post mortem). Os dois se juntam nos cuidados físicos, e daí em diante todo o trabalho usa a cópia.

> **Nota do resumo:** a cópia vem acompanhada de um **hash**, uma espécie de impressão digital do conteúdo (MD5, SHA-1, SHA-256). Se um único bit mudar, o hash muda completamente. Calcula-se o hash do original e o da cópia: se forem iguais, a cópia é fiel. Recalculado depois, ele prova que nada foi alterado durante a investigação. A Unidade 3 e o [Modelo de Laudo Técnico](Modelo%20de%20Laudo%20T%C3%A9cnico.pdf) mostram isso na prática.

### 2. Exame

Aqui se aplicam filtros, buscas por palavra-chave e recuperação de dados excluídos. O objetivo é reduzir a quantidade de dados a analisar, descartando o que não interessa ao caso, como drivers e jogos.

- É uma etapa crítica, porque a análise parte do resultado do exame. Se uma parte do disco ficar sem exame, todo o processo pode ficar comprometido.
- O disco tem "camadas" (Almeida, 2011). Na mais superficial estão os arquivos visíveis do usuário. Nas mais internas estão arquivos ocultos, criptografados, temporários e apagados, fragmentos, bancos de dados e registros de impressão. Quanto mais fundo, mais complexa a exploração.
- **Indexação:** ao varrer todos os bits, localizam-se as assinaturas de arquivos conhecidas e monta-se um catálogo das cadeias alfanuméricas e de suas posições. Isso permite buscas rápidas por palavra-chave.

### 3. Análise

É a busca por vestígios ligados ao crime dentro do que foi extraído no exame.

- As autoridades precisam formular quesitos claros e específicos, como os tipos de arquivo procurados e nomes de pessoas ou empresas, que viram palavras-chave. Analisar manualmente todo o conteúdo seria inviável.
- O perito confere os resultados manualmente para decidir o que é evidência e vai para o laudo.
- A análise pode voltar ao exame. No exemplo do material, a autoridade pede buscas por X e Y. Na análise, o perito descobre que X e Y citam Z e uma "operação". Ele volta ao exame, acrescenta Z e "operação" aos filtros e analisa de novo, quantas vezes for preciso.
- Para Velho (2016), nesta etapa a intuição, a experiência e a habilidade técnico-investigativa do perito pesam tanto quanto a escolha das ferramentas.

### 4. Resultados

Os resultados são relatados num **laudo pericial** ou num **parecer técnico**. O documento traz a metodologia, os procedimentos aplicados, a relação das evidências encontradas e as respostas aos quesitos.

- O laudo é o principal documento emitido por um perito oficial.
- Deve ser claro e objetivo e evitar termos técnicos sempre que possível. Também deve ser imparcial: o perito observa, executa os procedimentos e relata o que encontrou, sem opinião pessoal.
- Depois da entrega, as autoridades podem devolver o laudo com dúvidas sobre os quesitos, e o perito presta os esclarecimentos.

> **Nota do resumo:** no processo judicial, o **laudo** é feito pelo perito nomeado pelo juiz. O **parecer técnico** costuma ser o documento do **assistente técnico**, o profissional contratado por uma das partes para acompanhar e, se for o caso, contestar a perícia. Essa figura reaparece na Unidade 7, na diligência.

O podcast da unidade comenta os desafios da área, como criptografia, esteganografia e o volume de dados. Esses temas voltam na Unidade 7, em antiforense.

### Para fixar

<details>
<summary>1. O perito encontra um computador ligado. O que ele faz primeiro?</summary>

Copia a memória RAM (live forensics), porque ela tem dados voláteis que se perdem ao desligar. Antes de desligar e retirar as mídias, também anota a data e a hora do equipamento.
</details>

<details>
<summary>2. Por que não se analisa diretamente o disco original?</summary>

Porque a análise poderia alterar os dados e comprometer a prova. Faz-se uma cópia bit a bit (espelhamento), incluindo a área não alocada, e todo o trabalho é feito nela.
</details>

<details>
<summary>3. Qual é a função principal da etapa de exame?</summary>

Reduzir o volume de dados: aplicar filtros, buscar palavras-chave, recuperar excluídos e indexar, descartando o que não interessa. A análise trabalha sobre o resultado do exame.
</details>

<details>
<summary>4. Por que o processo não é estritamente linear?</summary>

Porque a análise costuma revelar elementos novos (como o "Z" do exemplo). Aí o perito volta ao exame com novos filtros e analisa de novo, quantas vezes forem necessárias.
</details>

---

## Unidade 3: modalidades de perícia e suítes forenses

**Fonte:** [PDF da Unidade 3](3-Per%C3%ADcia%20computacional%3B%20fundamentos,%20modalidades%20e%20su%C3%ADtes%20forenses.pdf), 20 páginas. Modalidades (pp. 3–10), o que são suítes (pp. 10–11), EnCase (pp. 11–12), FTK Imager (pp. 12–13), Oxygen (pp. 13–14), ProDiscover (pp. 14–15), caso prático e curiosidade (pp. 16–17) e questões reflexivas (pp. 17–18).

### Seis modalidades de perícia

As seis seguem o mesmo rigor (integridade, autenticidade, nenhuma contaminação) e terminam num laudo pericial com os métodos, as evidências e as conclusões.

| Modalidade | Foco | Exemplo do material |
|---|---|---|
| **Informática forense** | Coletar, analisar e preservar evidências de crimes cibernéticos e incidentes de segurança | Vazamento de dados: os logs mostram acessos não autorizados aos servidores, e o exame revela que um funcionário copiou documentos para um dispositivo externo. Arquivos apagados recuperados confirmam o vazamento |
| **Recuperação de dados** | Reaver dados de dispositivos danificados, corrompidos ou formatados | Falha no armazenamento que a TI não resolveu: o perito acessa setores danificados, reconstrói arquivos e recomenda medidas preventivas |
| **Análise de malware** | Entender o comportamento, a origem e o impacto de vírus, worms, trojans, ransomware e spyware | Ataque de ransomware: o perito analisa as amostras em ambiente controlado e isolado (análise dinâmica), observando comunicações com servidores remotos e mudanças no sistema |
| **Auditoria digital** | Analisar logs e registros para verificar conformidade com políticas, normas e boas práticas | Empresa financeira: o perito examina datas e horários de acesso, logins com credenciais inválidas, acessos a áreas restritas e a configuração de firewalls |
| **Engenharia reversa** | Desmontar ou descompilar um programa para entender sua lógica | Malware novo: o perito converte o binário para linguagem de máquina e, se possível, para alto nível, e descobre como ele se espalha e quem pode tê-lo criado |
| **Crimes eletrônicos** | Investigar fraudes, invasões, phishing e disseminação de malware | Transações fraudulentas num banco: a trilha digital mostra credenciais obtidas por phishing e comunicação com servidores de controle dos criminosos |

> **Nota do resumo:** a análise de malware tem duas abordagens. Na **estática**, o código é examinado sem ser executado, e é aí que entra a engenharia reversa. Na **dinâmica**, o malware roda num ambiente isolado (sandbox) para se observar o que ele faz. O material cita só a dinâmica pelo nome.

### O que são suítes forenses

São pacotes integrados de ferramentas que apoiam todas as etapas do processo num único ambiente:

- **Coleta:** imagens forenses bit a bit de discos, celulares, mídias removíveis e nuvem, com hashes para garantir a cadeia de custódia.
- **Exame:** recuperação de apagados, análise do sistema de arquivos e extração de metadados e de artefatos (rastros deixados pelo sistema e pelos programas, como históricos e caches).
- **Análise:** correlação de dados, linhas do tempo, atividades do usuário e padrões suspeitos.
- **Resultados:** relatórios claros e auditáveis.

A padronização e a automação reduzem erros humanos e aumentam a confiabilidade.

### Quatro suítes conhecidas

| Suíte | Foco | Destaques |
|---|---|---|
| **EnCase Forensic** (OpenText) | Computadores, servidores, mídias e imagens de disco. Uma das mais tradicionais, usada por polícias e pela perícia oficial | Aquisição bit a bit com hash (MD5, SHA-1/SHA-256). Arquitetura modular: aquisição → processamento (indexa arquivos, metadados, registros, apagados e espaço não alocado) → análise (navegação, arquivos acessados, programas executados, e-mails; filtros, palavras-chave, expressões regulares e scripts) → relatórios. É considerada padrão de referência |
| **FTK Imager** (Exterro, parte do ecossistema FTK) | Aquisição e visualização, nas fases iniciais | Captura discos, pendrives, cartões, partições e a RAM de sistemas ligados. Copia todos os setores, inclusive não alocados, e calcula hashes. Permite navegar pelos arquivos para uma triagem rápida. Formatos RAW (dd), E01 e AFF. Não é uma suíte completa de análise: é o elo entre a coleta e as etapas seguintes |
| **Oxygen Forensics Suite** | Celulares e nuvem (Android e iOS) | Mensagens, chamadas, contatos, localização, fotos e dados de aplicativos de mensagem e redes sociais. Extração lógica, física e por backup. Análise de vínculos, linhas do tempo, geolocalização e contas sincronizadas na nuvem |
| **ProDiscover Forensic** | Computadores, inclusive coleta remota pela rede | Arquivos ativos, apagados e áreas não alocadas; metadados, registros, histórico de navegação e arquivos ocultos. Detecta ocultação simples (arquivos comprimidos, esteganografia simples). Muito usado em cursos pela abordagem didática |

O material lembra que existem muitas outras ferramentas. O [Modelo de Laudo Técnico](Modelo%20de%20Laudo%20T%C3%A9cnico.pdf), por exemplo, usa o FTK Imager para gerar a imagem `.E01` e o Autopsy (uma ferramenta gratuita de análise de discos) para a análise.

### Caso prático: o FTK Imager na coleta

Uma empresa suspeita de vazamento depois da saída repentina de um funcionário. Antes de olhar o conteúdo do computador dele, os peritos usam o FTK Imager para criar uma imagem forense do disco. O original fica guardado como evidência, e a cópia é usada nas análises, inclusive em outras ferramentas.

A curiosidade da unidade: um arquivo pode "denunciar" a própria alteração mesmo parecendo idêntico. Os metadados (data de criação, último acesso, permissões) e o hash mudam com qualquer modificação, até com uma simples abertura indevida. Assim o perito detecta manipulação ou quebra da cadeia de custódia.

### Questões reflexivas da unidade

- **O papel da forense diante de provas fáceis de copiar e alterar:** garantir integridade, autenticidade e rastreabilidade, preservando o original, trabalhando em cópias forenses e registrando a cadeia de custódia. Sem esse rigor, as provas podem ser invalidadas, mal interpretadas ou violar direitos, levando a decisões injustas.
- **Como a IA ajuda com grandes volumes:** automatizando a classificação de arquivos, a detecção de padrões e anomalias e a correlação entre fontes. Mas modelos têm vieses e erram, então os resultados precisam ser analisados criticamente por especialistas, com transparência e explicabilidade. A IA é apoio, não substituta do julgamento do perito.

### Para fixar

<details>
<summary>1. O FTK Imager é uma suíte completa de análise?</summary>

Não. Ele é usado principalmente na aquisição (imagens forenses e captura de RAM) e na visualização para triagem rápida. A análise aprofundada costuma ser feita em outra ferramenta, a partir da imagem que ele gera.
</details>

<details>
<summary>2. Qual suíte do material é voltada a celulares Android e iOS?</summary>

O Oxygen Forensics Suite, que extrai mensagens, chamadas, localização e dados de aplicativos, inclusive de backups e contas na nuvem.
</details>

<details>
<summary>3. Uma empresa quer saber se as políticas de acesso estão sendo cumpridas, olhando os logs. Que modalidade de perícia é essa?</summary>

Auditoria digital: análise de registros e logs para verificar conformidade com políticas, normas e boas práticas, e detectar anomalias.
</details>

<details>
<summary>4. Como um arquivo pode "denunciar" que foi alterado?</summary>

Pelos metadados (datas de criação e acesso, permissões) e pelo hash, que mudam com qualquer modificação, até uma simples abertura.
</details>

---

## Unidade 4: a IA na investigação forense

**Fonte:** [PDF da Unidade 4](4-A%20intelig%C3%AAncia%20artificial%20empregada%20na%20investiga%C3%A7%C3%A3o%20forense.pdf), 12 páginas. O que é IA (p. 2), detecção de padrões (p. 3), cinco passos e aplicações (pp. 4–5), cenário fictício (pp. 6–8) e formas de ajudar na análise (pp. 8–10).

### A sinergia entre as áreas

A IA tenta reproduzir a inteligência humana: processar informações, aprender com a experiência e resolver tarefas complexas. Na programação tradicional, a máquina segue instruções fixas. Na IA, algoritmos e modelos matemáticos analisam grandes volumes de dados, acham padrões e generalizam. O machine learning é o subcampo que faz o desempenho melhorar com o tempo. O desenvolvimento da IA traz desafios éticos e de segurança, que pedem uso responsável e regras claras.

### Duas formas de detectar padrões em dados forenses

| Abordagem | Como funciona | Exemplo do material |
|---|---|---|
| **Machine learning** | Treinado com dados de evidências, aprende a reconhecer padrões que indicam crime | Detectar e-mails de phishing por frases típicas, links maliciosos e técnicas de engenharia social |
| **Mineração de dados** | Encontra padrões em grandes volumes, mesmo os que não são óbvios para humanos | Detectar ataque pelo tráfego de rede anormal: aumento repentino ou protocolo e porta incomuns |

A escolha do algoritmo depende do tipo de dados, do tamanho do conjunto e do objetivo da análise.

### Os cinco passos para aplicar IA

1. **Coletar os dados**, que devem representar o tipo de dado que o algoritmo vai analisar.
2. **Preparar os dados:** limpeza, remoção de valores ausentes e normalização.
3. **Escolher o algoritmo**, conforme os dados e os objetivos.
4. **Treinar** (no caso do machine learning), com evidências reais ou dados simulados.
5. **Testar** num conjunto de teste, para avaliar o desempenho.

O material cita três aplicações: detecção de intrusão, análise de logs de sistema e de rede, e recuperação de dados perdidos ou corrompidos.

### Cenário fictício: dados bancários comprometidos

Uma corporação financeira teve dados bancários confidenciais vazados, e os especialistas seguem os cinco passos:

1. **Coleta:** logs do servidor com IPs de acesso, quantidade de acessos simultâneos, portas usadas, usuário comprometido, histórico de acessos desse usuário, atividades realizadas e a função dele no servidor.
2. **Preparação:** limpeza dos logs, remoção de ausentes e normalização.
3. **Escolha:** um algoritmo de machine learning capaz de lidar com dados multidimensionais.
4. **Treino:** com evidências reais de violações anteriores, para aprender padrões de comportamento malicioso.
5. **Teste:** nos dados do incidente atual, avaliando se o modelo detecta atividades suspeitas e correlaciona eventos.

Os resultados direcionam a investigação, as medidas corretivas e o reforço das defesas.

> **Nota do resumo:** o notebook [AlgoritmoSupervisionadoClassificacao.ipynb](C%C3%B3digos/AlgoritmoSupervisionadoClassificacao.ipynb) faz algo parecido em pequena escala. Ele treina uma regressão logística com eventos de login sintéticos (falhas nas últimas 24h, horário, país novo, IP externo, VPN, dispositivo novo, distância) e devolve a probabilidade de um login novo ser suspeito.

### Onde a IA mais ajuda: na análise

A IA é usada sobretudo na etapa de análise do processo forense, para extrair conclusões dos dados e ajudar a entender as evidências. O material cita seis formas:

| Técnica | O que faz na perícia |
|---|---|
| **Detecção de anomalias** | Aponta comportamentos incomuns em grandes volumes, destacando áreas de interesse |
| **Processamento de linguagem natural (PLN)** | Analisa e-mails e mensagens: sentimentos, entidades citadas e temas |
| **Clusterização** (agrupamento) | Organiza os dados em grupos por similaridade, revelando padrões que escapam à análise manual |
| **Reconhecimento de padrões** | Identifica sequências de eventos, ajudando a reconstruir a cronologia do incidente |
| **Classificação de documentos** | Categoriza documentos pelo conteúdo, priorizando o que é relevante |
| **Processamento de imagens e vídeos** | Visão computacional para identificar objetos, pessoas ou padrões em evidências multimídia |

Tudo isso precisa ser usado com ética e transparência, para garantir a validade e a integridade das conclusões do laudo.

### Para fixar

<details>
<summary>1. Quais são os cinco passos para aplicar IA a dados forenses?</summary>

Coletar os dados, prepará-los (limpeza, ausentes, normalização), escolher o algoritmo, treinar e testar.
</details>

<details>
<summary>2. Em qual etapa do processo forense a IA costuma ser mais útil?</summary>

Na análise, onde é preciso achar padrões, anomalias e correlações em grandes volumes de dados já coletados e examinados.
</details>

<details>
<summary>3. Que técnica você usaria para ler milhares de e-mails apreendidos em busca de pessoas e assuntos citados?</summary>

Processamento de linguagem natural (PLN), que identifica entidades mencionadas, temas e sentimentos em comunicações.
</details>

---

## Unidade 5: árvore de decisão, sistemas especialistas, lógica fuzzy e tipos de perícia

**Fonte:** [PDF da Unidade 5](5-Aux%C3%ADlio%20da%20IA%20nas%20etapas%20da%20computa%C3%A7%C3%A3o%20forense%20%E2%80%93%20parte%201.pdf), 27 páginas. Árvore de decisão (pp. 3–6), sistema especialista (pp. 7–12), lógica fuzzy (pp. 13–16), perícias no meio digital (pp. 17–20), Forensic Lab (pp. 21–23), o uso de IA pelo FBI (p. 24) e questões reflexivas (pp. 24–25).

### Árvore de decisão

Uma regressão linear é uma fórmula. Uma árvore de decisão, não: é uma estrutura hierárquica de regras de decisão aplicadas em sequência.

- **Nós:** cada um faz uma pergunta sobre uma característica, como "o valor de X é maior que 5?".
- **Ramificações:** ligam os nós e representam as respostas possíveis.
- **Folhas:** os nós finais, com a decisão ou a classe.

Tecnicamente, cada nó interno compara uma variável com um limiar e divide os dados em subconjuntos cada vez mais homogêneos, até chegar às folhas. O exemplo da unidade (p. 6) seleciona transações:

```mermaid
flowchart TD
    T{Tipo da transação?} -->|Crédito| N1[Não]
    T -->|Débito| H{Horário?}
    H -->|antes das 20h| N2[Não]
    H -->|depois das 20h| V{Valor?}
    V -->|"menor que R$ 10.000"| N3[Não]
    V -->|"maior que R$ 10.000"| S[Sim]
```

Os losangos são os nós com perguntas, e os retângulos são as folhas. Siga as setas do topo até uma folha: "Sim" são as transações que passam por todas as condições do caminho, ou seja, débitos feitos depois das 20h e acima de R$ 10.000. O PDF anexa o notebook `ExemploSistemaEspecialistaEFuzzyAula5.ipynb`, que não está nesta pasta.

### Sistema especialista

É um sistema que simula o raciocínio de um especialista humano num domínio, como medicina, direito, finanças ou computação forense. Ele avalia situações e emite recomendações com base em conhecimento estruturado, e é usado para apoio à decisão, treinamento, simulação e padronização de procedimentos.

Sua marca é a separação entre conhecimento e processamento: o conhecimento fica explícito em regras e fatos, e um mecanismo à parte raciocina sobre ele. Isso facilita atualizar, expandir e auditar o sistema.

| Componente | Papel |
|---|---|
| **Base de conhecimento** | O "cérebro conceitual": regras SE–ENTÃO (ex.: SE a temperatura é alta E a pressão é baixa, ENTÃO o risco é elevado) e fatos sobre o problema |
| **Entrada de dados** | Dados de formulários, sensores, sistemas externos ou do usuário |
| **Motor de inferência** | O raciocínio lógico: aplica as regras aos fatos para chegar a conclusões |
| **Mecanismo de raciocínio** | Avalia alternativas, justifica e explica as decisões. Pode incluir lógica fuzzy, probabilidade ou machine learning |
| **Interface do usuário** | Recebe perguntas e apresenta respostas e recomendações |

O caminho de um caso pelo sistema, como a unidade descreve no funcionamento geral (p. 12):

```mermaid
flowchart LR
    U[Usuário] -->|dados do caso| I[Interface do usuário]
    I -->|fatos| M[Motor de inferência]
    B["Base de conhecimento<br/>regras SE–ENTÃO e fatos"] --> M
    M --> R["Mecanismo de raciocínio<br/>justifica e explica"]
    R -->|conclusões| I
    I -->|recomendações| U
```

O usuário entra com os dados pela interface, que os entrega ao motor como fatos. O motor cruza esses fatos com as regras da base de conhecimento, e o mecanismo de raciocínio devolve as conclusões já justificadas, que a interface mostra ao usuário.

O motor de inferência trabalha de duas formas:

| Estratégia | Ponto de partida | Pergunta que guia |
|---|---|---|
| **Encadeamento para frente** | Os fatos disponíveis. Cada regra ativada gera fatos novos, que ativam outras regras | "Com base no que eu sei agora, o que posso concluir?" |
| **Encadeamento para trás** | Uma hipótese ou objetivo. O sistema procura regras que a sustentem e pede dados ao usuário quando falta algo | "O que precisa ser verdadeiro para essa conclusão valer?" |

O computador não "pensa": ele executa um conhecimento que especialistas humanos formalizaram. Sistemas especialistas são a base para entender a lógica fuzzy, os sistemas híbridos e a IA explicável (XAI).

> **Nota do resumo:** um exemplo hipotético de regra forense: "SE houve mais de 5 falhas de login E o acesso veio de um país novo E passou por VPN, ENTÃO classificar o evento como suspeito e priorizar a análise". Num encadeamento para trás, o sistema partiria da hipótese "o evento é suspeito" e pediria ao perito os dados que faltam para confirmá-la.

### Lógica fuzzy

A lógica clássica só aceita verdadeiro ou falso (1 ou 0). A lógica fuzzy, ou nebulosa, aceita graus de verdade entre 0 e 1, associados a termos como baixo, médio e alto. Isso aproxima o sistema do raciocínio humano em situações sem fronteiras rígidas.

O funcionamento tem cinco passos:

1. **Fuzzificação:** cada entrada numérica recebe um **grau de pertinência** a cada conjunto (baixo, médio, alto). Esses são os conjuntos antecedentes.
2. **Aplicação das regras:** regras SE–ENTÃO definidas por especialistas, com os conjuntos fuzzy nas condições.
3. **Inferência fuzzy:** cada regra é ativada em maior ou menor grau, e os resultados são combinados com operadores como mínimo, máximo ou produto. Daí saem os conjuntos consequentes.
4. **Defuzzificação:** o resultado fuzzy vira um número claro. O método mais comum é o centro de gravidade.
5. **Resultado:** um valor nítido ou uma ação concreta.

A unidade destaca três vantagens: a lógica fuzzy lida com incerteza e subjetividade, mantém as decisões explicáveis e não depende de grandes volumes de dados. A qualidade dela vem das regras e das funções de pertinência criadas pelos especialistas. Ela pode ser combinada com redes neurais e algoritmos genéticos em sistemas híbridos.

> **Nota do resumo:** um exemplo com números hipotéticos. Com 7 tentativas de login falhas, a fuzzificação poderia dizer que esse valor é "médio" com grau 0,4 e "alto" com grau 0,6, em vez de escolher um só. A regra "SE tentativas é alto ENTÃO risco é alto" seria ativada com força 0,6, e a regra "SE tentativas é médio ENTÃO risco é médio", com força 0,4. A defuzzificação combinaria as duas num único número de risco, algo como 72 numa escala de 0 a 100 (o valor exato depende das funções de pertinência escolhidas).

Quando a lógica fuzzy entra num sistema especialista, as regras passam a usar termos como baixo, médio e alto, com funções de pertinência. O sistema deixa de tomar decisões abruptas e passa a avaliar níveis intermediários, sem perder a explicabilidade, porque as regras continuam legíveis. Isso é útil em diagnóstico, avaliação de risco e forense, onde a informação raramente é precisa.

### Perícias forenses no meio digital

Os itens passíveis de perícia vão muito além do computador: celulares, e-mails, perfis em redes sociais, histórico de navegação, mensagens, nuvem, servidores, aplicações web, logs, imagens, vídeos e metadados. Cada tipo pede um cuidado:

- Dispositivos físicos pedem bloqueadores de escrita (equipamentos que impedem qualquer gravação na mídia durante a cópia) e imagens forenses.
- Evidências on-line são voláteis: podem ser apagadas a qualquer momento, e o tempo é crítico.
- A evidência costuma estar espalhada: uma única ação deixa rastros no dispositivo, no servidor, em caches, logs e backups.

**A internet como fonte de evidências:**

1. Delimitar o escopo: quais sites, perfis, domínios, fóruns ou serviços interessam.
2. Coletar: capturas de tela, download de páginas, ferramentas de arquivamento e registro de URLs, datas e horários.
3. Analisar: código-fonte, scripts, redirecionamentos, certificados digitais e logs de acesso (IPs, horários, tentativas de ocultar identidade).
4. Correlacionar dados abertos (**OSINT**, inteligência de fontes abertas): comentários, curtidas, seguidores e conexões podem revelar relações e autoria. Sempre confirmar em várias fontes.

**Nuvem:** os dados ficam com o provedor, não com o usuário.

- Identificar o serviço (armazenamento, e-mail, colaboração) e entender suas políticas de retenção, versionamento e logs.
- O acesso costuma depender de credenciais obtidas por ordem judicial ou da cooperação do provedor.
- A coleta inclui downloads controlados, exportação de históricos, versões anteriores de arquivos e logs de acesso.
- Os metadados (criação, modificação, compartilhamento) servem para montar linhas do tempo.

**Imagens e vídeos falsos (deepfakes):**

1. **Origem:** quando e onde foi a primeira publicação. A busca reversa de imagens acha versões anteriores.
2. **Conteúdo:** inconsistências de iluminação, sombras, proporções, reflexos e compressão.
3. **Metadados:** dispositivo, data, local e histórico de edição. Como metadados podem ser removidos ou alterados, eles nunca bastam sozinhos.
4. **Contexto de disseminação:** quem compartilhou, em quais grupos, com que narrativa e objetivo. Às vezes o valor de prova está no impacto e na intenção, e não na falsificação em si.

**Crimes em serviços on-line e redes sociais:** fraudes, golpes, estelionato, crimes contra a honra, assédio, stalking, vazamento de dados, engenharia social e desinformação. O maior desafio é a autoria, por causa de perfis falsos e VPNs. O perito correlaciona registros de login, IPs, padrões de linguagem, horários e vínculos entre contas. Em crimes financeiros, rastreia transações, carteiras digitais e intermediários. A preservação precisa ser rápida, porque contas e conteúdos somem.

### Exercício: Forensic Lab, case #404

É um jogo em que o aluno faz o papel de perito num caso de invasão e fraude, com uma barra de "integridade" do caso. O PDF traz só a descrição das fases e a resposta comentada:

| Fase | O que treina |
|---|---|
| 1 e 2: identificação e preservação | A **ordem de volatilidade** da RFC 3227, publicada pela IETF (o órgão que define os padrões técnicos da internet). Desligar o computador antes de coletar a RAM perde chaves de criptografia e processos ativos, e o jogo reduz a integridade |
| 3: análise técnica | Uso de visualizadores de metadados EXIF (os dados que a câmera grava na foto, como modelo, data e local) e de analisadores de logs. O desafio é perceber que uma imagem foi editada no Adobe Photoshop, o que pode desqualificar a prova ou indicar autoria |
| 4: correlação e relatório | Montar uma linha do tempo clara para o juiz, coerente com os achados das fases anteriores |

A lição do jogo: perícia digital não é "hackear", é um processo técnico e juridicamente rigoroso, em que cada erro fragiliza a prova.

> **Nota do resumo:** a RFC 3227 manda coletar primeiro o que some mais rápido. A ordem é: registradores e cache → tabelas de rede, processos e memória RAM → sistemas de arquivos temporários → disco → logs remotos e dados de monitoramento → configuração física e topologia da rede → mídias de arquivo (backups).

A unidade também conta que o FBI usa IA e machine learning para triar grandes volumes de evidências (discos, imagens, celulares), priorizando os arquivos relevantes. A interpretação final continua com o perito humano.

### Questões reflexivas da unidade

- **Integrar árvore, sistema especialista e fuzzy:** a árvore dá clareza estrutural, o sistema especialista registra regras explícitas e a fuzzy trata graus de evidência. Os cuidados: validar as regras com especialistas, documentar critérios, testar em vários cenários, não depender cegamente da automação e deixar a decisão final com uma pessoa.
- **Automação sem perder autonomia e imparcialidade:** a IA serve para triagem, padrões e priorização, como ferramenta de apoio e não como autoridade. O equilíbrio vem da validação humana, da auditoria dos modelos, da documentação do método e do conhecimento das limitações. O perito deve questionar o resultado do sistema e saber justificá-lo em juízo.

### Para fixar

<details>
<summary>1. Qual a diferença entre encadeamento para frente e para trás?</summary>

Para frente parte dos fatos e vai aplicando regras até chegar a conclusões ("o que posso concluir com o que sei?"). Para trás parte de uma hipótese e busca as regras e os dados que a confirmem ("o que precisa ser verdade para isso valer?").
</details>

<details>
<summary>2. Quais são as etapas da lógica fuzzy, na ordem?</summary>

Fuzzificação (graus de pertinência), aplicação das regras SE–ENTÃO, inferência fuzzy (combinação com mínimo, máximo ou produto), defuzzificação (ex.: centro de gravidade) e resultado nítido.
</details>

<details>
<summary>3. Por que a lógica fuzzy é atraente quando há poucos dados?</summary>

Porque ela não aprende com dados: o desempenho depende das regras e das funções de pertinência definidas por especialistas. Já muitos modelos de machine learning exigem grandes volumes para treinar.
</details>

<details>
<summary>4. Por que uma postagem em rede social é uma evidência difícil de preservar?</summary>

Porque é volátil (pode ser apagada ou alterada em segundos) e deixa rastros em vários lugares. A coleta precisa ser rápida e documentada, com capturas, URLs, datas e horários.
</details>

<details>
<summary>5. No Forensic Lab, por que desligar o computador logo de cara é punido?</summary>

Porque viola a ordem de volatilidade: a RAM se perde ao desligar, levando chaves de criptografia e processos ativos. Num equipamento ligado, a RAM é coletada antes.
</details>

---

## Unidade 6: visão computacional e dispositivos móveis

**Fonte:** [PDF da Unidade 6](6-Aux%C3%ADlio%20da%20IA%20nas%20etapas%20da%20Computa%C3%A7%C3%A3o%20Forense%20%E2%80%93%20parte%202.pdf), 24 páginas. História (p. 4), dados de treinamento (pp. 5–8), convolução (pp. 9–11), pooling e flattening (pp. 12–13), camada densa e backpropagation (pp. 14–16), dispositivos móveis (pp. 17–20), YOLO (p. 20) e questões reflexivas (pp. 21–23).

### Um pouco de história

- **Anos 1960:** primeiros estudos sobre como extrair informação de imagens. Em 1966, Marvin Minsky propôs no MIT fazer um computador reconhecer objetos, e o experimento revelou como o problema era difícil.
- **David Marr**, no livro *Vision*, descreveu a visão como um processo hierárquico, das bordas às representações tridimensionais.
- **Gonzalez e Woods** consolidaram o processamento digital de imagens: filtragem, segmentação e realce.
- **Anos 2010:** o aprendizado profundo e as **redes neurais convolucionais (CNNs)** superaram as abordagens clássicas. LeNet e AlexNet marcaram a virada.

A inspiração é a visão humana: a retina capta o estímulo e o córtex visual interpreta formas, contornos e relações espaciais, mesmo com objetos parcialmente ocultos ou mal iluminados.

### Os dados de treinamento

- O conjunto de imagens deve ser numeroso, diverso e representativo, com o mesmo objeto em posições, cores, iluminações, ângulos e contextos diferentes.
- **ImageNet:** milhares de categorias. Só a classe "gato" tem mais de 1.800 imagens (p. 5).
- **MNIST:** dezenas de milhares de dígitos manuscritos, em estilos diferentes, todos com 28 × 28 pixels (p. 8).
- Datasets pobres causam overfitting (o modelo decora o treino e erra em dados novos), baixa generalização e erros recorrentes.
- Com poucas imagens, usa-se **data augmentation** (aumento de dados): rotação, espelhamento, inclinação, zoom, deslocamento e pequenas distorções geram novas amostras.
- As imagens precisam ter tamanho padronizado. Cada imagem é uma matriz de pixels, com um valor por pixel em tons de cinza ou três (R, G e B) em imagens coloridas.

### Como funciona uma CNN

```mermaid
flowchart LR
    IMG["Imagem<br/>matriz de pixels"] --> CONV["Convolução<br/>e ativação"]
    CONV --> POOL[Pooling]
    POOL -->|repete em várias camadas| CONV
    POOL --> FLAT[Flattening]
    FLAT --> DENSA["Camadas densas<br/>dropout no treino"]
    DENSA --> CLASSE[Classe prevista]
    CLASSE -.->|backpropagation ajusta os pesos| CONV
```

A imagem entra pela esquerda e passa várias vezes pelo par convolução e pooling, e a cada volta as características ficam mais abstratas: bordas, depois partes, depois o objeto inteiro. Depois disso ela é achatada num vetor e classificada pelas camadas densas. A seta pontilhada é o treino: o erro da previsão volta pela rede e ajusta os pesos.

- **Convolução:** um **filtro** (ou kernel), pequena matriz de números, desliza pela imagem. Em cada posição, combina os pixels com os valores do filtro (a operação I * K) e gera um **feature map** (mapa de características), que realça bordas, contornos e variações de intensidade. O passo do deslocamento se chama stride. O mesmo filtro detecta a característica em qualquer posição da imagem, e camadas sucessivas extraem características cada vez mais abstratas.
- **Pooling:** reduz a dimensão dos feature maps, deixando o modelo mais leve e menos sensível a pequenas variações.
- **Padding:** preserva o tamanho da imagem e evita perder informação nas bordas.
- **Funções de ativação:** introduzem não linearidade, para a rede aprender padrões complexos.
- **Flattening:** converte as matrizes num vetor coluna de N elementos, porque as camadas densas só aceitam entradas lineares. É o elo entre extrair características e decidir.
- **Camada densa:** cada neurônio recebe o vetor inteiro e combina as características para chegar à classe. O **dropout** desliga neurônios ao acaso durante o treino, reduzindo o overfitting.
- **Backpropagation:** no forward pass, os dados atravessam a rede até a saída. No backward pass, o erro calculado pela função de perda volta pelas camadas (regra da cadeia) e os pesos são ajustados. Otimizadores como gradient descent, momentum e Adam aceleram e estabilizam o treino.

Configurar camadas, filtros e parâmetros é o grande desafio: exige teoria e muita experimentação.

> **Nota do resumo:** uma convolução feita à mão. O filtro de borda vertical `[[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]]` aplicado sobre uma região com fundo escuro à esquerda e claro à direita, `[[0, 0, 9], [0, 0, 9], [0, 0, 9]]`, dá (−1·0 + 0·0 + 1·9) × 3 linhas = **27**: resposta forte, há uma borda ali. Sobre uma região uniforme, como `[[5, 5, 5], [5, 5, 5], [5, 5, 5]]`, dá (−1·5 + 0·5 + 1·5) × 3 = **0**. O feature map é o conjunto desses valores em todas as posições.

### Detecção de objetos com YOLO

O **YOLO** (*you only look once*) é um modelo de detecção de objetos baseado em CNN. Ele identifica e localiza os objetos numa única passagem pela imagem, tratando a detecção como um problema de regressão. Por isso é muito rápido e é usado em tempo real: carros autônomos, drones e vigilância.

O PDF anexa os notebooks `DetectorDeObjetosComYOLO.ipynb` e `Exemplo_Visao_Computacional_Deteccao_de_Bordas_V2.ipynb`, que não estão nesta pasta.

### Forense em dispositivos móveis e portáteis

Smartphones, tablets, notebooks e smartwatches concentram dados pessoais, profissionais e sensíveis. A unidade descreve as etapas:

1. **Planejamento:** entender o contexto, os objetivos e o escopo legal (mandado judicial, autorização do dono). Definir o que é relevante (mensagens, chamadas, localização, mídia, aplicativos, navegação, metadados) e evitar coleta excessiva, que viola direitos.
2. **Identificação e preservação:** os dados são muito voláteis. Desbloquear, conectar à internet ou desligar errado pode alterá-los. Isole o aparelho com modo avião ou **bolsa de Faraday** (um invólucro que bloqueia sinais de rede) e registre o estado inicial: modelo, fabricante, número de série, sistema, bateria, data e hora, condições físicas e o que aparecia na tela.
3. **Cadeia de custódia:** quem acessou, quando, por quê e em que condições, do primeiro contato ao laudo. Em celulares ela pesa ainda mais, porque a defesa questiona a integridade com facilidade.
4. **Aquisição:**

   | Tipo | O que obtém | Limitação |
   |---|---|---|
   | **Lógica** | O que as interfaces do sistema expõem: contatos, mensagens, chamadas, alguns arquivos de apps | Não alcança dados apagados |
   | **Física** | Cópia bit a bit da memória, inclusive dados apagados | Complexa; muitas vezes impedida por criptografia, bloqueios de hardware e atualizações |
   | **Por backup** | Dados dos backups do aparelho | Usada em casos específicos |

   Em todos os casos, gerar hashes é indispensável para provar a integridade.
5. **Análise:** sistemática e orientada por hipóteses. Numa fraude, buscar comunicação entre envolvidos, apps suspeitos e transferências de arquivos. Em violência ou ameaça, mensagens, áudios, imagens e localização. Em empresas, vazamento, uso indevido de apps e acesso não autorizado.
6. **Interpretação contextual:** a localização pode vir de GPS, Wi-Fi ou torres de celular, cada um com precisão diferente. Mensagens podem ter sido apagadas, editadas ou sincronizadas com a nuvem.
7. **Dados apagados e artefatos residuais:** fragmentos podem ser recuperados, mas nem sempre dá para saber quando ou como foram criados ou excluídos. Cuidado com conclusões.
8. **Documentação e laudo:** metodologia, ferramentas, preservação, aquisição e resultados, explicando as limitações (dados inacessíveis por criptografia, falhas de aquisição).
9. **Atualização constante:** sistemas, aparelhos e apps mudam rápido e tornam técnicas obsoletas.

### Questões reflexivas da unidade

- **Quem responde pelo erro de um sistema de visão?** Em geral, as pessoas que projetaram o modelo, escolheram os dados e decidiram aplicá-lo. Os erros vêm de dados enviesados, de limites do modelo ou de uso inadequado. Por isso: transparência, validação rigorosa e supervisão humana.
- **Riscos de decidir só pela classificação automática:** erros de classificação, vieses de treino e interpretação inadequada, com consequências graves em medicina ou segurança, como um diagnóstico errado ou a identificação equivocada de uma pessoa. O sistema deve apoiar a análise humana, não substituí-la.
- **Qualidade dos dados:** dados incompletos, enviesados ou pouco representativos ensinam padrões errados. A seleção cuidadosa, a diversidade das imagens e a validação é que fazem o modelo acertar em situações reais e tratar os casos de forma justa.

### Para fixar

<details>
<summary>1. Para que serve o flattening?</summary>

Para converter os feature maps (matrizes) num único vetor, porque as camadas densas, que fazem a classificação, só trabalham com entradas lineares.
</details>

<details>
<summary>2. Você tem poucas imagens para treinar uma CNN. O que fazer?</summary>

Data augmentation: gerar novas amostras a partir das originais com rotação, espelhamento, zoom, deslocamento e pequenas distorções.
</details>

<details>
<summary>3. Qual a diferença entre aquisição lógica e física num celular?</summary>

A lógica extrai o que o sistema operacional expõe (contatos, mensagens, chamadas). A física faz uma cópia bit a bit da memória e alcança até dados apagados, mas é mais difícil por causa da criptografia e dos bloqueios.
</details>

<details>
<summary>4. Para que serve a bolsa de Faraday?</summary>

Para isolar o aparelho de redes externas (celular, Wi-Fi). Assim ele não recebe dados novos nem pode ser apagado remotamente, o que alteraria a evidência.
</details>

<details>
<summary>5. O que o pooling faz numa CNN?</summary>

Reduz a dimensão dos feature maps, deixando o modelo mais leve e menos sensível a pequenas variações locais na imagem.
</details>

---

## Unidade 7: machine learning, mineração de processos, laudo e antiforense

**Fonte:** [PDF da Unidade 7](7-Aux%C3%ADlio%20da%20IA%20nas%20etapas%20da%20Computa%C3%A7%C3%A3o%20Forense%20%E2%80%93%20parte%203.pdf), 47 páginas. Machine learning e abordagens (pp. 2–8), algoritmos e deep learning (pp. 8–14), tabela comparativa (pp. 15–16), métricas (pp. 16–20), mineração de processos (pp. 21–27), laudo e diligência (pp. 28–33), quesitos e erros comuns (pp. 34–36), antiforense (pp. 36–41), notebooks (p. 42) e questões reflexivas (pp. 42–44).

### Machine learning

É a área da IA que cria algoritmos capazes de identificar padrões nos dados e, com isso, fazer previsões ou tomar decisões sem que cada passo seja programado. Os modelos se ajustam à medida que recebem dados novos.

| Quando | Marco |
|---|---|
| 1950 | Alan Turing questiona se máquinas podem aprender |
| 1959 | Arthur Samuel cria o termo *machine learning* e um programa de damas que melhora com a experiência |
| 1960–1970 | Métodos estatísticos, com foco em reconhecimento de padrões |
| 1980–1990 | Redes neurais e o algoritmo de retropropagação (Rumelhart, Hinton e Williams, 1986) |
| Século XXI | Explosão de dados digitais: recomendação, visão, voz, fraudes |
| Hoje | Assistentes virtuais, reconhecimento de voz, veículos autônomos |

O material separa **algoritmo** de **modelo**. O algoritmo é o conjunto de métodos matemáticos usados para aprender. O modelo é o conhecimento que resulta do treinamento, capaz de fazer previsões. Antes do treino só existe o mecanismo; depois, há um sistema que generaliza.

As capacidades citadas são descobrir padrões automaticamente, prever resultados, gerar informação para decisões e processar milhões de registros com eficiência.

Há quatro abordagens de aprendizado:

| Abordagem | Como aprende | Exemplos |
|---|---|---|
| **Supervisionado** | Com dados rotulados (a resposta certa já é conhecida) | Filtro de spam, classificador de imagens |
| **Não supervisionado** | Com dados sem rótulo, buscando grupos, correlações e anomalias | Recomendação, detecção de fraudes |
| **Semissupervisionado** | Com poucos dados rotulados e muitos sem rótulo | Quando rotular é caro |
| **Por reforço** | Um agente interage com um ambiente e recebe recompensas e punições | Robótica, jogos, planejamento sequencial |

### Principais algoritmos

A tabela junta, para cada algoritmo, a descrição do texto e as colunas da tabela comparativa do PDF:

| Algoritmo | Tipo | Como funciona | Exemplo do material | Limitação |
|---|---|---|---|---|
| **Regressão linear** | Regressão | Ajusta uma reta (ou plano) que minimiza o erro, por mínimos quadrados | Preço de imóveis | Só modela relações lineares; sensível a outliers |
| **Regressão logística** | Classificação binária | Aplica a função sigmoide a uma combinação linear e devolve uma probabilidade entre 0 e 1 | Churn, detecção de fraude | Supõe relação linear com o log das chances (log-odds) |
| **KNN** | Classificação | Olha os K vizinhos mais próximos e atribui a classe predominante. Não há treino de fato | Spam ou não spam | Lento com muitos dados; sensível à escala |
| **Naive Bayes** | Classificação | Teorema de Bayes, supondo variáveis independentes | PLN, análise de sentimentos | A suposição de independência nem sempre vale |
| **Árvore de decisão** | Classificação e regressão | Perguntas em sequência, com divisões medidas por Gini ou entropia | Risco de crédito, apoio à decisão | Overfitting se crescer demais |
| **Random Forest** | Ensemble | Muitas árvores treinadas com amostras e variáveis aleatórias; o resultado sai por votação ou média | Diagnóstico médico | Menos interpretável; mais custo computacional |
| **SVM** | Classificação e regressão | Hiperplano com margem máxima entre as classes; funções kernel para dados não separáveis | Reconhecimento facial | Escolher o kernel é difícil; caro em bases grandes |
| **K-means** | Clusterização | Agrupa em K clusters, ajustando os centroides até estabilizar | Segmentação de clientes | Precisa definir K; sensível a outliers |
| **DBSCAN** | Clusterização | Agrupa por densidade; pontos isolados viram ruído | Detecção de anomalias, fraudes | Ajustar os parâmetros de densidade é difícil |
| **Perceptron** | Rede neural | Entradas ponderadas e uma função de ativação | Classificação binária simples | Só resolve problemas linearmente separáveis |
| **MLP** | Rede neural | Camadas ocultas treinadas por backpropagation | Dígitos manuscritos | Exige muitos dados e ajuste fino de hiperparâmetros |
| **Deep learning** | Redes profundas | Muitas camadas que extraem atributos automaticamente dos dados brutos | Visão, áudio, texto | Custo computacional alto (GPUs, TPUs) e grandes datasets |

Fonte: Unidade 7, pp. 8–14 (texto de cada algoritmo) e pp. 15–16 (tabela comparativa).

Na tabela comparativa do PDF, a interpretabilidade cai à medida que a complexidade sobe. As regressões e as árvores são muito interpretáveis, e o deep learning, quase nada.

### Métricas de avaliação

Escolher a métrica é tão importante quanto escolher o algoritmo, porque tudo depende do impacto de cada tipo de erro no mundo real. A base de tudo é a **matriz de confusão**:

| | Previsto positivo | Previsto negativo |
|---|---|---|
| **Real positivo** | Verdadeiro positivo (VP) | Falso negativo (FN): o modelo deixou passar |
| **Real negativo** | Falso positivo (FP): alarme falso | Verdadeiro negativo (VN) |

| Métrica | O que mede | Quando priorizar |
|---|---|---|
| **Acurácia** | Proporção total de acertos | Classes equilibradas e erros de custo parecido. Engana em bases desbalanceadas |
| **Precisão** | Dos casos que o modelo chamou de positivos, quantos eram | Quando o **falso positivo** custa caro: bloqueio indevido de cartão, diagnóstico errado de doença grave |
| **Recall (sensibilidade)** | Dos positivos reais, quantos o modelo achou | Quando o **falso negativo** custa caro: fraude, diagnóstico, segurança |
| **F1-score** | Média harmônica de precisão e recall | Bases desbalanceadas; PLN, medicina, fraudes |
| **Curva ROC e AUC** | Taxa de verdadeiros positivos contra a de falsos positivos em vários limiares. AUC perto de 1 é excelente; perto de 0,5 equivale ao acaso | Comparar modelos probabilísticos sem fixar um limiar |
| **Validação cruzada (k-fold)** | Não é métrica, é estratégia: divide os dados em k partes, treina em k − 1 e testa na restante, k vezes | Bases pequenas; reduzir o risco de overfitting |

Fonte: Unidade 7, pp. 16–20.

> **Nota do resumo:** as fórmulas são: acurácia = (VP + VN) ÷ total; precisão = VP ÷ (VP + FP); recall = VP ÷ (VP + FN); F1 = 2 × precisão × recall ÷ (precisão + recall). Para ver por que a acurácia engana, imagine (exemplo hipotético) 1.000 transações, das quais 10 são fraudes, e um modelo que responde "normal" para tudo. Ele acerta as 990 normais, então acurácia = (0 + 990) ÷ 1.000 = 99%. Mas recall = 0 ÷ (0 + 10) = 0: não achou nenhuma fraude. É exatamente a situação da Questão 2 da unidade.

### Mineração de processos

A mineração de processos une computação, gestão de processos e análise de dados para extrair conhecimento de **logs de eventos**: os registros que sistemas como ERP e CRM (sistemas de gestão e de relacionamento com clientes), sistemas hospitalares e bancários gravam a cada ação. Em vez de entrevistas e documentação, ela usa esses dados reais para mostrar como o processo acontece de fato, e não como foi planejado.

Um log de eventos tem, no mínimo, a identificação do caso (número do pedido, do paciente), a atividade executada, a data e a hora, o responsável e outros atributos.

As etapas são:

1. **Coleta** dos logs dos sistemas.
2. **Pré-processamento:** limpar, padronizar e ligar cada evento a um caso e a uma linha do tempo.
3. **Descoberta do processo:** algoritmos geram modelos a partir dos dados, como redes de Petri ou diagramas BPMN (duas notações para desenhar processos).
4. **Análise e avaliação:** tempo de ciclo, frequência das atividades, retrabalho, paralelismo e conformidade com as regras.
5. **Melhoria:** transformar as descobertas em ações práticas.

A mineração se apoia em três pilares, usados em conjunto:

| Pilar | O que faz | Quando usar |
|---|---|---|
| **Descoberta de modelos** | Reconstrói automaticamente o fluxo real: sequências, paralelismos, ciclos e desvios. Revela retrabalhos e atalhos informais | Sem documentação atualizada, ou quando se suspeita que a prática diverge do modelo formal |
| **Verificação de conformidade** (*conformance checking*) | Compara os logs com um modelo de referência (regulatório, contratual, interno) e aponta desvios, omissões, atividades fora de ordem e etapas não autorizadas | Ambientes regulados: protocolos clínicos, prevenção à lavagem de dinheiro, auditorias públicas |
| **Melhoria contínua** | Usa as descobertas para eliminar gargalos, automatizar tarefas e redistribuir recursos, medindo o impacto | Busca de eficiência e redução de custos |

Entre os usos citados estão gargalos na indústria, tempo de atendimento em hospitais, concessão de crédito, desvios operacionais em órgãos públicos, comportamentos anômalos e fraudes, e conformidade regulatória. No exemplo do material, os logs de um pronto-socorro mostram grande espera entre pedir e fazer exames em certos turnos, e pacientes voltando à triagem por exames incompletos. Com isso, a gestão reorganiza escalas e fluxos.

> **Nota do resumo:** o uso forense mais direto é a verificação de conformidade. Imagine, num exemplo hipotético, um processo de pagamento cujo modelo é "solicitar → aprovar → pagar". Se o log mostrar o caso 1027 como "solicitar → pagar → aprovar", com o mesmo usuário fazendo as três etapas fora do expediente, há um desvio que merece investigação. A Questão 1 da unidade ensina a separar as causas: desvios pontuais e aleatórios, espalhados entre pessoas, sugerem falha operacional; desvios frequentes e padronizados sugerem falha estrutural, no desenho do próprio processo.

### Laudo pericial

O laudo é o documento técnico que apresenta análises fundamentadas em evidências e conhecimento especializado. Ele ajuda a esclarecer o caso, identificar responsabilidades e embasar decisões judiciais. Deve ser claro, objetivo e imparcial, com linguagem técnica, mas acessível a juízes, advogados e partes. Cada etapa precisa ser registrada, e o laudo segue normas técnicas e a legislação.

Os tópicos de um laudo, segundo a unidade (pp. 28–31):

1. Identificação do perito (nome, formação, registro).
2. Qualificação do perito (formação, cursos, experiência, especializações).
3. Objeto da perícia (o que foi analisado: local, vestígios, documentos, equipamentos).
4. Metodologia utilizada (métodos, técnicas e procedimentos).
5. Resultados obtidos (dados quantitativos e qualitativos, observações, conclusões parciais).
6. Discussão e análise dos resultados (confronto com hipóteses, princípios científicos e normas).
7. Conclusões (claras, objetivas, fundamentadas, respondendo aos questionamentos).
8. Anexos e documentação complementar.
9. Assinatura e identificação do perito.

> **Nota do resumo:** o modelo da atividade, [Laudo pericial.docx](Laudo%20pericial.docx), segue esses tópicos e liga cada um a uma etapa do processo da Unidade 2. O objeto da perícia descreve a coleta. O método descreve o exame, a análise e a abordagem de IA (por que foi escolhida e como ajudou). Os resultados narram os fatos sem concluir, a discussão reconstrói a cena do crime e as conclusões dizem quem fez o quê e quando, de forma imparcial. Já o [Modelo de Laudo Técnico](Modelo%20de%20Laudo%20T%C3%A9cnico.pdf) é um laudo real anonimizado, sem IA, útil para ver a linguagem usada: imagem `.E01` com hash MD5, formulário de cadeia de custódia, relatório do Autopsy e arquivo de hashes gravado em DVD.

Para Dalla Vecchia (2019), a integridade das provas é um dos princípios centrais da perícia, e cabe ao perito garantir que:

- nenhuma evidência seja alterada ou destruída;
- a cadeia de custódia seja estabelecida e mantida;
- num equipamento em uso, a intervenção seja a mais curta possível;
- informações fora do escopo da investigação não sejam divulgadas;
- nada impeça uma verificação futura, numa auditoria;
- todo o processo seja documentado, para poder ser reproduzido.

**Diligência:** quando o perito precisa de livros, documentos, dados ou dispositivos, ele os solicita por escrito, num termo de diligência, e guarda uma via assinada por quem forneceu. Se os itens não forem entregues, o termo vai para os autos (o conjunto de documentos do processo). Os assistentes técnicos das partes acompanham a diligência. Sempre que possível, perito e assistentes fazem um laudo conjunto. Se discordarem, cada um faz o seu, registrando as divergências.

### Quesitos e imparcialidade

- Os quesitos são escritos, em geral, por advogados sem domínio técnico. O perito responde a cada um com base técnica e linguagem acessível.
- Quesitos contraditórios podem ser estratégia jurídica, e alguns são propositalmente superficiais. Os que não têm relação com o objeto técnico da perícia podem ser indeferidos (recusados) pelo juiz.
- Não pode haver vínculo entre o perito e as partes. Se existir e não for declarado, o laudo perde credibilidade.

### Erros comuns numa perícia

Athayde (2019) lista os erros que mais comprometem uma perícia:

- Periciar um equipamento que é do funcionário, e não da empresa que pediu a perícia.
- Falta de planejamento: chegar sem discos suficientes, sem ferramentas para abrir o equipamento ou sem conhecimento do dispositivo.
- Não perceber que o equipamento tem acesso remoto antes de preservá-lo, o que deixa terceiros alterarem ou destruírem os vestígios.
- Coletar sem experiência, sem preservar direito e até alterando a evidência. É um dos erros mais comuns.
- Documentar mal, sem cadeia de custódia, ou descrever um método que, reproduzido por outro perito, dá resultado diferente.
- Inverter os discos na cópia, gravando o disco vazio sobre os dados reais.
- Não validar o hash, o que torna a evidência inidônea (sem valor como prova) e compromete todo o trabalho.
- Fazer juízo de valor ou tomar uma premissa como verdadeira, excluindo as outras possibilidades.

O perito que erra pode responder pelo art. 342 do Código Penal, na redação da Lei nº 10.268/2001 (p. 36): fazer afirmação falsa, negar ou calar a verdade como testemunha, perito, contador, tradutor ou intérprete. A pena é de reclusão de dois a quatro anos e multa.

### Antiforense

São técnicas criadas para inviabilizar, dificultar, iludir ou impossibilitar a análise forense (Velho, 2016). Dalla Vecchia (2019) as divide em três categorias: destruição, ocultação e proteção.

**Destruição** é impedir que os dados sejam recuperados:

- **Física:** danificar o dispositivo (martelo, furadeira), tornando-o inutilizável.
- **Lógica:** a desmagnetização de discos magnéticos, que inutiliza o disco, ou o **wipe**, que sobrescreve a mídia de propósito sem inutilizá-la.

**Ocultação** é esconder os dados:

- Apagar com "Del": o arquivo some do sistema de arquivos, mas continua fisicamente no disco.
- **Esteganografia:** esconde dados dentro de outro arquivo (imagem BMP, JPG ou PNG; vídeo; áudio), que continua funcionando normalmente. Bons algoritmos não mudam o tamanho do arquivo hospedeiro.
- **Slackering ou HDDS** (*hiding data in slack space*): esconde dados no **slack space**, o espaço que sobra no fim de um bloco de alocação do disco. Esse bloco também se chama cluster, mas não tem relação com a clusterização de machine learning. O arquivo hospedeiro não pode crescer, encolher nem mudar de lugar, senão o dado escondido se perde ou se mistura com outros.
- **ADS** (*alternate data stream*): recurso exclusivo do NTFS (o sistema de arquivos do Windows) que anexa dados a um arquivo sem alterar o tamanho exibido.
- **HPA/DCO** (*host protected area / device configuration overlay*): áreas ocultas do disco, invisíveis ao sistema operacional. O HPA muda só o tamanho aparente do disco e pode ser desabilitado temporariamente sem alterar dados. O DCO também altera funcionalidades do dispositivo, e desabilitá-lo exige o comando `DEVICE_CONFIGURATION_RESET`, que modifica o disco permanentemente.

**Proteção** é tornar os dados ilegíveis, e a criptografia é a técnica mais usada:

| Tipo | Como funciona |
|---|---|
| **Tradicional** | Orientada a caracteres: substitui ou troca letras de posição, com a mesma chave para cifrar e decifrar. É simples o bastante para fazer à mão |
| **De chave única** | Qualquer dado binário, por computador, com uma só chave. Usa cifras de fluxo (bit a bit) ou por blocos. É rápida e cifra arquivos, partições ou mídias inteiras |
| **De chave pública** | Duas chaves, uma privada e uma pública. É mais lenta, mas a chave pública pode ser distribuída livremente |

> **Nota do resumo:** "tradicional" corresponde às cifras clássicas (César, transposição), e "de chave única" é a criptografia **simétrica** (como o AES). Na de chave pública, o material descreve a chave privada cifrando e a pública decifrando: esse é o uso para **assinatura digital**, que prova a autoria. Para **sigilo**, é o contrário: o remetente cifra com a chave pública do destinatário, e só a chave privada dele decifra.

O material lembra que essas técnicas também têm usos legítimos, como manter informações confidenciais.

### Os notebooks da unidade

A unidade anexa um arquivo `Códigos.zip` (p. 42). Os três notebooks da pasta [Códigos/](C%C3%B3digos/) cobrem três das quatro abordagens de aprendizado; só a semissupervisionada fica sem exemplo. Todos geram dados sintéticos, treinam e depois pedem um caso pelo teclado:

| Notebook | Abordagem | O que faz |
|---|---|---|
| [Classificação](C%C3%B3digos/AlgoritmoSupervisionadoClassificacao.ipynb) | Supervisionado | Regressão logística que dá a probabilidade de um login ser suspeito |
| [Clusterização](C%C3%B3digos/AlgoritmoN%C3%A3oSupervisionadoClusterizacao.ipynb) | Não supervisionado | K-means com 4 grupos de transações financeiras e um gráfico de valor contra tentativas. Uma pontuação aponta o grupo prioritário para investigação |
| [Q-Learning](C%C3%B3digos/AlgoritmoAprendizagemPorReforcoQLearning.ipynb) | Por reforço | Um agente aprende a decidir entre investigar, mandar para a fila ou ignorar alertas de um SOC (centro de operações de segurança), conforme o risco do alerta e a pressão de trabalho |

> **Nota do resumo:** dois cuidados ao estudar os resultados, observados rodando os notebooks com as sementes aleatórias fixas que eles já trazem.
>
> - **Clusterização:** o texto do notebook chama o grupo anômalo de "Cluster 4", mas na execução ele aparece com o rótulo 1, porque os números que o K-means dá aos grupos são arbitrários. O grupo 1 reúne exatamente as 50 transações suspeitas que o código injeta, com valor médio de R$ 3.166 e a maior pontuação de prioridade (3,0), segundo a tabela que o próprio notebook imprime.
> - **Q-Learning:** o próximo alerta é sorteado sem depender da ação, então a melhor ação em cada estado é a de maior recompensa média, que dá para calcular com a função de recompensa do código. No risco alto com pressão baixa, o código sorteia um incidente com chance de 0,7. Investigar custa 2 e rende 10 se havia incidente ou −1 se era alarme falso, então vale em média 0,7 × (10 − 2) + 0,3 × (−1 − 2) = 4,7. A fila custa 0,8 e rende 2,5 ou −0,3, então vale 0,7 × (2,5 − 0,8) + 0,3 × (−0,3 − 0,8) = 0,86. Feita a conta nos 6 estados, o ideal é ignorar no risco baixo, usar a fila no médio e investigar no alto. A política aprendida erra em 3 dos 6 estados, inclusive nesse, onde escolhe a fila. A causa provável é a taxa de aprendizado fixa, que, com recompensas muito variáveis, deixa a tabela de valores ruidosa. É um bom exemplo de por que o resultado da IA precisa ser conferido pelo perito.

### Questões reflexivas da unidade

- **Processo real muito diferente do documentado:** não culpe automaticamente as pessoas nem o desenho. Desvios pontuais, aleatórios e espalhados indicam falha operacional (erro humano, falta de treino). Desvios frequentes e padronizados indicam falha estrutural. A análise de variantes, da frequência dos caminhos e as métricas de conformidade dão a evidência.
- **Alta acurácia com erros graves em casos críticos:** não é necessariamente um bom modelo. A acurácia esconde falhas, principalmente com classes desbalanceadas. Use recall, precisão, F1 ou matrizes de custo, e ajuste o algoritmo e o limiar ao contexto. Às vezes um modelo com acurácia menor, mas com menos erros críticos, é o melhor.
- **Até onde o perito interpreta:** o laudo equilibra descrição e interpretação fundamentada. O perito traduz as evidências para quem decide, mas só com base em evidências, métodos reconhecidos e critérios objetivos. A imparcialidade vem da transparência do método, da rastreabilidade dos dados, da justificativa das conclusões e de não ir além do que os dados sustentam.

### Para fixar

<details>
<summary>1. Num detector de fraudes, o que é pior: falso positivo ou falso negativo? Que métrica priorizar?</summary>

Em geral o falso negativo (deixar a fraude passar), então se prioriza o recall. Se o custo do bloqueio indevido também for alto, a precisão pesa, e o F1 equilibra as duas.
</details>

<details>
<summary>2. Qual a diferença entre algoritmo e modelo?</summary>

O algoritmo é o método matemático de aprendizado. O modelo é o resultado do treinamento: o conhecimento aprendido, que faz previsões sobre dados novos.
</details>

<details>
<summary>3. Quais são os três pilares da mineração de processos?</summary>

Descoberta de modelos (reconstruir o fluxo real), verificação de conformidade (comparar o real com o modelo de referência) e melhoria contínua (otimizar com base nas descobertas).
</details>

<details>
<summary>4. O que acontece com um quesito sem relação com o objeto técnico da perícia?</summary>

Pode ser indeferido pelo juiz. Os demais, o perito responde com base técnica, linguagem clara e imparcialidade.
</details>

<details>
<summary>5. Por que não validar o hash compromete a perícia inteira?</summary>

Porque, sem a validação, não há como provar que a cópia analisada é idêntica ao original. A evidência é considerada inidônea.
</details>

<details>
<summary>6. Qual a diferença entre HPA e DCO?</summary>

Os dois são áreas ocultas do disco. O HPA muda só o tamanho aparente do disco e pode ser desabilitado temporariamente sem alterar dados. O DCO também altera funcionalidades do dispositivo, e desabilitá-lo exige um comando que modifica o disco permanentemente.
</details>

<details>
<summary>7. Por que apagar um arquivo com "Del" é ocultação, e não destruição?</summary>

Porque o arquivo só deixa de aparecer no sistema de arquivos: os dados continuam fisicamente no disco e podem ser recuperados. Destruir exige danificar a mídia ou sobrescrever os dados (wipe).
</details>

---

## Unidade 8: fechamento

**Fonte:** [PDF da Unidade 8](8-Fechamento.pdf), 6 páginas. Revisão (p. 2) e leituras indicadas (pp. 3–4).

A unidade lembra que a computação forense existe para identificar, preservar, analisar e apresentar evidências digitais com validade técnica e jurídica, e revisa o que a disciplina cobriu:

- as etapas do processo, da coleta ao laudo, com destaque para a cadeia de custódia e o rigor do método;
- os cuidados específicos de cada mídia: computadores, celulares, nuvem e serviços on-line;
- as suítes e ferramentas forenses, que exigem validação, documentação e reprodutibilidade;
- a IA como apoio técnico: árvores de decisão, sistemas especialistas, lógica fuzzy, visão computacional, machine learning, Q-Learning, clusterização e mineração de processos;
- o laudo feito com ajuda de IA, que precisa ser transparente, fundamentado, tecnicamente justificável e sempre de responsabilidade do perito.

A dica de ouro da disciplina: "na informática forense, preservar é mais importante do que investigar."

Para ir além, a unidade indica:

- *POP Perícia Criminal 2024 – Informática Forense*, vol. 5: os procedimentos operacionais padrão, para quem quer atuar no campo forense nacional.
- O livro *Perícia digital: da investigação à análise forense*, de Evandro Dalla Vecchia (2019).
- O documentário *Citizenfour* (Laura Poitras, 2014), sobre Edward Snowden e a vigilância em massa.
- A série *CSI: Cyber* (CBS, 2015–2016), ficção sobre crimes digitais.

---

## Mapa: técnicas de IA e usos forenses

A tabela junta, numa visão só, as técnicas de IA da disciplina e o uso forense que o material dá a cada uma:

| Técnica | Unidade | Família | Uso forense citado |
|---|---|---|---|
| Detecção de anomalias | 4 | Análise de dados | Destacar comportamentos atípicos; tráfego de rede incomum |
| PLN | 4 | Processamento de texto | E-mails e mensagens: entidades, temas, sentimentos; e-mails de phishing |
| Árvore de decisão | 5, 7 | Supervisionado, regras | Selecionar transações (débito depois das 20h acima de R$ 10.000) |
| Sistema especialista | 5 | Regras SE–ENTÃO | Apoio à decisão e padronização de procedimentos, com explicação |
| Lógica fuzzy | 5 | Raciocínio com incerteza | Graus de evidência em vez de sim ou não |
| CNN e visão computacional | 6 | Deep learning | Identificar objetos, pessoas e padrões em imagens e vídeos |
| YOLO | 6 | Detecção de objetos | Localizar objetos em imagens e vídeos em tempo real |
| Regressão logística | 7 e notebook | Supervisionado | Probabilidade de login suspeito; fraude |
| K-means e DBSCAN | 4, 7 e notebook | Não supervisionado (clusterização) | Triagem de transações; o DBSCAN marca anomalias como ruído |
| Q-Learning | 8 e notebook | Por reforço | Triagem de alertas: investigar, fila ou ignorar |
| Mineração de processos | 7 | Análise de logs de eventos | Desvios, conformidade e fraudes em processos |

Fonte: as unidades indicadas na coluna "Unidade" e os notebooks da pasta [Códigos/](C%C3%B3digos/).

Em todas, vale a mesma regra: a técnica prioriza e sugere, e o perito valida, interpreta e assina.

---

## Glossário

- **ADS (*alternate data stream*):** recurso do NTFS que anexa dados ocultos a um arquivo sem mudar o tamanho exibido.
- **Aquisição lógica e física:** a lógica extrai o que o sistema expõe; a física copia a memória bit a bit, inclusive dados apagados.
- **Área não alocada:** espaço do disco que o sistema de arquivos marca como livre, onde costumam ficar restos de arquivos apagados.
- **Assistente técnico:** profissional indicado por uma das partes para acompanhar a perícia.
- **Autos:** o conjunto de documentos de um processo.
- **Bloqueador de escrita:** equipamento que impede gravações na mídia durante a cópia.
- **Bolsa de Faraday:** invólucro que isola o aparelho de sinais de rede.
- **Cadeia de custódia:** registro contínuo de quem teve acesso à evidência, quando, por quê e em que condições.
- **Clusterização:** agrupamento de dados parecidos sem rótulos, como no K-means e no DBSCAN.
- **Crime próprio e impróprio:** o próprio só existe no meio digital; o impróprio usa o meio digital, mas existiria sem ele.
- **Data augmentation:** geração de novas imagens de treino por rotação, espelhamento, zoom e outras transformações.
- **Defuzzificação:** conversão do resultado fuzzy num número claro, por exemplo pelo centro de gravidade.
- **Diligência:** pedido formal, feito pelo perito, de documentos, dados ou dispositivos necessários ao laudo.
- **E01:** formato de imagem forense (o *Expert Witness Format*, do EnCase), usado pelo FTK Imager e no Modelo de Laudo Técnico. Outros formatos são RAW (dd) e AFF.
- **Espelhamento:** cópia bit a bit de uma mídia, incluindo a área não alocada. O arquivo gerado é a imagem forense.
- **Esteganografia:** esconder dados dentro de outro arquivo, que continua funcionando normalmente.
- **Evidência:** vestígio que comprovou vínculo direto com o fato; a prova material.
- **Feature map:** resultado da aplicação de um filtro de convolução sobre a imagem.
- **Hash:** "impressão digital" do conteúdo (MD5, SHA-1, SHA-256), que muda com qualquer alteração.
- **HPA/DCO:** áreas ocultas do disco, invisíveis ao sistema operacional.
- **Indício:** circunstância provada e relacionada ao fato, que apoia uma conclusão indutiva.
- **Laudo pericial:** documento técnico do perito, com método, resultados, discussão, conclusões e respostas aos quesitos.
- **Live forensics e post mortem:** coleta com o equipamento ligado (RAM primeiro) ou desligado.
- **Locard (princípio da troca):** todo contato deixa transferência, e o perito pode contaminar a evidência.
- **Matriz de confusão:** tabela com VP, VN, FP e FN de um classificador.
- **OSINT:** inteligência obtida de fontes abertas, como perfis, comentários e conexões públicas.
- **Ordem de volatilidade (RFC 3227):** coletar primeiro o que se perde mais rápido, como a RAM.
- **Overfitting:** quando o modelo decora os dados de treino e erra em dados novos.
- **Parecer técnico:** documento técnico, em geral do assistente técnico de uma das partes.
- **Quesito:** pergunta da autoridade ou das partes que o perito deve responder.
- **Slack space:** espaço livre no fim de um bloco de alocação do disco, que pode esconder dados (slackering ou HDDS).
- **Suíte forense:** pacote integrado de ferramentas para todas as etapas da perícia.
- **Vestígio:** qualquer objeto ou material encontrado que possa ser relevante.
- **Wipe:** sobrescrita intencional da mídia para impedir a recuperação dos dados.
