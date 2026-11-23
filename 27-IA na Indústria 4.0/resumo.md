# Resumo — IA na Indústria 4.0

Resumo de estudo das 8 unidades da disciplina **IA na Indústria 4.0** (PUCPR EAD). Ele segue a ordem do material e usa os mesmos exemplos dos PDFs.

Como ler este resumo:

- Cada unidade termina com perguntas de fixação. A resposta fica escondida: tente responder antes de abrir.
- Os trechos marcados com **Nota do resumo** não estão nos PDFs. São complementos que explicam o que o material só cita, dão um exemplo numérico ou ligam uma unidade à outra.
- Os códigos também são complementos, escritos para este resumo e testados. O resumo usa quatro materiais de trabalho. Dois estão na pasta: o exemplo de sistema especialista da Unidade 3 e a base [HeatingSystem.csv](HeatingSystem.csv) da Unidade 5. Os outros dois são as soluções das somativas (Unidade 4 e processamento de imagens), que ficam no repositório [IA](https://github.com/marcospontoexe/IA). Os scripts de OpenCV da Unidade 6 e as imagens da disciplina não estão, então o código dessa unidade foi testado com uma imagem sintética.
- As videoaulas não fazem parte dos PDFs. Quando um tema só aparece nelas, o resumo avisa.

## Índice

| Unidade | Tema | Destaques | PDF |
|---|---|---|---|
| — | [A ideia central da disciplina](#a-ideia-central-da-disciplina) | | — |
| 1 | [Panorama da IA na indústria](#unidade-1-panorama-da-ia-na-indústria) | [Três aplicações](#três-aplicações-que-voltam-em-toda-a-disciplina) | [PDF](1-Introdu%C3%A7%C3%A3o%20%C3%A0%20ind%C3%BAstria%204.0%20e%20intelig%C3%AAncia%20artificial.pdf) |
| 2 | [Ética e segurança na IA industrial](#unidade-2-ética-e-segurança-na-ia-industrial) | [Normas](#normas-e-regulamentações) | [PDF](2-%C3%89tica%20e%20seguran%C3%A7a%20na%20IA%20industrial.pdf) |
| 3 | [Sistemas especialistas](#unidade-3-sistemas-especialistas) | [Exemplo do automóvel](#o-exemplo-da-unidade-diagnóstico-de-automóvel) | [PDF](3-Sistemas%20Especialistas.pdf) |
| 4 | [Arquitetura de sistemas especialistas e lógica fuzzy](#unidade-4-arquitetura-de-sistemas-especialistas-e-lógica-fuzzy) | [Código da impressora](#código-a-impressora-com-a-base-num-arquivo-à-parte), [lógica fuzzy](#lógica-fuzzy-pp-46), [somativa](#atividade-somativa) | [PDF](4-Sistemas%20Especialistas_2.pdf) |
| 5 | [Aprendizado de máquina e árvore de decisão](#unidade-5-aprendizado-de-máquina-e-árvore-de-decisão) | [Código da árvore](#código-a-mesma-árvore-em-python) | [PDF](5-Aprendizado%20de%20m%C3%A1quina%20na%20ind%C3%BAstria%204.0.pdf) |
| 6 | [Visão computacional e processamento de imagens](#unidade-6-visão-computacional-e-processamento-de-imagens) | [Código com OpenCV](#código-as-técnicas-da-unidade-num-só-script) | [PDF](6-Vis%C3%A3o%20computacional%20e%20processamento%20de%20imagens.pdf) |
| 7 | [Internet das Coisas e IA](#unidade-7-internet-das-coisas-e-ia) | [Metodologias em detalhe](#as-metodologias-em-detalhe) | [PDF](7-Internet%20das%20Coisas%20e%20Intelig%C3%AAncia%20Artificial.pdf) |
| 8 | [Tendências, integração e aprendizado federado](#unidade-8-tendências-integração-e-aprendizado-federado) | [Aprendizado federado](#aprendizado-federado-pp-57), [somativa](#atividade-somativa-pp-79) | [PDF](8-Tend%C3%AAncias%20da%20Intelig%C3%AAncia%20Artificial%20na%20Ind%C3%BAstria%204.0.pdf) |
| — | [Mapa: técnicas de IA e usos na indústria](#mapa-técnicas-de-ia-e-usos-na-indústria) | | — |
| — | [Glossário](#glossário) | | — |

---

## A ideia central da disciplina

A disciplina mostra **onde e como a IA entra numa fábrica conectada**. Quatro fios atravessam as unidades:

1. **Os problemas se repetem.** Manutenção (prever e diagnosticar falhas), otimização de processos e controle de qualidade aparecem da Unidade 1 à 8. A manutenção é o caso que costura a disciplina:
   - o diagnóstico de falhas em máquinas (Unidade 3);
   - a impressora industrial e a somativa, um sistema especialista que diagnostica um motor elétrico (Unidade 4);
   - a base `HeatingSystem`, cuja resposta é a coluna de manutenção (Unidade 5);
   - a atividade final, de manutenção industrial com imagens (Unidade 8).
2. **Há duas formas de pôr inteligência na máquina.**
   - **Com conhecimento escrito por especialistas:** os sistemas especialistas (Unidades 3 e 4), com regras SE–ENTÃO, e a lógica fuzzy, que dá graus de verdade a essas regras.
   - **Com dados:** o aprendizado de máquina (Unidade 5) e a visão computacional (Unidade 6), em que o sistema aprende padrões a partir de exemplos.

   A Unidade 3 (p. 7) resume a diferença pela saída. O sistema especialista baseado em regras dá respostas definitivas (1 ou 0). O aprendizado de máquina pode dar uma probabilidade entre 0 e 1.
3. **Os dados vêm de sensores e câmeras.** A Internet das Coisas (IoT, Unidade 7) coleta os dados, e o processamento acontece perto das máquinas (na borda), na nuvem ou nos dois lugares.
4. **Ética e segurança vêm junto.** Viés, privacidade, responsabilidade e ciberataques (Unidade 2) voltam na IoT (Unidade 7) e no aprendizado federado (Unidade 8), que treina modelos sem tirar os dados de onde estão.

```mermaid
flowchart TD
    A["Sensores IoT e câmeras (U6, U7)"] -->|dados| B["Processamento na borda ou na nuvem (U7)"]
    B --> C["Sistemas especialistas e lógica fuzzy (U3, U4)<br>regras de especialistas"]
    B --> D["Aprendizado de máquina (U5)<br>padrões aprendidos com dados"]
    B --> E["Visão computacional (U6, U8)<br>informação extraída de imagens"]
    C --> F["Decisão: diagnosticar, prever uma falha,<br>aceitar ou rejeitar uma peça"]
    D --> F
    E --> F
    F --> G[Ação na fábrica]
    H["Ética e segurança (U2)"] -. regras .-> G
```

Leia de cima para baixo. Os dados saem dos sensores e das câmeras, são processados na borda ou na nuvem e chegam a uma das três famílias de técnicas, que produzem a decisão. A seta tracejada mostra que a ação final segue as regras de ética e segurança da Unidade 2.

---

## Unidade 1: panorama da IA na indústria

A Unidade 1 apresenta, num parágrafo cada, os temas das unidades seguintes. Funciona como mapa da disciplina.

### O que é IA e por que ela importa na Indústria 4.0

- **Inteligência artificial** é a capacidade de máquinas e sistemas computacionais realizarem tarefas que normalmente exigem inteligência humana: aprender, tomar decisões e resolver problemas.
- O PDF descreve a Indústria 4.0 como uma revolução tecnológica que transforma a maneira como as empresas industriais operam, e diz que a IA está no "cerne" dela.
- Com IA, a empresa pode automatizar processos, melhorar a eficiência operacional, prever falhas em equipamentos e otimizar a produção, da manufatura à logística.

> **Nota do resumo:** o PDF não explica de onde vem o "4.0". O número conta as revoluções industriais:
> 1. mecanização com água e vapor;
> 2. eletricidade e produção em massa;
> 3. eletrônica, computadores e CLPs (controladores lógicos programáveis), ou seja, automação;
> 4. máquinas, sensores e sistemas conectados (sistemas ciberfísicos), que geram os dados que a IA analisa.
>
> O termo *Industrie 4.0* nasceu de um programa do governo alemão, apresentado na feira de Hannover em 2011.

### Três aplicações que voltam em toda a disciplina

| Aplicação | O que a IA faz | Ganho |
|---|---|---|
| **Manutenção preditiva** | Processa grandes volumes de dados em tempo real e identifica sinais de desgaste antes da falha | Economiza recursos e reduz as paradas não planejadas |
| **Otimização de processos** | Analisa dados operacionais e faz ajustes em tempo real | Mais eficiência, menos custo e menos desperdício |
| **Visão computacional** | Inspeciona a qualidade, identifica defeitos e rastreia produtos | Produtos de qualidade e uma linha mais confiável |

> **Nota do resumo:** a manutenção tem três tipos.
> - A **corretiva** conserta depois que a máquina quebra.
> - A **preventiva** troca peças por calendário ou horas de uso, quebrem ou não.
> - A **preditiva** acompanha a condição real da máquina (vibração, temperatura, ruído) e só intervém quando os dados indicam degradação.
>
> É na preditiva que a IA mais ajuda: ela aprende como é o "normal" de cada máquina e avisa quando os sinais começam a se afastar dele.

### O roteiro da disciplina

| Tema | Ideia principal na Unidade 1 | Onde é aprofundado |
|---|---|---|
| Ética e segurança | Usar a IA de forma justa, transparente e responsável, e proteger sistemas e dados contra ataques e vazamentos | Unidade 2 |
| Sistemas especialistas | Resolvem problemas de um domínio imitando a decisão de especialistas. Têm duas partes: **base de conhecimento** e **mecanismo de inferência**. Usos: diagnóstico de falhas, seleção de produtos conforme a necessidade do cliente | Unidades 3 e 4 |
| Aprendizado de máquina | Algoritmos que aprendem com dados históricos e exemplos, em vez de seguir regras escritas pelo programador. Preveem falhas e otimizam a produção | Unidade 5 |
| Visão computacional | Faz o computador interpretar imagens e vídeos. O "coração" dela é o processamento de imagens. Usos: inspeção, detecção de defeitos, rastreamento, veículos autônomos | Unidade 6 |
| Internet das Coisas | Dispositivos e sensores conectados coletam dados em tempo real. A "verdadeira mágica" acontece quando a IA analisa esses dados | Unidade 7 |

A conclusão da Unidade 1 (p. 8) foi escrita como se fosse o fim da disciplina: ela "relembra" temas que só aparecem depois. As referências gerais são Faceli e Lorena (2021), Haykin (2001), Keller (1991), Russell e Norvig (2013), Medeiros (2018), Ribeiro e Melo (2017), Silva, Spatti e Flauzino (2016) e Tegmark (2020).

### Para fixar

<details>
<summary>1. Qual a diferença entre manutenção preventiva e preditiva? Em qual delas a IA mais ajuda?</summary>

A preventiva segue o calendário ou as horas de uso, sem olhar o estado real da máquina. A preditiva acompanha a condição da máquina por sensores e intervém quando os dados mostram desgaste. A IA ajuda na preditiva, porque é ela que identifica nos dados os sinais de que uma falha se aproxima.
</details>

<details>
<summary>2. Segundo a Unidade 1, quais são as duas partes principais de um sistema especialista?</summary>

A base de conhecimento, com regras, fatos e exemplos coletados de especialistas, e o mecanismo de inferência, que aplica esse conhecimento para chegar a conclusões ou recomendações.
</details>

<details>
<summary>3. O que diferencia a IA baseada em aprendizado de máquina da programação tradicional?</summary>

Na programação tradicional, o programador escreve as regras. No aprendizado de máquina, o algoritmo descobre os padrões a partir de dados históricos e exemplos. Depois de treinado, o modelo faz previsões e pode se adaptar com dados novos.
</details>

<details>
<summary>4. Por que a IoT sozinha não basta?</summary>

A IoT coleta e transmite dados. O valor aparece quando a IA analisa esses dados: identifica padrões, faz previsões e toma decisões, como agendar uma manutenção antes da falha.
</details>

---

## Unidade 2: ética e segurança na IA industrial

A unidade tem duas metades: a **ética**, sobre como a IA decide, e a **segurança**, sobre como proteger os sistemas e os dados.

### Princípios éticos nas decisões da IA

Algoritmos treinados tomam decisões críticas que afetam os processos industriais e as pessoas envolvidas. Por isso, precisam seguir princípios:

| Princípio | O que significa |
|---|---|
| **Justiça** | As decisões não discriminam por características pessoais, como gênero, etnia ou origem |
| **Imparcialidade** | A IA é treinada com dados imparciais, e os algoritmos não favorecem nenhum grupo |
| **Transparência** | O processo de decisão é claro e compreensível: as partes interessadas sabem como e por que cada decisão foi tomada |

### Viés e equidade

- A IA aprende com dados históricos. Se os dados têm viés, o algoritmo **perpetua os preconceitos** que já existiam.
- O PDF cita três áreas de risco: seleção de candidatos a emprego, precificação de produtos e decisões de crédito.
- O que fazer: identificar, mitigar e, idealmente, eliminar o viés nos algoritmos e nos conjuntos de dados.
- **Equidade** vai além da ausência de viés. É criar sistemas que promovam igualdade de oportunidades e de benefícios, sem agravar desigualdades.

> **Nota do resumo:** um caso real. Em 2018, a Amazon abandonou uma ferramenta de triagem de currículos porque ela penalizava candidatas mulheres. O modelo tinha sido treinado com dez anos de contratações, quase todas de homens, e aprendeu que "ser parecido com quem foi contratado" era bom. Ninguém programou a discriminação: ela veio dos dados.
>
> Na fábrica, o mesmo mecanismo aparece até sem envolver pessoas. Um modelo de inspeção treinado só com peças de um fornecedor pode rejeitar peças boas de outro. A causa é a mesma: os dados de treino não representam a realidade em que o modelo vai operar.

### Responsabilidade e prestação de contas

- **Responsabilidade:** definir claramente quem responde pelas ações e decisões da IA, da concepção e do desenvolvimento até a operação diária.
- **Prestação de contas:** a capacidade de rastrear e justificar o que a IA fez. Quando acontece uma decisão inesperada ou um problema, é preciso identificar as causas e responsabilizar as partes envolvidas. Isso torna o ambiente mais seguro e fortalece a confiança na tecnologia.

> **Nota do resumo:** a prestação de contas é mais fácil com técnicas que mostram o próprio raciocínio. O sistema especialista tem um módulo de explicação, que diz quais regras levaram à conclusão (Unidade 4). A árvore de decisão mostra o caminho de perguntas até a resposta (Unidade 5). Já uma rede neural profunda funciona como uma "caixa-preta", e explicar suas decisões exige técnicas extras.

### Proteção de dados e privacidade

- A coleta massiva de dados é parte da Indústria 4.0, e por isso aumenta a responsabilidade da empresa sobre informações pessoais.
- O PDF trata a proteção de dados e a privacidade como **imperativos éticos**, além de obrigações legais. Delas depende a confiança de clientes, parceiros e funcionários.

> **Nota do resumo:** numa fábrica há mais dados pessoais do que parece: câmeras de segurança e de inspeção que filmam operadores, registros de acesso por crachá, sensores vestíveis e indicadores de produtividade por funcionário.

### Resiliência e prevenção de ciberataques

- Sistemas de IA industriais estão cada vez mais interconectados e, por isso, vulneráveis a ameaças cibernéticas, com consequências para a segurança e para a operação.
- **Resiliência** é a capacidade de resistir a falhas, recuperar-se rapidamente e manter as operações funcionando mesmo diante de ameaças.
- **Prevenção** é parte da resiliência: detecção precoce de ameaças, proteção dos sistemas e conscientização dos funcionários.

> **Nota do resumo:** o caso clássico é o Stuxnet, descoberto em 2010. O vírus alterou a programação de CLPs numa usina de enriquecimento de urânio no Irã. As centrífugas passaram a girar fora da velocidade correta, enquanto os operadores viam leituras normais. Ele mostra que, na indústria, um ataque digital pode causar dano físico.

### Normas e regulamentações

| Norma | O que cobre, segundo o PDF |
|---|---|
| **ISO/IEC 27001** | Sistema de gestão da segurança da informação: avaliação de riscos, políticas de segurança, gestão de incidentes e conformidade com as leis de privacidade |
| **NIST** | Diretrizes para a segurança de sistemas, identificação de vulnerabilidades e resposta a incidentes |
| **GDPR** | Regulamento europeu de proteção de dados, válido para todas as aplicações, inclusive IA |

> **Nota do resumo:**
> - O NIST é um instituto do governo dos Estados Unidos. Suas publicações são guias de adoção voluntária, não leis.
> - No Brasil, o equivalente ao GDPR é a **LGPD** (Lei 13.709/2018), fiscalizada pela ANPD.
> - Para automação industrial, existe a série **IEC 62443**, específica para a segurança de sistemas de controle, como CLPs e sistemas de supervisão (SCADA).
> - Em 2023, o NIST publicou um guia próprio para riscos de IA, o **AI RMF**.
>
> Nenhum desses quatro pontos está no PDF.

### Para fixar

<details>
<summary>1. Qual a diferença entre justiça e imparcialidade?</summary>

Justiça é o resultado: a decisão não discrimina ninguém por gênero, etnia ou origem. Imparcialidade é o meio: treinar com dados imparciais e usar algoritmos que não favoreçam nenhum grupo.
</details>

<details>
<summary>2. Como um modelo pode discriminar sem que ninguém tenha programado isso?</summary>

Aprendendo com dados históricos enviesados. Se as decisões do passado favoreciam um grupo, o modelo aprende esse padrão e o repete.
</details>

<details>
<summary>3. Por que um modelo "caixa-preta" dificulta a prestação de contas?</summary>

Porque prestar contas exige rastrear e justificar cada decisão. Se não dá para saber por que o modelo decidiu algo, também não dá para achar a causa de um erro nem responsabilizar alguém por ele.
</details>

<details>
<summary>4. Qual a diferença entre resiliência e prevenção de ciberataques?</summary>

A prevenção tenta impedir o ataque: detecção precoce, proteção dos sistemas, treinamento dos funcionários. A resiliência é mais ampla: além da prevenção, inclui a capacidade de resistir, de se recuperar rápido e de manter a operação quando algo dá errado.
</details>

<details>
<summary>5. Qual norma trata de um sistema de gestão da segurança da informação?</summary>

A ISO/IEC 27001: avaliação de riscos, políticas de segurança, gestão de incidentes e conformidade com as leis de privacidade.
</details>

---

## Unidade 3: sistemas especialistas

### Preparando o ambiente

A disciplina usa o **Spyder**, um ambiente de programação (IDE) para Python, instalado pelo Anaconda (p. 2):

1. Baixar e instalar o Anaconda, com a opção "Instalar apenas para mim".
2. No Anaconda Navigator, em *Environments*, criar um ambiente com a versão mais recente do Python.
3. Buscar "tensorflow" e instalar keras, tensorboard, tensorflow, tensorflow-estimator, tensorflow-intel, tensorflow-io-gcs-filesystem e transformers.
4. Em *Home*, instalar o Spyder e abri-lo com *Launch*.
5. Em *View → Window layouts*, escolher *Horizontal split*.

O PDF pede "python 3.1 (ou superior)", o que deve ser 3.10.

### O que é um sistema especialista

Um **sistema especialista (SE)** é um sistema de IA feito para imitar a tomada de decisão de um especialista humano num domínio específico. Na Indústria 4.0, ele é útil onde a experiência de especialistas pesa na otimização de processos, na automação e na solução de problemas complexos.

### Os sete elementos (pp. 3–4)

| # | Elemento | Papel |
|---|---|---|
| 1 | **Base de conhecimento** | O "coração" do SE: uma coleção organizada de informações, regras e fatos, criada com especialistas humanos |
| 2 | **Mecanismo (motor) de inferência** | Aplica as regras da base, com raciocínio lógico, para chegar a conclusões. Segue regras predefinidas, chamadas **regras de produção** |
| 3 | **Representação de regras** | As regras de produção têm o formato SE–ENTÃO. Exemplo do PDF: "SE a temperatura da máquina exceder um determinado limite, ENTÃO desligue a máquina para evitar superaquecimento" |
| 4 | **Aquisição de conhecimento** | Coletar o conhecimento dos especialistas (entrevistas, documentos, análise de dados) e traduzi-lo em regras que o sistema entenda |
| 5 | **Interfaces** | Permitem que operadores usem o sistema e entendam suas decisões, ou que ele seja integrado a sistemas maiores |
| 6 | **Treinamento e testes** | Antes de implantar, testar com casos reais e verificar se as decisões são corretas e consistentes |
| 7 | **Manutenção contínua** | Atualizar as regras e a base quando o ambiente e os requisitos mudam |

> **Nota do resumo:** a lista mistura coisas de natureza diferente. Os elementos 1, 2 e 5 são partes do sistema. O 3 é a forma de guardar o conhecimento. O 4, o 6 e o 7 são atividades do ciclo de vida.
>
> Cuidado também com a palavra "treinar". Um SE não aprende sozinho com os dados, como um modelo de aprendizado de máquina. "Treinar" um SE quer dizer testá-lo com casos reais e ajustar as regras à mão. O PDF usa a palavra de forma solta, como em "sistemas especialistas podem ser treinados para analisar dados de sensores" (p. 6).

### A estrutura básica (Figura 1, p. 5)

```mermaid
flowchart LR
    B[Base de conhecimento] <--> M[Motor de inferência]
    M <--> I[Interface]
    B --> X[Módulo explanador]
    X <--> M
    X --> I
    I --> Q[Módulo de aquisição de conhecimento]
    Q --> B
    I <--> U[Usuário]
    I <--> E[Especialista]
```

O desenho repete as ligações da figura do PDF. As setas duplas são trocas nos dois sentidos, e as simples mostram para onde a informação vai. A figura mostra três fluxos:

- **Consulta:** o usuário informa dados pela interface. O motor de inferência aplica as regras da base de conhecimento, e a conclusão volta pela interface.
- **Explicação:** o módulo explanador, ligado à base e ao motor, mostra na interface **por que** o sistema chegou àquela conclusão.
- **Atualização:** o especialista, pela interface, alimenta o módulo de aquisição de conhecimento, que grava o conhecimento novo na base.

### Problemas industriais típicos (p. 6)

| Problema | O que o SE faz |
|---|---|
| **Diagnóstico de falhas** em máquinas e equipamentos | Analisa dados de sensores e identifica problemas antes que fiquem críticos, evitando paradas não planejadas |
| **Otimização de processos** | Analisa dados de produção, controla variáveis do processo e decide em tempo real para aumentar a eficiência e reduzir o desperdício |
| **Planejamento e agendamento da produção** | Equilibra demanda, capacidade e prazos de entrega com recursos limitados |
| **Controle de qualidade e inspeção** | Identifica defeitos ou desvios das especificações e decide se aceita ou rejeita o produto |
| **Assistência técnica** | Diagnostica problemas relatados por clientes, sugere soluções e orienta técnicos de campo |

### Saída binária ou probabilidade (p. 7)

- Num SE baseado em regras, a saída costuma ser **binária**: presença (1) ou ausência (0) de um diagnóstico. A lógica é determinista: as regras produzem resultados definitivos.
- Em redes neurais artificiais e aprendizado de máquina, a saída pode ser uma **probabilidade contínua** entre 0 e 1. Isso é útil quando há incerteza ou ambiguidade na decisão.

> **Nota do resumo:** a Unidade 4 mostra um meio-termo. Um SE com lógica fuzzy usa regras de especialistas, como qualquer SE, mas dá graus entre 0 e 1 em vez de sim ou não.

### O exemplo da unidade: diagnóstico de automóvel

O PDF manda baixar o `Sistema_Especialista_Exemplo2_S3.py` e rodá-lo no Spyder (pp. 7–8). A proposta é marcar combinações diferentes de sintomas até gerar todos os diagnósticos, ler o código e depois criar regras, sintomas e diagnósticos novos. O script e a base estão em [atividade_formativa_1/](atividade_formativa_1/).

O PDF descreve o exemplo com dois sintomas e com a base de conhecimento dentro do código. O arquivo real é diferente: tem **três sintomas**, e a base fica numa planilha à parte, [Base1_S3.xlsx](atividade_formativa_1/Base1_S3.xlsx). É o formato que o PDF atribui à atividade formativa.

**A base de conhecimento.** Cada linha da planilha é uma regra. As três primeiras colunas são os sintomas (1 = presente), e as quatro seguintes, os diagnósticos (1 = concluído):

| Linha | Carro não dá a partida | Nenhuma luz se acende | Ruído de ignição não é ouvido | Diagnóstico |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | Nenhum problema encontrado |
| 2 | 0 | 0 | 1 | Nenhum problema encontrado |
| 3 | 0 | 1 | 0 | Problema no sistema elétrico |
| 4 | 0 | 1 | 1 | Problema no sistema elétrico |
| 5 | 1 | 0 | 0 | Falta de combustível |
| 6 | 1 | 0 | 1 | Problema no sistema de ignição |
| 7 | 1 | 1 | 0 | Problema no sistema elétrico + falta de combustível |
| 8 | 1 | 1 | 1 | Problema no sistema de ignição + sistema elétrico + falta de combustível |

Fonte: [Base1_S3.xlsx](atividade_formativa_1/Base1_S3.xlsx). A coluna "Diagnóstico" junta os diagnósticos que valem 1 em cada linha. Eles são os mesmos que o script exibiu quando as 8 combinações foram testadas.

**Como o código funciona.** São quatro passos:

1. `pd.read_excel("Base1_S3.xlsx")` carrega a base. As três primeiras colunas viram os sintomas (`columns[:3]`).
2. A interface, feita com o **tkinter** (a biblioteca de janelas que vem com o Python), cria uma caixa de seleção por sintoma e um botão "Realizar Diagnóstico".
3. Ao clicar, a função `mostrar_diagnostico` percorre as linhas da planilha. Uma linha "dispara" quando os três sintomas dela são iguais às caixas marcadas (`all(...)`). Os diagnósticos dessa linha que valem 1 aparecem numa janela.
4. Se nenhuma linha disparar, aparece "Nenhum problema identificado."

Cada parte corresponde a um componente da Figura 1: a planilha é a base de conhecimento, o laço com `all(...)` é o motor de inferência, e as caixas de seleção com a janela de resposta são a interface. Não há módulo explanador: o sistema diz **o quê**, mas não **por quê**.

O script procura a planilha na pasta atual, então rode-o a partir da pasta [atividade_formativa_1/](atividade_formativa_1/). O `pd.read_excel` precisa do pacote `openpyxl`, que vem no Anaconda.

> **Nota do resumo:** observações para quem vai mexer no exemplo.
> - **É uma tabela, não um encadeamento.** A planilha lista as 2 × 2 × 2 = 8 combinações possíveis, então exatamente uma linha dispara a cada consulta, e a mensagem "Nenhum problema identificado." nunca aparece. Para vê-la, apague uma linha da planilha.
> - **O mesmo sintoma muda de peso conforme o contexto.** "Ruído de ignição não é ouvido" sozinho não indica nada (linha 2). Junto com "carro não dá a partida", ele troca o diagnóstico de falta de combustível para sistema de ignição (linhas 5 e 6). É esse tipo de conhecimento que a aquisição extrai do especialista.
> - **Vários diagnósticos ao mesmo tempo:** as linhas 7 e 8 concluem dois e três problemas. Um sistema real precisaria ordenar as hipóteses ou pedir mais informação.
> - **O número de sintomas está fixo no código** (`columns[:3]` e `regra[3:]`). Para usar mais sintomas, é preciso trocar esse 3.
> - **Os acentos do script chegaram corrompidos à pasta** (o texto tinha sido codificado duas vezes), e ele não rodava: a variável `condição` aparecia como `condiÃ§Ã£o`, e o Python recusa o caractere `§` num nome. O arquivo da pasta já foi corrigido.
>
> Guardar a base fora do código, como nessa planilha, é a ideia central de um SE: separar **o que o especialista sabe** (as regras) de **como raciocinar** (o motor). Assim, o especialista revisa e altera as regras sem mexer no programa. Com muitos sintomas, porém, listar todas as combinações não escala: com 6 sintomas seriam 2⁶ = 64 linhas. Por isso, SEs maiores escrevem regras que olham só os sintomas relevantes, como as da impressora da Unidade 4.

### Para fixar

<details>
<summary>1. Qual a diferença entre a base de conhecimento e o motor de inferência?</summary>

A base guarda o conhecimento do domínio: regras, fatos e heurísticas. O motor é o mecanismo de raciocínio: aplica as regras aos dados do caso e chega a uma conclusão. O motor não sabe nada sobre o domínio; quem sabe é a base.
</details>

<details>
<summary>2. "Treinar" um sistema especialista é o mesmo que treinar um modelo de aprendizado de máquina?</summary>

Não. Um modelo de aprendizado de máquina ajusta seus parâmetros sozinho a partir dos dados. Um SE só faz o que as regras dizem. "Treinar" um SE é testá-lo com casos reais e corrigir as regras à mão até as decisões ficarem corretas e consistentes.
</details>

<details>
<summary>3. Qual é a saída típica de um SE baseado em regras e a de uma rede neural?</summary>

A do SE é binária: o diagnóstico está presente (1) ou ausente (0). A da rede neural pode ser uma probabilidade contínua entre 0 e 1, útil quando há incerteza.
</details>

<details>
<summary>4. Para que serve o módulo explanador?</summary>

Para mostrar ao usuário por que o sistema chegou a uma conclusão, ou seja, quais regras foram usadas. Isso dá transparência e aumenta a confiança no sistema, como pede a Unidade 2.
</details>

<details>
<summary>5. Por que guardar a base de conhecimento num arquivo separado do código?</summary>

Para separar o conhecimento do raciocínio. As regras podem ser revisadas e atualizadas, inclusive pelo especialista, sem alterar o programa. O mesmo motor também pode ser reaproveitado em outro domínio.
</details>

<details>
<summary>6. No exemplo do automóvel, por que a mensagem "Nenhum problema identificado." nunca aparece?</summary>

Porque a planilha tem uma linha para cada uma das 8 combinações possíveis dos 3 sintomas. Qualquer combinação marcada encontra a sua linha, então sempre há um diagnóstico, nem que seja "Nenhum problema encontrado". A outra mensagem só apareceria se faltasse alguma combinação na planilha.
</details>

---

## Unidade 4: arquitetura de sistemas especialistas e lógica fuzzy

### Sistemas especialistas na Indústria 4.0

A unidade apresenta os SE como uma vertente da IA que imita a expertise humana em ambientes industriais complexos. Eles decidem a partir de regras escritas com cuidado e de conhecimento específico do domínio. Segundo o PDF, isso ajuda a automatizar processos, a decidir mais rápido e a operar com mais eficiência.

### A arquitetura em três camadas (p. 2)

| Camada | Papel |
|---|---|
| **Interface com o usuário** | Faz a interação humano-máquina: os especialistas fornecem entradas e entendem as saídas |
| **Motor de inferência** | O núcleo do sistema: processa as regras e faz as inferências |
| **Base de conhecimento** | Guarda as informações essenciais para as decisões: dados, regras e fatos |

### Os cinco componentes (pp. 3–6)

| Componente | Sigla no PDF | Papel |
|---|---|---|
| **Base de conhecimento** | BC | "Depósito vital" do conhecimento do domínio: fatos, regras e heurísticas. Alimenta o motor de inferência |
| **Motor de inferência** | MI | "Cérebro operacional": manipula e processa a base. Técnicas citadas: encadeamento para frente e para trás, lógica fuzzy e redes neurais |
| **Interface com o usuário** | IU | Gráfica ou em linha de comando. Facilita a entrada de dados e apresenta os resultados de forma compreensível |
| **Mecanismo de aquisição de conhecimento** | MAC | Adquire conhecimento novo e o incorpora à base, mantendo o SE útil quando o ambiente muda |
| **Sistema de explicação** | "SE" | Explica as razões das decisões. Dá transparência e aumenta a confiança do usuário |

**Atenção à sigla:** o PDF chama o sistema de explicação de "SE", a mesma sigla de sistema especialista. Neste resumo, SE é sempre sistema especialista, e o componente é chamado de **módulo de explicação**. É o mesmo "módulo explanador" da figura da Unidade 3.

> **Nota do resumo:** as unidades descrevem os componentes de jeitos diferentes. A Unidade 1 fala em duas partes (base e motor), e esta unidade, em três camadas e cinco componentes. As listas não se contradizem. Base, motor e interface formam o núcleo que toda consulta usa. A aquisição e a explicação são módulos de apoio: um mantém a base atualizada, o outro justifica as respostas.

### Exemplo: a base de conhecimento de uma impressora industrial (pp. 3–4)

| Sintoma | Descrição |
|---|---|
| S1 | Atolamento de papel |
| S2 | Mancha de tinta |
| S3 | Barulho anormal |
| S4 | Lentidão na impressão |
| S5 | Impressão não inicia |
| S6 | Papel sai sem impressão |

| Regra | SE | ENTÃO | Ação corretiva |
|---|---|---|---|
| 1 | S1 **e** S4 | D1: problema no mecanismo de alimentação de papel | Verificar e limpar o mecanismo de alimentação |
| 2 | S2 | D2: cartucho de tinta defeituoso | Substituir o cartucho |
| 3 | S3 **e** S5 | D3: rolamento danificado | Trocar o rolamento |

Quando um operador relata sintomas, o sistema consulta a base, identifica o diagnóstico mais provável e orienta a ação corretiva. A estrutura modular, com regras bem definidas, permite tratar vários problemas de manutenção da máquina.

> **Nota do resumo:** o exemplo é incompleto de propósito: tanto as regras quanto as ações terminam em "Etc.". Repare em dois casos:
> - O sintoma S6 não aparece em nenhuma regra.
> - Se o operador relatar só S1, nenhuma regra dispara, porque a regra 1 exige S1 **e** S4.
>
> Um SE real precisa tratar esses casos. Ele pode perguntar o que falta, como no encadeamento para trás, ou responder "sem diagnóstico".

### Encadeamento para frente e para trás

> **Nota do resumo:** o PDF só cita essas duas estratégias do motor de inferência. Na impressora, elas funcionam assim:
>
> | Estratégia | Ponto de partida | Na impressora |
> |---|---|---|
> | **Para frente** (*forward chaining*) | Os fatos conhecidos. O motor dispara as regras cujas condições são verdadeiras, e cada conclusão vira um fato novo, que pode disparar outras regras | O operador relata S1 e S4 → a regra 1 conclui D1 → a regra de ação conclui "limpar o mecanismo de alimentação" |
> | **Para trás** (*backward chaining*) | Uma hipótese. O motor procura as regras que a concluiriam e verifica as condições delas, perguntando o que não sabe | Hipótese D3 → a regra 3 exige S3 e S5 → o sistema pergunta: "há barulho anormal?" e "a impressão não inicia?" |
>
> O encadeamento para frente combina com monitoramento: os dados chegam dos sensores e o sistema reage. O encadeamento para trás combina com diagnóstico guiado: o sistema pergunta só o necessário para confirmar ou descartar uma hipótese. A disciplina [Sistemas Especialistas](../17-%20Sistemas%20Especialistas/resumo.md) aprofunda o tema.

### Código: a impressora com a base num arquivo à parte

> **Nota do resumo:** este exemplo junta a impressora do PDF com a proposta da Unidade 3, de guardar a base num arquivo. As regras 4 a 6 ligam cada diagnóstico à sua ação corretiva, para mostrar o encadeamento para frente: uma conclusão (D1) dispara outra regra (a ação A1).

A base de conhecimento fica no arquivo `regras.json`. Cada regra tem um identificador, uma lista de condições em `se` (todas precisam ser verdadeiras) e uma conclusão em `entao`:

```json
{
  "regras": [
    {"id": "R1", "se": ["S1", "S4"], "entao": "D1"},
    {"id": "R2", "se": ["S2"], "entao": "D2"},
    {"id": "R3", "se": ["S3", "S5"], "entao": "D3"},
    {"id": "R4", "se": ["D1"], "entao": "A1"},
    {"id": "R5", "se": ["D2"], "entao": "A2"},
    {"id": "R6", "se": ["D3"], "entao": "A3"}
  ],
  "descricoes": {
    "S1": "Atolamento de papel",
    "S2": "Mancha de tinta",
    "S3": "Barulho anormal",
    "S4": "Lentidão na impressão",
    "S5": "Impressão não inicia",
    "S6": "Papel sai sem impressão",
    "D1": "Problema no mecanismo de alimentação de papel",
    "D2": "Cartucho de tinta defeituoso",
    "D3": "Rolamento danificado",
    "A1": "Verificar e limpar o mecanismo de alimentação de papel",
    "A2": "Substituir o cartucho de tinta",
    "A3": "Trocar o rolamento danificado"
  }
}
```

O motor fica em `motor.py`, na mesma pasta:

```python
# Motor de inferência com encadeamento para frente (forward chaining).
# A base de conhecimento fica em regras.json, separada do código.
import json


def inferir(fatos, regras):
    # Repete até nenhuma regra nova disparar: cada conclusão vira um fato
    # novo e pode ativar outras regras (ex.: o diagnóstico D1 ativa a ação A1)
    fatos = set(fatos)
    explicacao = []  # módulo de explicação: guarda qual regra gerou cada conclusão
    mudou = True
    while mudou:
        mudou = False
        for r in regras:
            if set(r["se"]) <= fatos and r["entao"] not in fatos:
                fatos.add(r["entao"])
                explicacao.append((r["id"], r["se"], r["entao"]))
                mudou = True
    return explicacao


# Base de conhecimento: lida do arquivo, não escrita no código
with open("regras.json", encoding="utf-8") as f:
    base = json.load(f)

# Interface mínima: sintomas relatados pelo operador.
# Para perguntar ao usuário: relatados = input("Sintomas (ex.: S1 S4): ").split()
for relatados in (["S1", "S4"], ["S6"]):
    print("Sintomas:", relatados)
    passos = inferir(relatados, base["regras"])
    if not passos:
        print("  Sem conclusão: nenhuma regra cobre esses sintomas.")
    for regra, condicoes, conclusao in passos:
        print(f"  {regra} ({' E '.join(condicoes)}) -> {conclusao}: {base['descricoes'][conclusao]}")
```

Saída:

```text
Sintomas: ['S1', 'S4']
  R1 (S1 E S4) -> D1: Problema no mecanismo de alimentação de papel
  R4 (D1) -> A1: Verificar e limpar o mecanismo de alimentação de papel
Sintomas: ['S6']
  Sem conclusão: nenhuma regra cobre esses sintomas.
```

Cada parte do código corresponde a um componente:

- `regras.json` é a **base de conhecimento**;
- `inferir` é o **motor de inferência**;
- a lista `explicacao` é o **módulo de explicação**;
- os `print` (ou o `input`) são a **interface**;
- editar o JSON faz o papel da **aquisição de conhecimento**.

Para testar a separação, invente uma regra para S6 no JSON, como "S6 → cartucho vazio", e veja o motor usá-la sem nenhuma mudança no código.

### Lógica fuzzy (pp. 4–6)

- A **lógica clássica** (booleana) só aceita verdadeiro ou falso: 1 ou 0.
- A **lógica fuzzy** (difusa) aceita **graus de verdade** entre 0 e 1. Ela serve para situações em que a fronteira entre verdadeiro e falso é imprecisa, e é usada em sistemas de controle, IA e tomada de decisões.

O PDF monta um motor de inferência fuzzy para a impressora:

1. **Variáveis linguísticas:**
   - entradas: velocidade do motor (baixa, média, alta) e qualidade da impressão (baixa, média, alta);
   - saída: probabilidade de problema no mecanismo de alimentação de papel (baixa, média, alta).
2. **Conjuntos difusos:** cada termo, como "velocidade alta", é um conjunto difuso que representa a incerteza da medida.
3. **Regra:** SE a velocidade é alta E a qualidade é baixa, ENTÃO a probabilidade de problema é alta.
4. **Inferência:** o motor avalia as regras, calcula quanto cada uma contribui para os conjuntos de saída e combina esses conjuntos numa resposta nítida, ou seja, um número.

Os benefícios citados são três: lidar com incerteza e imprecisão nos dados, modelar o conhecimento do especialista em termos linguísticos e adaptar-se a diferentes condições de operação.

> **Nota do resumo:** um exemplo numérico com a impressora. As funções de pertinência e duas das regras foram criadas para o exemplo; só a primeira regra é do PDF.
>
> | Variável | baixa | média | alta |
> |---|---|---|---|
> | Velocidade do motor (0–100 %) | 1 até 20 %, cai até 0 em 50 % | triângulo 20–50–80 % | sobe a partir de 50 %, vale 1 a partir de 80 % |
> | Qualidade da impressão (0–10) | 1 até 2, cai até 0 em 5 | triângulo 2–5–8 | sobe a partir de 5, vale 1 a partir de 8 |
>
> Entrada: velocidade de 70 % e qualidade 3.
>
> 1. **Fuzzificação:**
>    - a velocidade de 70 % é "média" com grau 0,33 e "alta" com grau 0,67;
>    - a qualidade 3 é "baixa" com grau 0,67 e "média" com grau 0,33.
> 2. **Regras.** O E vira o mínimo dos graus:
>    - velocidade alta E qualidade baixa → probabilidade alta: mín(0,67; 0,67) = **0,67** (regra do PDF);
>    - velocidade média E qualidade média → probabilidade média: mín(0,33; 0,33) = **0,33**;
>    - qualidade alta → probabilidade baixa: **0**.
> 3. **Defuzzificação:** com os centros da saída em 10 % (baixa), 50 % (média) e 90 % (alta), a média ponderada pela força das regras é (0,67 × 90 + 0,33 × 50) ÷ (0,67 + 0,33) = **76,7 %**.
>
> Essa média dos centros é uma simplificação do método do centro de gravidade, o mais comum. Com lógica clássica, 70 % seria "alta" ou "não alta", e a resposta pularia de um valor para outro num limiar. Com fuzzy, ela muda aos poucos conforme a entrada.

O mesmo exemplo em Python, sem bibliotecas:

```python
# Inferência fuzzy do exemplo da impressora (Unidade 4), sem bibliotecas.

def tri(x, a, b, c):
    # Pertinência triangular: 0 em a, sobe até 1 em b, volta a 0 em c
    if x <= a or x >= c:
        return 0.0
    return (x - a) / (b - a) if x < b else (c - x) / (c - b)


def trap(x, a, b, c, d):
    # Pertinência trapezoidal: sobe de a até b, fica em 1 até c, desce até d
    if x < a or x > d:
        return 0.0
    if b <= x <= c:
        return 1.0
    return (x - a) / (b - a) if x < b else (d - x) / (d - c)


def prob_problema_alimentacao(vel, qual):
    # 1) Fuzzificação: velocidade do motor em % e qualidade da impressão de 0 a 10
    v = {"baixa": trap(vel, 0, 0, 20, 50), "media": tri(vel, 20, 50, 80), "alta": trap(vel, 50, 80, 100, 100)}
    q = {"baixa": trap(qual, 0, 0, 2, 5), "media": tri(qual, 2, 5, 8), "alta": trap(qual, 5, 8, 10, 10)}
    # 2) Regras: o E vira mínimo; cada regra aponta para um termo da saída
    forca = {
        "alta": min(v["alta"], q["baixa"]),    # regra do PDF
        "media": min(v["media"], q["media"]),  # regra criada para o exemplo
        "baixa": q["alta"],                    # regra criada para o exemplo
    }
    # 3) Defuzzificação simplificada: média dos centros dos termos, ponderada pela força
    centro = {"baixa": 10, "media": 50, "alta": 90}
    soma = sum(forca.values())
    if soma == 0:
        return None  # nenhuma regra disparou
    return sum(forca[t] * centro[t] for t in forca) / soma


print(round(prob_problema_alimentacao(70, 3), 1))  # velocidade 70 %, qualidade 3
print(round(prob_problema_alimentacao(40, 9), 1))  # velocidade 40 %, qualidade 9
```

A saída é `76.7` e `10.0`. No segundo caso, a qualidade 9 é totalmente "alta", e só a terceira regra dispara.

### Atividade somativa

O enunciado pede um sistema especialista para **diagnóstico e manutenção de um equipamento industrial**, como um robô, um motor elétrico ou um sensor:

1. escolher o equipamento;
2. definir pelo menos **seis sintomas** ou indicadores de desempenho;
3. criar uma base de conhecimento com pelo menos **três diagnósticos**, cada um associado aos seus sintomas;
4. implementar o SE em Python, com lógica de regras e inferência, dando diagnósticos e recomendações de manutenção;
5. documentar o código, explicando a lógica do sistema;
6. entregar o código-fonte, a base de conhecimento e um relatório breve com o equipamento, os sintomas, os diagnósticos e os resultados dos testes.

> **Nota do resumo:** os dois exemplos de código servem de ponto de partida, e cada um tem uma qualidade que falta ao outro.
> - O da Unidade 3 lê a base de uma planilha e tem interface gráfica, mas lista todas as combinações de sintomas e não explica as conclusões.
> - O da impressora, acima, usa regras que olham só os sintomas relevantes, encadeia o diagnóstico com a ação de manutenção e mostra as regras usadas.
>
> Com seis sintomas, uma tabela com todas as combinações teria 64 linhas, então o formato de regras da impressora escala melhor.

A solução está no repositório IA, em [sistemas especialistas/diagnostico-motor-inducao](https://github.com/marcospontoexe/IA/tree/main/sistemas%20especialistas/diagnostico-motor-inducao), com a documentação no [README.md](https://github.com/marcospontoexe/IA/blob/main/sistemas%20especialistas/diagnostico-motor-inducao/README.md). O equipamento é um motor de indução trifásico de 30 kW que aciona uma bomba centrífuga. A solução segue o formato da impressora, com as regras num arquivo à parte:

- A base, [base_conhecimento.json](https://github.com/marcospontoexe/IA/blob/main/sistemas%20especialistas/diagnostico-motor-inducao/base_conhecimento.json), tem 13 sintomas, 7 diagnósticos, 9 ações de manutenção e 19 regras. Alguns limites dos sintomas vêm de normas técnicas; os outros são regras práticas ou valores adotados no trabalho. A base registra a origem de cada um.
- O motor de inferência, em [sistema_especialista.py](https://github.com/marcospontoexe/IA/blob/main/sistemas%20especialistas/diagnostico-motor-inducao/sistema_especialista.py), faz encadeamento para frente e aceita leituras desconhecidas. Quando falta um dado, ele lista as hipóteses e diz o que medir, e cada conclusão vem com a regra que a gerou.
- Uma das ações, a **A9**, recomenda ao operador parar o motor assim que possível quando a vibração radial passa de 4,5 mm/s, o início da zona D da norma ISO 10816-3, em que a vibração já pode causar dano. A Unidade 7 volta a ela.
- O [testes.py](https://github.com/marcospontoexe/IA/blob/main/sistemas%20especialistas/diagnostico-motor-inducao/testes.py) roda 13 casos de diagnóstico e 3 verificações da base e das leituras, e todos passam.

Os números vêm da contagem das seções do JSON e da saída de `python testes.py` ("13 de 13 passaram"), conferidas em 2026-11-22.

### Para fixar

<details>
<summary>1. Quais são as três camadas de um sistema especialista e o que cada uma faz?</summary>

A interface com o usuário faz a interação: recebe as entradas e mostra as saídas. O motor de inferência processa as regras e tira as conclusões. A base de conhecimento guarda os dados, as regras e os fatos do domínio.
</details>

<details>
<summary>2. Que componente mantém o sistema útil quando o ambiente muda?</summary>

O mecanismo de aquisição de conhecimento (MAC), que adquire conhecimento novo e o incorpora à base.
</details>

<details>
<summary>3. O operador da impressora relata só "atolamento de papel" (S1). O que acontece?</summary>

Nenhuma regra dispara, porque a regra 1 exige S1 e S4. No encadeamento para frente, o sistema não conclui nada. No encadeamento para trás, ele poderia levantar a hipótese D1 e perguntar ao operador se há lentidão na impressão (S4).
</details>

<details>
<summary>4. Qual a diferença entre encadeamento para frente e para trás?</summary>

Para frente, o motor parte dos fatos e dispara as regras até não ter mais o que concluir. Para trás, parte de uma hipótese e procura os fatos que a confirmariam, perguntando o que não sabe. O primeiro combina com monitoramento; o segundo, com diagnóstico guiado.
</details>

<details>
<summary>5. Qual a diferença entre a lógica clássica e a fuzzy? Dê um exemplo com a velocidade do motor.</summary>

Na clássica, a velocidade é "alta" ou "não alta": um limiar, como 75 %, separa as duas respostas. Na fuzzy, 70 % pode ser "alta" com grau 0,67 e "média" com grau 0,33 ao mesmo tempo, e a conclusão muda aos poucos conforme a velocidade sobe.
</details>

<details>
<summary>6. Por que o módulo de explicação aumenta a confiança no sistema?</summary>

Porque mostra quais regras levaram à decisão. O operador pode conferir o raciocínio, perceber uma regra errada e decidir se segue a recomendação. É a transparência e a prestação de contas da Unidade 2.
</details>

---

## Unidade 5: aprendizado de máquina e árvore de decisão

### Fundamentos

**Aprendizado de máquina** (ML, do inglês *machine learning*) é a capacidade de algoritmos aprenderem padrões e tomarem decisões a partir de dados. O PDF apresenta quatro técnicas:

| Técnica | O que faz | Uso industrial citado |
|---|---|---|
| **Classificação** | Atribui categorias aos dados identificando padrões | Identificar defeitos em produtos, otimizar a produção, melhorar a qualidade final |
| **Regressão** | Prevê valores contínuos, para análises preditivas | Previsão de demanda, otimização de estoques, planejamento da produção |
| **Aprendizado não supervisionado** | Encontra padrões em dados sem rótulo, por exemplo com agrupamento | Segmentar clientes, produtos ou processos |
| **Aprendizado supervisionado: árvore de decisão** | Gera modelos cujas decisões são fáceis de entender | Análise de riscos e tomada de decisão transparente |

> **Nota do resumo:** o PDF define classificação como atribuir categorias "sem orientação explícita". Isso soa como aprendizado não supervisionado, mas a leitura certa é "sem regras programadas à mão". A classificação é **supervisionada**: aprende com exemplos que já têm a resposta.
>
> - **Supervisionado:** cada exemplo traz a resposta certa (o rótulo). O modelo aprende a prever a resposta a partir das outras variáveis.
>   - **Classificação:** a resposta é uma categoria, como precisa ou não de manutenção, ou peça boa ou defeituosa.
>   - **Regressão:** a resposta é um número, como a demanda do mês ou os dias até a falha.
> - **Não supervisionado:** não há resposta. O modelo procura estrutura nos dados, como grupos de máquinas com comportamento parecido. Um algoritmo de agrupamento comum é o k-means, que volta na Unidade 6 agrupando pixels.

### Árvore de decisão e variável de resposta (p. 3)

- No aprendizado supervisionado, é preciso escolher uma **variável de resposta** (ou variável rotulada) entre as colunas da base.
- Exemplo do PDF: para analisar a influência das variáveis A, B e C sobre D, D é a variável de resposta.
- O algoritmo usa todas as outras colunas como **variáveis preditoras** e descobre a influência delas sobre a resposta.

> **Nota do resumo:** como a árvore escolhe as perguntas. Imagine 8 aquecedores (números inventados): 4 precisaram de manutenção (YES) e 4 não (NO).
>
> - A incerteza do grupo é medida pela **entropia**: H = −Σ p · log₂ p. Com metade YES e metade NO, H = 1, a incerteza máxima.
> - Testando a pergunta "o aquecedor é anterior a 1995?":
>   - de um lado ficam 3 YES e 1 NO;
>   - do outro, 1 YES e 3 NO;
>   - cada lado tem entropia −(0,75 · log₂ 0,75 + 0,25 · log₂ 0,25) ≈ 0,81.
> - O **ganho de informação** é a entropia de antes menos a média das entropias de depois, ponderada pelo tamanho de cada lado: 1 − (0,5 × 0,81 + 0,5 × 0,81) = **0,19**. Uma pergunta que separasse os YES dos NO perfeitamente teria ganho 1.
>
> A árvore testa todas as perguntas possíveis, escolhe a de maior ganho e repete o processo em cada ramo.
>
> O RapidMiner usa por padrão o **gain ratio**, que divide o ganho pela "informação da própria divisão". Isso penaliza colunas com muitos valores diferentes. Um número de série único por máquina, por exemplo, separaria tudo perfeitamente sem prever nada sobre máquinas novas.

### O RapidMiner e a base HeatingSystem (pp. 3–10)

A ferramenta é o **RapidMiner Studio**, que o PDF escreve "RapidMinder" na p. 3. O download fica em rapidminer.com/get-started, com uma conta gratuita.

> **Nota do resumo:** o RapidMiner foi comprado pela Altair e hoje se chama Altair AI Studio, então esse link pode não funcionar mais.

A base é o arquivo [HeatingSystem.csv](HeatingSystem.csv), que o passo 3 chama de `HeatingSystemIA.csv`. As capturas do PDF mostram uma versão traduzida dele: as mesmas 5.389 linhas, na mesma ordem, com os nomes das colunas em português. O arquivo da pasta usa ponto e vírgula como separador e tem as colunas em inglês:

| Coluna no arquivo | Nas capturas do PDF | Conteúdo |
|---|---|---|
| `Maintenance` | `MANUTENCAO` | YES ou NO (SIM ou NAO nas capturas): a variável de resposta |
| `HS` | `AQUECEDOR` | Modelo do aquecedor: 1 a 5 (HS1 a HS5 nas capturas) |
| `HS_Year` | `ANO_AQUECEDOR` | Ano do aquecedor, de 1980 a 2007 |
| `Boiler` | `CALDEIRA` | Modelo da caldeira: 1 a 4 (B1 a B4 nas capturas) |
| `Boiler_Year` | `ANO_CALDEIRA` | Ano da caldeira, de 1979 a 2008 |

Nas capturas, `AQUECEDOR` e `CALDEIRA` são do tipo "polinominal", o nome que o RapidMiner dá a uma coluna categórica. No arquivo da pasta, `HS` e `Boiler` são números.

**Importação em 9 passos:**

1. Clicar em *Import Data*.
2. Escolher *My Computer*.
3. Selecionar o arquivo e clicar em *Next*.
4. Clicar em *Next* de novo.
5. Na engrenagem da coluna de manutenção (`MANUTENCAO` nas capturas, `Maintenance` no arquivo da pasta), escolher *Change Role*.
6. Escolher *label* e clicar em *OK*.
7. Conferir que a coluna ficou verde e clicar em *Next*.
8. Escolher *Local Repository* e clicar em *Finish*.
9. Fechar a janela do *ExampleSet* e abrir a aba *Design*.

A **montagem do processo** que gera a árvore só aparece na videoaula.

> **Nota do resumo:** ao importar o arquivo da pasta, o RapidMiner vai ler `HS` e `Boiler` como inteiros, e a árvore vai tratá-los como quantidades ("HS ≤ 2,5"), embora sejam só códigos de modelo. Para ficar igual às capturas, use *Change Type → polynominal* nessas duas colunas, no mesmo menu do passo 5.

> **Nota do resumo:** o que há nos dados, calculado com o pandas sobre as 5.389 linhas do arquivo da pasta. A taxa de YES de um grupo é o número de linhas YES dividido pelo total de linhas do grupo.
> - 78,5 % das linhas são NO e 21,5 % são YES. Responder sempre NO já acerta 78,5 %.
> - O aquecedor **HS2** precisou de manutenção em 41 % dos casos, contra 16 % a 18 % dos outros modelos. Os aquecedores fabricados **entre 1991 e 1995** também se destacam, com 40,5 %.
> - A base é muito repetitiva. Só há 257 combinações diferentes dos quatro atributos, e 231 delas aparecem ora com YES, ora com NO: linhas idênticas nos quatro atributos às vezes precisaram de manutenção e às vezes não. Por isso **nenhum modelo passa de 81,4 % de acurácia** com essas colunas. Esse teto supõe o melhor caso: em cada combinação, o modelo responde a classe mais frequente. A soma desses acertos, dividida pelas 5.389 linhas, dá 81,4 %. A informação que decidiria os outros casos não está na base.

> **Nota do resumo:** um processo mínimo no RapidMiner é:
> 1. Arrastar a base importada do repositório para a área de processo (no PDF, ela se chama HeatingSystemIA). Ela vira um operador *Retrieve*.
> 2. Ligá-lo a um operador *Decision Tree*.
> 3. Ligar a saída do modelo ao resultado e executar.
>
> Para medir o desempenho, entram os operadores *Split Data* ou *Cross Validation*, *Apply Model* e *Performance*.

### Os parâmetros da árvore (p. 11)

A conclusão destaca três parâmetros: **Maximal Depth**, **Minimal Gain** e **Minimal Leaf Size**.

> **Nota do resumo:** o PDF só cita os parâmetros. Os três limitam o crescimento da árvore:
>
> | Parâmetro | O que limita | Efeito |
> |---|---|---|
> | Maximal Depth | O número máximo de níveis de perguntas | Uma árvore profunda demais decora os dados de treino (**sobreajuste**). Uma rasa demais não aprende o padrão (**subajuste**) |
> | Minimal Gain | O ganho mínimo para aceitar uma divisão | Um valor alto descarta divisões pouco úteis e deixa a árvore menor |
> | Minimal Leaf Size | O número mínimo de exemplos em cada folha | Evita folhas baseadas em um ou dois casos, que costumam ser ruído |

### Código: a mesma árvore em Python

> **Nota do resumo:** o código abaixo refaz a atividade com o scikit-learn e o arquivo da pasta, usando parâmetros equivalentes aos do RapidMiner. Como o scikit-learn não tem o gain ratio, a árvore pode não bater exatamente com a do RapidMiner. Rode-o na pasta onde está o `HeatingSystem.csv`.

```python
# Árvore de decisão da Unidade 5 em Python, com o HeatingSystem.csv da pasta da disciplina
import pandas as pd
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text

df = pd.read_csv("HeatingSystem.csv", sep=";")
# HS e Boiler são códigos de modelo, não quantidades: viram categorias (HS1, B1...), como nas capturas do PDF
df["HS"] = "HS" + df["HS"].astype(str)
df["Boiler"] = "B" + df["Boiler"].astype(str)
y = df["Maintenance"]                               # variável de resposta (o "label" do RapidMiner)
X = pd.get_dummies(df.drop(columns="Maintenance"))   # cada modelo vira uma coluna 0/1 (HS_HS2, Boiler_B1...)
print(y.value_counts(normalize=True).round(3))       # proporção de NO e YES: a base de comparação

# Separa 30% dos dados para testar a árvore com exemplos que ela não viu
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)

arvore = DecisionTreeClassifier(
    criterion="entropy",         # o mais próximo do gain_ratio, padrão do RapidMiner
    max_depth=4,                 # Maximal Depth
    min_impurity_decrease=0.01,  # parecido com Minimal Gain
    min_samples_leaf=2,          # Minimal Leaf Size
    random_state=42,
)
arvore.fit(X_tr, y_tr)
print(export_text(arvore, feature_names=list(X.columns)))   # a árvore escrita como regras SE-ENTÃO
print(classification_report(y_te, arvore.predict(X_te)))    # acurácia e acerto por classe (YES e NO)
```

A árvore aprendida:

```text
|--- HS_HS2 <= 0.50
|   |--- class: NO
|--- HS_HS2 >  0.50
|   |--- HS_Year <= 1993.50
|   |   |--- class: NO
|   |--- HS_Year >  1993.50
|   |   |--- HS_Year <= 1996.50
|   |   |   |--- class: YES
|   |   |--- HS_Year >  1996.50
|   |   |   |--- class: NO
```

`HS_HS2 <= 0.50` quer dizer "o aquecedor não é HS2". Lida como regra, a árvore diz: **SE o aquecedor é HS2 E foi fabricado entre 1994 e 1996, ENTÃO manutenção = YES**; em todos os outros casos, NO. Ela usou os dois sinais que a análise dos dados mostrou: o modelo HS2 e os aquecedores de meados da década de 1990.

Nos 30 % de teste, o resultado foi:

| Medida | Valor |
|---|---|
| Acurácia | 80,3 %, contra 78,5 % de responder sempre NO |
| Casos YES encontrados (*recall*) | 24 % dos aquecedores que precisaram de manutenção |
| Acerto quando a árvore diz YES (*precisão*) | 60 % |

Fonte: o código acima, nos 1.617 aquecedores separados para teste. O `classification_report` mostra os valores com duas casas (0.80, 0.24 e 0.60); a acurácia com uma casa, 80,3 %, vem de `arvore.score(X_te, y_te)`. O *recall* é o número de YES que a árvore acertou dividido pelo total de YES do teste (348). A precisão é o número de acertos dividido pelo total de vezes que ela disse YES.

Três lições para tirar dos números:

- **A proporção de NO e YES é a base de comparação.** A árvore ganha menos de 2 pontos sobre o "sempre NO" e deixa passar 3 em cada 4 casos de manutenção. Não é defeito do código: o teto da base é 81,4 %. Numa fábrica, deixar passar a maioria das falhas seria grave, por isso a acurácia sozinha engana. As métricas que medem isso estão no [resumo de Computação Forense](../26-IA%20Aplicada%20%C3%A0%20Computa%C3%A7%C3%A3o%20Forense/resumo.md), na Unidade 7.
- **O sobreajuste aparece na prática.** Com os mesmos dados, uma árvore sem limite de profundidade nem ganho mínimo cresce muito e piora no teste:

  | Árvore | Folhas | Acurácia no treino | Acurácia no teste |
  |---|---|---|---|
  | Com `max_depth=4` e `min_impurity_decrease=0.01` | 4 | 81,7 % | 80,3 % |
  | Sem esses dois limites | 247 | 82,0 % | 79,5 % |

  Fonte: o mesmo código, com e sem os dois parâmetros. As folhas vêm de `arvore.get_n_leaves()`, e as acurácias, de `arvore.score` nos dados de treino e de teste.

  A árvore grande decorou combinações que não se repetem no teste. É o efeito que Maximal Depth, Minimal Gain e Minimal Leaf Size evitam.
- **A árvore impressa é um conjunto de regras SE–ENTÃO.** Cada caminho da raiz até uma folha é uma regra, como a do HS2 acima. Uma árvore de decisão é um sistema especialista cujas regras foram aprendidas dos dados, em vez de ditadas por um especialista. Essa é a ponte entre as Unidades 3–4 e esta.

### Para fixar

<details>
<summary>1. Na base HeatingSystem, qual é a variável de resposta e quais são as preditoras?</summary>

A resposta é `Maintenance` (YES ou NO), marcada como *label* no RapidMiner. As preditoras são `HS`, `HS_Year`, `Boiler` e `Boiler_Year`. Nas capturas do PDF, as mesmas colunas se chamam `MANUTENCAO`, `AQUECEDOR`, `ANO_AQUECEDOR`, `CALDEIRA` e `ANO_CALDEIRA`.
</details>

<details>
<summary>2. Prever se um aquecedor vai precisar de manutenção é classificação ou regressão? E prever quantos dias faltam até a falha?</summary>

O primeiro é classificação, porque a resposta é uma categoria (YES/NO). O segundo é regressão, porque a resposta é um número contínuo.
</details>

<details>
<summary>3. Por que a árvore de decisão é considerada transparente?</summary>

Porque dá para ler o caminho de perguntas que levou a cada resposta. Cada caminho é uma regra SE–ENTÃO que uma pessoa entende e pode conferir, o que ajuda na análise de riscos e na prestação de contas.
</details>

<details>
<summary>4. O que acontece se Maximal Depth for alto demais?</summary>

A árvore cresce até separar quase todos os exemplos de treino, inclusive o ruído. Ela decora os dados (sobreajuste) e erra mais com dados novos. Minimal Gain e Minimal Leaf Size ajudam a evitar isso.
</details>

<details>
<summary>5. Na base HeatingSystem, 78,5 % das linhas são NO. A árvore com 80,3 % de acurácia é boa?</summary>

Só um pouco melhor que responder sempre NO, que já acerta 78,5 %. E ela encontra só 24 % dos aquecedores que precisaram de manutenção, justamente os casos que importam. A acurácia sozinha esconde isso: é preciso olhar o acerto em cada classe.
</details>

<details>
<summary>6. Qual a diferença entre ganho de informação e gain ratio?</summary>

O ganho de informação mede quanto a pergunta reduz a incerteza. O gain ratio divide esse ganho pela informação da própria divisão, penalizando colunas com muitos valores diferentes, que separam bem os dados de treino sem ajudar a prever.
</details>

<details>
<summary>7. Por que nenhum modelo passa de 81,4 % de acurácia na base HeatingSystem?</summary>

Porque aquecedores com exatamente os mesmos atributos (modelo, ano, caldeira e ano da caldeira) às vezes precisaram de manutenção e às vezes não. Para esses casos, qualquer modelo dá a mesma resposta e erra uma parte deles. Melhorar exigiria colunas novas, como horas de uso ou histórico de falhas, e não um algoritmo mais sofisticado.
</details>

---

## Unidade 6: visão computacional e processamento de imagens

**Visão computacional** é o campo que dá aos computadores a capacidade de interpretar informações visuais. Ela combina processamento de imagens, aprendizado de máquina e geometria para que as máquinas "vejam" o mundo.

### A imagem digital (pp. 2–3)

- Uma imagem é uma **matriz de pixels**, organizados em linhas e colunas.
- Cada pixel guarda valores numéricos de **cor** e **intensidade**:
  - **cor:** nas imagens coloridas, costuma vir no formato **RGB**, a combinação de intensidades de vermelho, verde e azul;
  - **intensidade:** o brilho. Numa imagem em escala de cinza, vai do preto (mínima) ao branco (máxima). Numa colorida, cada canal tem a sua.
- **Resolução** é a quantidade de pixels. Mais pixels dão uma imagem mais nítida e detalhada.
- Formatos comuns:
  - **JPEG:** fotografias e transições suaves de cor;
  - **PNG:** áreas de cor sólida e transparência;
  - **GIF:** animações e imagens com poucas cores.

> **Nota do resumo:** alguns números ajudam.
> - Com 8 bits por canal, cada valor vai de **0 a 255**. Um pixel cinza tem 1 valor, e um colorido tem 3.
> - Uma imagem Full HD (1920 × 1080) tem 2.073.600 pixels, ou cerca de 6,2 milhões de números em RGB.
> - O OpenCV carrega os canais na ordem **BGR**, não RGB. É uma fonte clássica de cores trocadas.
> - O JPEG comprime **com perdas**, e os artefatos da compressão podem parecer defeitos numa inspeção. O PNG não perde informação.

### Pré-processamento (pp. 3–4)

O pré-processamento melhora a qualidade da imagem antes da análise. O PDF o divide em dois grupos:

| Objetivo | Técnica | Para quê |
|---|---|---|
| Remover ruído | Filtro de média | Suaviza variações abruptas |
| Suavizar | Filtros gaussiano e de mediana | Reduz detalhes finos, preservando as características essenciais |
| Realçar detalhes | Filtro laplaciano | Evidencia bordas e detalhes |
| Detectar bordas | Sobel, Canny e operadores de gradiente | Identifica as bordas com precisão |

As ferramentas citadas são o **OpenCV** e o **scikit-image**. O primeiro exemplo, `OpenCV_S6.py`, mostra a imagem original, a suavizada e a realçada. Ele exige instalar o OpenCV com `!pip install opencv-python` no console do Spyder.

> **Nota do resumo:** como um filtro funciona. Uma matriz pequena, o **kernel**, desliza sobre a imagem, e cada pixel é trocado pela soma ponderada dos vizinhos. Essa operação é a **convolução**.
>
> - **Média 3 × 3:** os 9 pesos valem 1/9. Cada pixel vira a média da vizinhança.
> - **Gaussiano:** o centro pesa mais que as bordas da vizinhança. Suaviza de forma mais natural que a média.
> - **Mediana:** não é uma convolução. O pixel vira a mediana da vizinhança. Com os vizinhos [10, 12, 255, 11, 13], em que 255 é ruído, a média dá 60,2 e espalha o ruído, enquanto a mediana dá 12 e o elimina. Por isso a mediana é a melhor contra ruído "sal e pimenta" (pixels brancos e pretos soltos), e ainda mantém as bordas nítidas.
> - **Sobel:** o kernel horizontal `[[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]` mede a variação da esquerda para a direita. Numa região escura à esquerda (50) e clara à direita (200), ele dá 150 + 300 + 150 = **600**: há uma borda vertical ali. Numa região uniforme, dá **0**.
> - **Laplaciano:** o kernel `[[0, 1, 0], [1, -4, 1], [0, 1, 0]]` mede a segunda derivada e responde a bordas em todas as direções. É muito sensível a ruído, por isso se suaviza a imagem antes.
> - **Canny:** combina quatro etapas:
>   1. suaviza com um filtro gaussiano;
>   2. calcula o gradiente com Sobel;
>   3. afina as bordas para 1 pixel de largura;
>   4. aplica dois limiares: as bordas fortes ficam, e as fracas só ficam se estiverem ligadas a uma forte.
>
>   O resultado são bordas finas e contínuas.

### Transformações (p. 7)

- **Rotação e escala:** transformações geométricas que mudam a orientação e o tamanho da imagem.
- **Transformações de cor:** ajustam o espaço de cores para tornar certos detalhes mais visíveis.

O script `OpenCV2_S6.py` mostra cinco imagens: original, rotacionada, redimensionada, em cinza e equalizada.

> **Nota do resumo:** o **histograma** conta quantos pixels há em cada tom. Numa imagem escura, os tons ficam amontoados numa faixa estreita. A **equalização** redistribui os tons pela faixa toda (0 a 255) e aumenta o contraste. É útil quando a iluminação da linha de produção é ruim.

### Segmentação (pp. 7–8)

Segmentar é dividir a imagem em regiões, por exemplo separar a peça do fundo.

- **Limiarização** (*thresholding*): escolhe-se um valor limite, e cada pixel vai para uma de duas categorias, conforme sua intensidade seja maior ou menor que o limite. Funciona bem quando o objeto e o fundo têm intensidades bem diferentes (script `OpenCV3_S6.py`).
- **Agrupamento** (*clustering*): agrupa pixels semelhantes em regiões. O algoritmo **k-means** cria k grupos, com k definido antes, e cada pixel vai para o grupo de centro mais próximo (script `OpenCV4_S6.py`).

> **Nota do resumo:**
> - O **método de Otsu** escolhe o limiar sozinho: testa os valores possíveis e fica com o que melhor separa os dois grupos de tons do histograma. Na indústria, ele separa uma peça escura de uma esteira clara, e daí dá para contar as peças ou medir a área de cada uma.
> - No k-means de imagens, cada pixel vira um ponto no espaço (B, G, R), e os grupos são as cores dominantes. É o mesmo agrupamento não supervisionado da Unidade 5, aplicado a pixels.

### Extração de características (p. 8)

- **Descritores de textura e forma** quantificam a aparência de regiões da imagem: padrões de repetição, suavidade, rugosidade. O PDF cita o **HOG** (histograma de gradientes orientados), a **GLCM** (matriz de coocorrência de níveis de cinza) e a **transformada wavelet**. O script `OpenCV5_S6.py` usa o HOG.
- **Pontos de interesse** são locais marcantes da imagem: cantos, bordas, regiões únicas. O algoritmo **SIFT** encontra esses pontos e é robusto a rotação e mudança de escala. O script `OpenCV6_S6.py` usa o SIFT.

> **Nota do resumo:** o que cada descritor captura.
>
> | Descritor | Como funciona | Exemplo industrial |
> |---|---|---|
> | **HOG** | Divide a imagem em células e faz, em cada uma, um histograma das direções das bordas. Descreve sobretudo **forma** e contorno, embora o PDF o liste entre os de textura. Ficou famoso na detecção de pedestres (Dalal e Triggs, 2005) | Reconhecer o formato de uma peça |
> | **GLCM** | Conta com que frequência pares de tons aparecem lado a lado. Dela saem medidas de **textura**, como contraste e homogeneidade | Distinguir uma chapa lisa de uma riscada ou corroída |
> | **Wavelet** | Decompõe a imagem em várias escalas, do detalhe fino ao contorno geral | Achar defeitos pequenos em superfícies com textura regular, como tecidos |
> | **SIFT** | Acha pontos que continuam reconhecíveis com a imagem girada ou ampliada, e descreve cada um com 128 números | Localizar uma peça que chega em qualquer posição; comparar com uma imagem de referência |

### O pipeline clássico de visão computacional

> **Nota do resumo:** as técnicas da unidade formam uma sequência:
>
> ```text
> aquisição → pré-processamento → segmentação → extração de características → classificação → decisão
> (câmera)    (filtros, bordas)    (Otsu, k-means)  (HOG, GLCM, SIFT)       (ML, Unidade 5)
> ```
>
> No pipeline clássico, as características são escolhidas por pessoas: alguém decide que HOG ou GLCM descrevem bem o defeito. Numa **rede neural convolucional** (Unidade 8), a própria rede aprende quais filtros usar. Essa é a "integração com aprendizado de máquina" que a conclusão da unidade menciona.

### Aplicações e estudos de caso

A seção "3. Aplicações práticas e estudos de caso" (p. 8) é só um título. A conclusão cita um estudo de caso em reconhecimento de imagens, que deve estar na videoaula.

### Código: as técnicas da unidade num só script

> **Nota do resumo:** este script reproduz o que fazem os seis scripts `OpenCV*_S6.py` da disciplina, que não estão na pasta. Ele foi testado no seu Anaconda, com o OpenCV 5.0 e uma imagem sintética.
>
> No OpenCV 5, o HOG saiu do pacote principal. Por isso o script calcula o HOG e a GLCM com o **scikit-image**, que a unidade também cita. O OpenCV e o scikit-image já estão no seu Anaconda. Antes de rodar, só falta salvar uma imagem chamada `peca.jpg` na pasta do script.

```python
# Reproduz, num só arquivo, as técnicas dos scripts OpenCV*_S6.py da Unidade 6.
# Requer o OpenCV e o scikit-image (pip install opencv-python scikit-image); os dois já estão no Anaconda.
import cv2
import numpy as np

img = cv2.imread("peca.jpg")  # atenção: o OpenCV lê os canais na ordem BGR, não RGB
if img is None:
    raise SystemExit("Salve uma imagem chamada peca.jpg na pasta do script.")
cinza = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 1) Pré-processamento: suavização e realce (OpenCV_S6.py)
media = cv2.blur(cinza, (5, 5))                # filtro de média 5x5
gauss = cv2.GaussianBlur(cinza, (5, 5), 0)     # filtro gaussiano: o centro pesa mais
mediana = cv2.medianBlur(cinza, 5)             # filtro de mediana: bom contra ruído "sal e pimenta"
lap = cv2.convertScaleAbs(cv2.Laplacian(gauss, cv2.CV_64F))                # realce com laplaciano
sobel_x = cv2.convertScaleAbs(cv2.Sobel(gauss, cv2.CV_64F, 1, 0, ksize=3))  # bordas verticais
canny = cv2.Canny(gauss, 50, 150)              # Canny com limiar baixo 50 e alto 150

# 2) Transformações (OpenCV2_S6.py)
h, w = cinza.shape
M = cv2.getRotationMatrix2D((w / 2, h / 2), 45, 1.0)  # gira 45 graus em torno do centro
girada = cv2.warpAffine(img, M, (w, h))
metade = cv2.resize(img, None, fx=0.5, fy=0.5)        # reduz para metade do tamanho
equalizada = cv2.equalizeHist(cinza)                  # espalha os tons por toda a faixa 0-255

# 3) Segmentação (OpenCV3_S6.py e OpenCV4_S6.py)
limiar, binaria = cv2.threshold(gauss, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)  # Otsu escolhe o limiar
pixels = img.reshape(-1, 3).astype(np.float32)        # cada pixel vira um ponto (B, G, R)
criterio = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 10, 1.0)
_, rotulos, centros = cv2.kmeans(pixels, 3, None, criterio, 5, cv2.KMEANS_RANDOM_CENTERS)
kmeans = centros.astype(np.uint8)[rotulos.flatten()].reshape(img.shape)  # pinta cada pixel com a cor do seu grupo

# 4) Extração de características (OpenCV5_S6.py e OpenCV6_S6.py)
# O OpenCV 5 tirou o HOG do pacote principal; o scikit-image calcula HOG e GLCM em qualquer versão
from skimage.feature import hog, graycomatrix, graycoprops
vetor_hog = hog(cv2.resize(cinza, (64, 128)), orientations=9,
                pixels_per_cell=(8, 8), cells_per_block=(2, 2))           # forma: histogramas de gradientes
glcm = graycomatrix(cinza, distances=[1], angles=[0], levels=256, normed=True)  # textura: pares de tons vizinhos
contraste = graycoprops(glcm, "contrast")[0, 0]
sift = cv2.SIFT_create()                                                  # SIFT segue no OpenCV principal
pontos, descritores = sift.detectAndCompute(cinza, None)
print(f"Otsu: {limiar:.0f} | HOG: {vetor_hog.size} valores | "
      f"contraste GLCM: {contraste:.1f} | SIFT: {len(pontos)} pontos")

# Grava os resultados. No Spyder, troque por cv2.imshow(nome, im) seguido de cv2.waitKey(0)
for nome, im in {"media": media, "mediana": mediana, "laplaciano": lap, "sobel_x": sobel_x,
                 "canny": canny, "girada": girada, "metade": metade, "equalizada": equalizada,
                 "otsu": binaria, "kmeans": kmeans}.items():
    cv2.imwrite(f"saida_{nome}.png", im)
```

O teste usou uma imagem sintética: uma peça escura numa esteira clara, com 6 % dos pixels trocados por preto ou branco (ruído "sal e pimenta"). A `saida_media.png` ficou com o ruído espalhado e as bordas borradas. A `saida_mediana.png` ficou limpa e com as bordas nítidas, como prevê a nota sobre os filtros. Para medir o ruído que sobrou, calculou-se o desvio padrão dos tons numa faixa só de fundo, que fica perto de 0 num fundo liso: ele foi de 35,4 na imagem original para 7,0 com a média e 0,4 com a mediana.

Com os parâmetros do script, o HOG sempre devolve 3.780 valores para uma janela de 64 × 128 pixels. A conta é esta: com células de 8 × 8, a janela tem 8 × 16 células; os blocos de 2 × 2 células, deslocados uma célula por vez, dão 7 × 15 = 105 posições; cada bloco tem 4 células com 9 direções, então 105 × 4 × 9 = 3.780.

A somativa de processamento de imagens aplica várias dessas técnicas em sequência a uma foto real, a de um disco de freio trincado. O relatório dela descreve cada técnica da unidade e explica por que umas foram usadas e outras não (ver a [somativa na Unidade 8](#atividade-somativa-pp-79)).

### Para fixar

<details>
<summary>1. Quantos números tem uma imagem colorida RGB de 100 × 100 pixels?</summary>

30.000: são 10.000 pixels, cada um com 3 valores (R, G e B), de 0 a 255.
</details>

<details>
<summary>2. Que filtro usar contra pixels brancos e pretos espalhados pela imagem? Por quê?</summary>

O de mediana. Ele troca cada pixel pela mediana da vizinhança, e um valor extremo isolado nunca fica no meio da lista ordenada. A média, ao contrário, incorpora o valor extremo e espalha o ruído.
</details>

<details>
<summary>3. Por que suavizar a imagem antes de aplicar o laplaciano ou o Canny?</summary>

Porque os detectores de borda medem variações bruscas de intensidade, e o ruído também é uma variação brusca. Sem suavizar, cada ponto de ruído vira uma "borda" falsa.
</details>

<details>
<summary>4. Quando a limiarização simples funciona bem?</summary>

Quando o objeto e o fundo têm intensidades bem diferentes, como uma peça escura numa esteira clara. Com iluminação irregular ou objeto e fundo de tons parecidos, ela falha.
</details>

<details>
<summary>5. Que descritor usar para distinguir uma chapa lisa de uma chapa riscada?</summary>

Um descritor de textura, como a GLCM. Ela mede como os tons vizinhos se relacionam: numa chapa riscada, o contraste entre vizinhos é maior que numa lisa.
</details>

<details>
<summary>6. O que torna o SIFT útil quando a peça chega girada ou mais perto da câmera?</summary>

O SIFT encontra pontos de interesse que continuam reconhecíveis mesmo com rotação e mudança de escala. Assim, dá para localizar a peça ou compará-la com uma imagem de referência em qualquer posição.
</details>

---

## Unidade 7: Internet das Coisas e IA

### O conceito

A **IoT integrada à IA** forma um ecossistema em que objetos físicos com sensores e comunicação coletam dados em tempo real e interagem entre si, enquanto a IA processa esses dados para gerar insights, tomar decisões e automatizar ações. O PDF compara os dois lados em seis aspectos:

| Aspecto | IoT | IA |
|---|---|---|
| **Interconexão** | Uma rede de dispositivos, de sensores simples a aparelhos complexos, que coleta dados do ambiente | Recebe dados de vários dispositivos e forma uma visão do ambiente como um todo |
| **Aprendizado contínuo** | Os dispositivos aprendem com os dados coletados e se adaptam às mudanças | O aprendizado de máquina melhora a compreensão dos padrões e se ajusta às informações recebidas |
| **Processamento descentralizado** | Os dados são processados no próprio dispositivo, com mais eficiência e menos latência | Os algoritmos rodam de forma distribuída, no local e na nuvem |
| **Adaptação a contextos** | Adapta-se a mudanças como clima, tráfego e condições ambientais | A análise preditiva antecipa as mudanças e ajusta os dispositivos |
| **Decisões autônomas** | Automatiza ações, como ajustar a temperatura de um prédio ou o consumo de energia | Interpreta os dados e executa ações sem intervenção humana |
| **Segurança e privacidade** | Exige medidas rigorosas, pela quantidade de dados sensíveis | Incorpora considerações éticas para proteger a privacidade |

> **Nota do resumo:** um sensor sozinho não "aprende". O aprendizado acontece nos modelos de IA que rodam no dispositivo, na borda ou na nuvem. Uma divisão útil: a IoT são os **sentidos e os músculos** (sensores e atuadores), e a IA é o **cérebro**.

### Histórico (pp. 3–5)

```text
IoT  1980s  máquinas de venda com sensores para monitorar o estoque
     1990s  Kevin Ashton cunha o termo "internet das coisas"; a infraestrutura ainda não estava pronta
     2000s  a internet fica onipresente: smartphones, aparelhos domésticos conectados
     2010s  sensores em objetos do dia a dia: casas, cidades e indústrias conectadas

IA   1950s  o termo "inteligência artificial" é cunhado
     1980s–1990s  altos e baixos: otimismo seguido de expectativas não atendidas
     2010s  o aprendizado de máquina ganha destaque, com algoritmos melhores e mais poder computacional
```

Da década de 2010 em diante, o volume de dados da IoT exigiu técnicas avançadas de análise, e as duas áreas convergiram. Hoje, a IoT fornece dados em escala massiva e a IA os transforma em insights, automação e decisões autônomas. Os desafios são segurança, privacidade e ética. As oportunidades estão na saúde, na mobilidade urbana, na agricultura e em outras áreas.

> **Nota do resumo:** as datas exatas mais citadas:
> - 1982: uma máquina de Coca-Cola ligada à rede na Universidade Carnegie Mellon informava o estoque e a temperatura das latas.
> - 1999: Kevin Ashton cunhou o termo numa apresentação sobre etiquetas RFID, que são lidas por radiofrequência.
> - 1956: o termo "inteligência artificial" surgiu na conferência de Dartmouth.
>
> Os "baixos" da IA ficaram conhecidos como os **invernos da IA**, períodos de corte de verbas depois de promessas não cumpridas.

### Arquiteturas para a convergência (pp. 5–6)

| Arquitetura | Onde processa | Quando usar |
|---|---|---|
| **Edge computing** (borda) | Perto dos dispositivos IoT | Quando a resposta imediata é crítica. Reduz a latência e a dependência da nuvem |
| **Nuvem** (*cloud computing*) | Em servidores remotos, de forma centralizada | Para analisar grandes volumes de dados, rodar IA complexa e ter escalabilidade |
| **Híbrida** | Nos dois lugares | Processa localmente quando necessário e mantém a escalabilidade da nuvem |

> **Nota do resumo:** um exemplo de arquitetura híbrida na fábrica. A câmera de inspeção decide **na borda**, em milissegundos, se a peça é rejeitada, porque não dá para esperar a resposta da nuvem com a esteira andando. Ela envia só um resumo para **a nuvem**, onde o modelo é retreinado com os dados de todas as linhas e depois devolvido às câmeras. O [resumo de Cloud Computing](../25-Cloud%20Computing/resumo.md) aprofunda o lado da nuvem.

### Componentes e como se ligam (pp. 6–7)

```text
sensores IoT ──► gateway ──► unidade edge ──► servidores em nuvem ──► plataforma de ML
(coletam dados)  (transmite)  (análise rápida)  (armazenam e analisam)  (treina e aplica modelos)
                  └──────────── as APIs ligam todos os componentes ────────────┘
```

| Componente | Papel | Relação com os demais |
|---|---|---|
| **Sensores e dispositivos IoT** | Coletam dados do ambiente físico | São a base de dados das análises de IA, em tempo real |
| **Gateways de comunicação** | Ligam os dispositivos aos sistemas de processamento | Levam os dados para a borda ou para a nuvem |
| **Unidades de processamento edge** | Processam os dados na borda da rede | Fazem análises rápidas e aliviam os servidores da nuvem |
| **Servidores em nuvem** | Armazenam e processam grandes volumes | Recebem os dados para análises complexas, treinamento de modelos e armazenamento central |
| **Plataformas de ML** | Executam os algoritmos de IA | Treinam modelos com os dados da IoT e os aplicam para decidir em tempo real |
| **APIs** | Fazem a comunicação entre os componentes | Integram dispositivos, servidores e plataformas de IA |

> **Nota do resumo:** na prática, a interoperabilidade depende de protocolos comuns. Dois aparecem muito:
> - **MQTT:** leve, no modelo publicar/assinar, comum em sensores;
> - **OPC UA:** o padrão industrial para troca de dados entre máquinas, CLPs e sistemas de gestão.

### Desafios e soluções (pp. 7–8)

| Desafio | Problema | Solução |
|---|---|---|
| **Segurança e privacidade** | Mais dispositivos conectados ampliam a superfície de ataque | Protocolos de segurança, como criptografia e autenticação, e proteção da privacidade dos dados |
| **Latência e confiabilidade** | A comunicação em tempo real exige baixa latência e alta confiabilidade | Edge computing para processar localmente, e redundância |
| **Padronização e interoperabilidade** | A variedade de dispositivos e protocolos dificulta a integração | Padrões abertos e protocolos comuns |
| **Gerenciamento de dados em grande escala** | O volume massivo de dados da IoT | Armazenamento escalável na nuvem e técnicas de big data |
| **Complexidade de implementação** | Integrar IoT e IA exige muita expertise | Plataformas integradas e ferramentas que simplifiquem o desenvolvimento e a manutenção |

### Oportunidades (pp. 8–9)

- **Análise preditiva e otimização:** antecipar falhas em dispositivos e otimizar operações.
- **Decisões autônomas:** sistemas que decidem sozinhos com base em análises avançadas.
- **Eficiência energética:** otimizar o consumo de energia em edifícios e infraestruturas.
- **Saúde e monitoramento:** monitoramento remoto e diagnósticos assistidos por IA.
- **Personalização da experiência do usuário.**
- **Manutenção aprimorada:** manutenção preditiva, que evita falhas inesperadas e reduz custos.
- **Novos modelos de negócio:** serviços baseados em dados e nos insights da IA.

> **Nota do resumo:** um exemplo de modelo de negócio novo é a **servitização**: em vez de vender a máquina, o fabricante vende as horas de funcionamento e cuida da manutenção, usando os dados dos sensores. O caso mais conhecido é o dos motores de avião vendidos "por hora de voo" pela Rolls-Royce.

### Planejamento de projetos integrados (pp. 9–11)

| Metodologia | Como funciona | Quando usar |
|---|---|---|
| **Ágil** | Divide o projeto em iterações curtas, os *sprints*, com flexibilidade e colaboração | Projetos dinâmicos, com requisitos que mudam ao longo do caminho |
| **Modelo V** | Cada fase de desenvolvimento tem uma fase de teste correspondente | Requisitos estáveis e bem definidos desde o início |
| **DevOps** | Integração e entrega contínuas, com desenvolvedores e operadores trabalhando juntos | Implantar atualizações e melhorias com frequência e segurança |

O PDF dá uma ou duas frases a cada metodologia. A seção [As metodologias em detalhe](#as-metodologias-em-detalhe), logo abaixo, explica as três com exemplos e acrescenta o MLOps, que o PDF não cita.

As boas práticas do PDF são:

- **Colaboração interdisciplinar:** equipes que juntam especialistas em IoT e em IA.
- **Prototipagem rápida:** validar conceitos com protótipos antes da implementação completa.
- **Segurança em todas as etapas:** desde o início, nos dispositivos, nas comunicações e no processamento.
- **Gerenciamento eficiente dos dados:** armazenar e processar os grandes volumes da IoT.
- **Escalabilidade:** prever o aumento de dispositivos e a complexidade crescente dos modelos.
- **Treinamento e capacitação** contínuos da equipe.
- **Documentação abrangente:** especificações, arquitetura e processos de integração.

### As metodologias em detalhe

> **Nota do resumo:** esta seção inteira é complemento. O PDF não detalha as metodologias e não cita o MLOps. Para comparar as quatro, os exemplos usam o mesmo projeto: sensores IoT de vibração e temperatura nos motores de uma fábrica, com IA para avisar a manutenção antes da falha. É a continuação natural da [somativa da Unidade 4](https://github.com/marcospontoexe/IA/blob/main/sistemas%20especialistas/diagnostico-motor-inducao/README.md), em que o sistema especialista do motor vira uma peça de um sistema conectado. Os limites de vibração vêm da base da somativa; os tempos e as quantidades dos exemplos são ilustrativos.

#### Ágil

Vem do Manifesto Ágil, de 2001, que prefere software funcionando e resposta às mudanças a seguir um plano fechado. Em vez de especificar tudo e entregar só no fim, a equipe entrega um pedaço que funciona a cada 1 a 4 semanas, mostra a quem vai usar e replaneja. O framework mais usado é o **Scrum**:

| Elemento | O que é |
|---|---|
| Product Backlog | Lista priorizada do que o produto pode ter, em geral escrita como histórias de usuário |
| Sprint | Ciclo fixo de até um mês, que termina com algo utilizável (o incremento) |
| Sprint Planning | Reunião que escolhe o que entra no sprint |
| Daily Scrum | 15 minutos por dia para a equipe se sincronizar |
| Sprint Review | Demonstração do incremento para quem vai usar, para colher feedback |
| Retrospectiva | A equipe discute como melhorar o próprio jeito de trabalhar |
| Papéis | Product Owner (decide as prioridades), Scrum Master (tira obstáculos do caminho) e desenvolvedores |

O **Kanban** é a alternativa sem sprints: um quadro (a fazer → fazendo → feito) com limite de tarefas em andamento. Ele serve bem a equipes que recebem demanda contínua, como a própria manutenção.

**No projeto.** Uma história de usuário: "Como técnico de manutenção, quero receber um aviso quando a vibração de um motor passar de 4,5 mm/s, para parar o motor antes que ela cause dano."

1. **Sprint 1:** um sensor num único motor manda a vibração para um painel. Ainda não há IA.
2. **Sprint 2:** entram alarmes por limite, que são regras como as da somativa.
3. **Sprint 3:** na revisão, os técnicos reclamam que o alarme dispara em toda partida do motor. Entra no backlog uma história nova: ignorar os primeiros 30 s depois da partida. Ninguém tinha previsto isso, e o ágil absorve a mudança sem refazer o plano inteiro.
4. **Sprint 4:** piloto em 5 motores.

**Limites.** O hardware tem prazos longos, como o de fabricar uma placa, que não cabem num sprint de duas semanas, e o ágil sozinho não gera a documentação rastreável que sistemas de segurança exigem. Ágil não quer dizer "sem planejamento", e sim planejamento refeito a cada ciclo.

#### Modelo V

O lado esquerdo do V desce, detalhando o sistema. O lado direito sobe, testando-o. Cada nível da esquerda já define, na hora em que é escrito, o teste que vai verificá-lo na direita:

```text
requisitos do usuário ───────────────────────────► teste de aceitação
   requisitos do sistema ────────────────────► teste de sistema
      arquitetura ───────────────────────► teste de integração
         projeto dos módulos ──────► teste de unidade
                       codificação
```

O lado direito responde a duas perguntas:

- **Verificação:** o sistema foi construído do jeito certo? Ela compara o sistema com a especificação.
- **Validação:** foi construída a coisa certa? Ela compara o sistema com o que o usuário precisa.

Uma **matriz de rastreabilidade** liga cada requisito ao teste que o comprova. O V é o modelo de referência das normas de segurança funcional, como a ISO 26262 (automotiva) e a IEC 61508 (sistemas eletrônicos de segurança em geral).

**No projeto.** Na somativa da Unidade 4, a ação A9 só *recomenda* parar o motor. Suponha que a fábrica queira que o sistema desligue o motor sozinho quando a vibração chegar à zona D da ISO 10816-3 (acima de 4,5 mm/s). Agora uma falha custa caro nos dois sentidos: um desligamento indevido interrompe a produção, e um desligamento que não acontece deixa o motor se danificar. Nesse caso, o modelo V é a escolha certa:

| Nível | Lado esquerdo (definição) | Lado direito (teste, planejado junto) |
|---|---|---|
| Usuário | "O motor deve ser desligado quando a vibração indicar risco de dano" | Aceitação: com o cliente, simular vibração alta numa bancada e ver o motor parar |
| Sistema | "Desligar em até 2 s depois de 3 leituras seguidas acima de 4,5 mm/s, e nunca por uma leitura isolada" | Sistema: injetar sequências de leituras e medir o tempo até o desligamento |
| Arquitetura | Sensor → gateway → relé que comanda o contator | Integração: cortar a comunicação no meio e conferir que o sistema vai para um estado seguro |
| Módulo | Função que conta leituras seguidas acima do limite | Unidade: casos com 2, 3 e 4 leituras, no estilo do [testes.py](https://github.com/marcospontoexe/IA/blob/main/sistemas%20especialistas/diagnostico-motor-inducao/testes.py) da somativa |

**Limites.** Mudar um requisito no meio do projeto custa caro, porque a mudança desce e sobe o V inteiro. Além disso, o produto só aparece funcionando no fim.

#### DevOps

Antes, quem desenvolvia entregava um pacote, e quem operava se virava para colocá-lo no ar. O DevOps junta as duas equipes e automatiza o caminho do código até a produção, num ciclo que não termina:

```text
planejar → codificar → compilar → testar → liberar → implantar → operar → monitorar ─┐
   ▲                                                                                 │
   └──────────────────────────────── feedback ───────────────────────────────────────┘
```

| Prática | O que faz |
|---|---|
| Integração contínua (CI) | Cada alteração enviada ao repositório dispara a compilação e os testes automáticos |
| Entrega contínua (CD) | O que passou nos testes fica pronto para ir à produção com um clique. Na implantação contínua, vai sozinho |
| Infraestrutura como código | Servidores e configurações ficam descritos em arquivos versionados, com ferramentas como Terraform e Ansible |
| Monitoramento | Métricas e logs da produção voltam para a equipe e alimentam o próximo ciclo |

O desempenho costuma ser medido pelas quatro **métricas DORA**: quantas vezes se implanta, quanto tempo uma alteração leva até a produção, que fração das implantações falha e quanto tempo se leva para restaurar o serviço.

**No projeto.** O firmware dos sensores e o software do gateway mudam toda semana. Um pipeline típico seria assim:

1. Cada alteração enviada ao repositório dispara o CI, que compila o firmware e roda os testes.
2. Uma bancada com sensores reais (*hardware-in-the-loop*) roda os testes de integração.
3. O firmware aprovado vai por atualização remota (OTA) para 5 % dos sensores primeiro. Essa liberação parcial se chama **implantação canário**.
4. Se a taxa de erros desses sensores subir, a atualização é desfeita sozinha. Se não subir, segue para o resto da frota.

A somativa da Unidade 4 já está pronta para CI. O [testes.py](https://github.com/marcospontoexe/IA/blob/main/sistemas%20especialistas/diagnostico-motor-inducao/testes.py) termina com código 1 quando algum caso falha, que é o sinal que um serviço como o GitHub Actions usa para barrar a mudança. Se alguém editar uma regra do [base_conhecimento.json](https://github.com/marcospontoexe/IA/blob/main/sistemas%20especialistas/diagnostico-motor-inducao/base_conhecimento.json) e quebrar um diagnóstico, o pipeline avisa antes de a mudança ser aceita.

**Limites.** DevOps é mais cultura do que ferramenta. Um servidor de CI sem testes automáticos e sem as equipes trabalhando juntas não muda nada. Em IoT, uma atualização com erro pode derrubar milhares de dispositivos, por isso a liberação gradual e a reversão automática são obrigatórias.

#### MLOps

Num software comum, se o código não mudou, o comportamento também não muda. Num modelo de aprendizado de máquina, o comportamento depende dos dados, e os dados mudam sem ninguém mexer no código:

- **Desvio dos dados** (*data drift*): muda a distribuição das entradas. Por exemplo, a fábrica troca os sensores por outros, com outro nível de ruído.
- **Desvio de conceito** (*concept drift*): muda a relação entre a entrada e a resposta. Por exemplo, um rolamento de outro fornecedor passa a falhar com menos vibração do que o antigo.

O **MLOps** é o DevOps com três acréscimos: versionar os dados e os modelos, além do código; treinar de novo de forma contínua (CT, *continuous training*); e monitorar a qualidade das previsões em produção.

| Peça | Para que serve | Ferramentas comuns |
|---|---|---|
| Versionamento de dados | Saber com que dados cada modelo foi treinado | DVC |
| Registro de experimentos | Guardar os parâmetros e as métricas de cada treino | MLflow, Weights & Biases |
| Registro de modelos | Guardar as versões do modelo e marcar qual está em produção | MLflow Model Registry |
| Pipeline de treino | Refazer preparação, treino e avaliação sem nenhum passo manual | Airflow, Kubeflow |
| Monitoramento | Acompanhar o desvio dos dados e o desempenho das previsões | Evidently, Grafana |

O Google descreve três níveis de maturidade:

- **Nível 0:** tudo é manual, em notebooks.
- **Nível 1:** o pipeline de treino é automático e roda sozinho quando chegam dados novos.
- **Nível 2:** o próprio pipeline de treino também passa por CI/CD.

**No projeto, com a árvore da Unidade 5.** A [árvore do resumo](#código-a-mesma-árvore-em-python) aprendeu que "HS2 fabricado entre 1994 e 1996 → manutenção" e encontra 24 % dos casos YES no teste. Colocá-la em produção com MLOps seria assim:

1. **Versionar:** guardar a árvore v1 junto com a cópia do [HeatingSystem.csv](HeatingSystem.csv) usada no treino e os parâmetros (`max_depth=4` etc.).
2. **Monitorar as entradas:** a base só tem aquecedores fabricados de 1980 a 2007, e, pela árvore, qualquer um fabricado depois de 1996 recebe NO, seja qual for o modelo. Um aquecedor fabricado hoje está fora de tudo o que o modelo viu: se os aparelhos novos começarem a falhar, a árvore não vai perceber sozinha. Por isso o monitoramento conta quantos aquecedores chegam com o ano fora da faixa do treino.
3. **Monitorar os resultados:** à medida que as manutenções acontecem, comparar com o que a árvore previu e recalcular, todo mês, a fração dos casos YES que ela encontrou (o *recall*).
4. **Disparar o retreino:** se essa fração cair abaixo de um limite combinado, ou se crescer o número de aquecedores fora da faixa de anos, o pipeline treina uma v2.
5. **Promover com cuidado:** a v2 só substitui a v1 se for melhor num mesmo conjunto de teste fixo (o modelo campeão contra o desafiante), e fica registro de tudo para poder voltar atrás.

As regras do sistema especialista da somativa não aprendem com dados, então não mudam sozinhas. Se a realidade mudar, como na troca dos motores por outros que pedem outros limites, quem corrige as regras é um especialista, editando o JSON. Para isso, o DevOps basta: versionar o arquivo e rodar o [testes.py](https://github.com/marcospontoexe/IA/blob/main/sistemas%20especialistas/diagnostico-motor-inducao/testes.py) a cada mudança. O MLOps entra quando um modelo treinado substitui ou complementa as regras.

#### Comparação e como combinar

| | Ágil | Modelo V | DevOps | MLOps |
|---|---|---|---|---|
| **Problema que resolve** | Requisitos incertos | Falha cara, que exige provar que o sistema funciona | Entregar com frequência e segurança | Modelo que piora com o tempo |
| **Quando testa** | A cada sprint | Planeja no início e executa no fim | A cada alteração, automaticamente | A cada alteração e o tempo todo em produção |
| **Mudança de requisito** | Bem-vinda | Cara | Pequena e frequente | Os dados mudam mesmo sem ninguém pedir |
| **Peça central** | Backlog e incremento | Matriz de rastreabilidade | Pipeline de CI/CD | Pipeline de treino e monitoramento |
| **Exemplo no projeto** | Painel e alertas para a manutenção | Desligamento automático do motor | Atualização remota do firmware | Retreino do modelo de falhas |

As quatro não competem entre si. Num projeto que junta IoT e IA, como o que a [Unidade 8](#unidade-8-tendências-integração-e-aprendizado-federado) propõe para a última somativa, é comum usar todas ao mesmo tempo, cada uma numa parte:

- o modelo V na parte que mexe com segurança, como o desligamento automático;
- o ágil para descobrir, junto com os técnicos, o que o painel e os alertas devem fazer;
- o DevOps para entregar firmware, gateway e nuvem sem parar a fábrica;
- o MLOps para manter o modelo bom à medida que motores, sensores e condições de operação mudam.

### Estudos de caso (pp. 11–12)

| Caso | O que a IoT faz | O que a IA faz |
|---|---|---|
| **Cidades inteligentes** | Sensores urbanos medem tráfego, poluição e iluminação | Análise preditiva para otimizar o tráfego, gerenciar recursos e reagir a imprevistos |
| **Agricultura inteligente** | Sensores medem solo, umidade e crescimento das culturas | Previsão de safra, recomendações de cultivo e otimização da irrigação |
| **Monitoramento residencial** | Monitora segurança, consumo de energia e condições ambientais | Detecta padrões de comportamento e anomalias e sugere otimizações |
| **Saúde conectada** | Dispositivos de monitoramento ligados à nuvem | Analisa dados de saúde em tempo real, prevê condições médicas e faz recomendações |

Os benefícios citados são **eficiência** (decisões rápidas e processos otimizados), **personalização e adaptabilidade** a cada contexto e **aprendizado contínuo**, com respostas que melhoram com o tempo.

> **Nota do resumo:** nenhum dos quatro casos é industrial. O equivalente na fábrica é o da Unidade 8: sensores de vibração e temperatura nos motores, com a IA prevendo a falha a tempo de agendar a manutenção.

### Para fixar

<details>
<summary>1. O freio de emergência de um robô industrial deve ser decidido na borda ou na nuvem?</summary>

Na borda. A decisão precisa ser imediata, e a ida e volta até a nuvem acrescenta latência e depende da conexão. A nuvem serve para análises mais pesadas, que não precisam de resposta instantânea.
</details>

<details>
<summary>2. Qual é o papel do gateway na arquitetura?</summary>

Fazer a ponte entre os dispositivos IoT e os sistemas de processamento, levando os dados coletados para a borda ou para a nuvem.
</details>

<details>
<summary>3. Qual é o problema de padronização na IoT, e qual a solução proposta?</summary>

A variedade de dispositivos e protocolos dificulta a integração. A solução é adotar padrões abertos e protocolos comuns, que permitam a comunicação entre componentes de fabricantes diferentes.
</details>

<details>
<summary>4. Quando escolher o modelo V em vez da metodologia ágil?</summary>

Quando os requisitos são estáveis e bem definidos desde o início, e cada fase precisa de um teste correspondente. A metodologia ágil é melhor quando os requisitos mudam e o projeto precisa de ajustes contínuos.
</details>

<details>
<summary>5. Por que a segurança deve entrar desde o início do projeto?</summary>

Porque cada dispositivo conectado amplia a superfície de ataque, e corrigir a segurança depois é mais caro e menos eficaz. Ela precisa cobrir os dispositivos, as comunicações e o processamento dos dados.
</details>

<details>
<summary>6. Um modelo de ML em produção acerta cada vez menos, mas ninguém mudou o código. Como isso é possível, e o que o MLOps faz a respeito?</summary>

Os dados mudaram: a distribuição das entradas (desvio dos dados) ou a relação entre entrada e resposta (desvio de conceito). O DevOps testa o código, que continua igual, e não percebe nada. O MLOps acrescenta o monitoramento das previsões em produção e o retreino, com dados e modelos versionados, para trocar o modelo quando ele piorar e poder voltar atrás.
</details>

<details>
<summary>7. Por que liberar uma atualização de firmware primeiro para uma pequena parte dos sensores?</summary>

É a implantação canário. Se a atualização tiver um erro, ela afeta poucos dispositivos, e a reversão automática a desfaz antes que chegue à frota inteira. Em IoT, uma atualização ruim enviada de uma vez pode derrubar milhares de sensores.
</details>

---

## Unidade 8: tendências, integração e aprendizado federado

A Unidade 8 retoma os conceitos da disciplina, apresenta uma tendência (o aprendizado federado) e traz as diretrizes da atividade somativa.

### Revisão: IA e IoT

- **IA** é a capacidade de um sistema computacional realizar tarefas que geralmente exigem inteligência humana: aprendizado, raciocínio, reconhecimento de padrões, processamento de linguagem natural e tomada de decisões. O exemplo do PDF é um assistente virtual que entende comandos de voz, aprende as preferências do usuário e agenda compromissos.
- **IoT com IA:** sensores numa fábrica monitoram o desempenho das máquinas, e a IA analisa esses dados em tempo real para prever falhas iminentes e permitir a manutenção proativa.
- Os desafios incluem a segurança dos dispositivos e dos dados transmitidos. As oportunidades incluem eficiência, com economia de tempo e recursos.

### Processamento de imagens e aprendizado de máquina

- **Pré-processamento:** técnicas como a suavização (filtro de média) e a equalização de histograma removem ruído e realçam características. Exemplo: melhorar a visualização de estruturas anatômicas em imagens médicas.
- **Redes neurais convolucionais (CNNs)** são muito usadas em visão computacional, para reconhecer objetos e segmentar imagens.
- **Transfer learning** aproveita modelos pré-treinados em grandes conjuntos de dados para tarefas específicas, economizando tempo e recursos computacionais.
- **Modelos híbridos** combinam o pré-processamento, como a detecção de bordas, com uma CNN para identificar objetos em tempo real. Aplicações: reconhecimento facial em sistemas de segurança e classificação automática de objetos na indústria.

O PDF avisa que **redes neurais não foram vistas nesta disciplina** e sugere integrar o que foi aprendido em disciplinas anteriores.

> **Nota do resumo:**
> - Uma **CNN** encadeia camadas de convolução, que aplicam filtros como os da Unidade 6, mas com os pesos aprendidos durante o treino em vez de escolhidos à mão. Camadas de *pooling* reduzem o tamanho da imagem, e camadas densas no final fazem a classificação. A rede aprende sozinha as características que, no pipeline clássico, alguém teria de projetar (HOG, GLCM).
> - O **transfer learning** na prática:
>   1. pega-se uma rede já treinada com milhões de imagens genéricas, como a base ImageNet, com mais de 1 milhão de imagens em 1.000 classes;
>   2. congelam-se as camadas convolucionais, que já sabem detectar bordas, texturas e formas;
>   3. treina-se só uma camada final nova, com poucas centenas de fotos de peças boas e defeituosas.
>
>   Funciona porque as camadas iniciais aprendem coisas que servem para qualquer imagem.
>
> Seus scripts de CNN estão em [../23-Redes Neurais/](../23-Redes%20Neurais/).

### Ferramentas e plataformas

| Para quê | Ferramentas citadas |
|---|---|
| Experimentar e visualizar | Jupyter Notebooks |
| Plataformas IoT | AWS IoT e Azure IoT, com serviços gerenciados de coleta e processamento |
| Processar imagens | OpenCV, usado na Unidade 6 e na atividade somativa |
| Aprendizado de máquina | TensorFlow e PyTorch |

O fluxo de trabalho de exemplo:

```text
coleta com sensores IoT → pré-processamento com OpenCV → modelo em TensorFlow → implantação na nuvem
```

As ferramentas de monitoramento acompanham o desempenho do sistema integrado.

### Aprendizado federado (pp. 5–7)

O **aprendizado federado** treina modelos de forma colaborativa e descentralizada, **sem tirar os dados dos dispositivos**. No método tradicional, os dados são centralizados num servidor para treinar o modelo. No federado, cada dispositivo treina com os próprios dados.

**Princípios:**

1. **Descentralização dos dados:** os dados ficam nos dispositivos de origem (celulares, sensores IoT). Isso pesa quando eles são sensíveis: saúde, finanças, informações pessoais.
2. **Treinamento local:** cada dispositivo treina um modelo com os próprios dados, e esse modelo não é enviado diretamente ao servidor.
3. **Atualizações agregadas:** só as **atualizações do modelo** (pesos ou gradientes) viajam. O servidor central as agrega num modelo global melhorado.

> **Nota do resumo:** o ciclo completo se repete várias vezes:
>
> 1. o servidor envia o modelo global aos dispositivos;
> 2. cada dispositivo treina com seus dados locais;
> 3. cada dispositivo envia só os pesos atualizados;
> 4. o servidor agrega os pesos num novo modelo global, e o ciclo volta ao passo 1.

| Benefício | Por quê |
|---|---|
| **Privacidade preservada** | Os dados ficam no dispositivo, o que reduz o risco de exposição |
| **Eficiência na comunicação** | Só as atualizações do modelo trafegam, não os dados |
| **Ambientes desconectados** | Um dispositivo pode treinar mesmo temporariamente fora da rede |
| **Segurança aprimorada** | O risco fica distribuído, porque os dados não estão concentrados num só lugar |

| Desafio | Solução citada |
|---|---|
| **Heterogeneidade dos dispositivos:** poder de computação e volumes de dados diferentes | Agregação ponderada |
| **Convergência:** fazer os modelos locais resultarem num modelo global consistente | Algoritmos federados como o **FedAvg** |
| **Ataques** à comunicação entre dispositivos e servidor | Criptografia e autenticação |

Os casos de uso citados são **saúde personalizada** (modelos treinados nos dispositivos pessoais), **cidades inteligentes** (sensores que melhoram os sistemas urbanos sem expor seus dados) e **dispositivos móveis** (recomendações personalizadas sem comprometer a privacidade).

> **Nota do resumo:** o **FedAvg** (*Federated Averaging*), proposto pelo Google em 2017, faz uma média dos pesos ponderada pelo volume de dados de cada participante. Num exemplo com números inventados, três fábricas treinam um modelo de detecção de defeitos. O peso de cada uma é a quantidade de imagens dela dividida pelo total de 10.000:
>
> | Fábrica | Imagens | Peso na média | Valor local de um parâmetro |
> |---|---|---|---|
> | A | 1.000 | 0,1 | 0,50 |
> | B | 3.000 | 0,3 | 0,40 |
> | C | 6.000 | 0,6 | 0,20 |
>
> O novo valor global é 0,1 × 0,50 + 0,3 × 0,40 + 0,6 × 0,20 = **0,29**. Quem tem mais dados pesa mais, que é a "agregação ponderada" do PDF.
>
> Na indústria, isso permite que fábricas de empresas diferentes melhorem juntas um modelo sem revelar suas imagens, que podem conter segredos de produção. Um caso conhecido fora da indústria é o teclado do celular que aprende a sugerir palavras sem enviar o que você digita.
>
> Uma ressalva: os pesos enviados ainda podem vazar alguma informação sobre os dados. Por isso o aprendizado federado costuma ser combinado com agregação segura e privacidade diferencial.

### Atividade somativa (pp. 7–9)

O PDF não traz o enunciado, só as diretrizes abaixo. O enunciado da somativa de processamento de imagens não diz a que unidade pertence, mas o tema é o mesmo: falhas em manutenção industrial, vistas por imagens. Ele é mais estreito que as diretrizes e pede quatro coisas:

- um único código em Python que aplique em sequência três ou mais técnicas da Unidade 6, cada uma sobre a imagem gerada pela anterior;
- a foto de um equipamento ou ferramenta com falha, como uma trinca ou desgaste;
- a gravação de todas as imagens, da original à final;
- um relatório técnico com introdução, descrição das técnicas da Unidade 6, explicação do código e análise dos resultados.

As diretrizes do PDF são estas:

1. **Definir o projeto:** listar todas as etapas necessárias, com aspectos de IA e de processamento de imagens, no contexto da **manutenção industrial**. Definir um escopo claro, com as metas e os requisitos de cada componente.
2. **Implementar:** integrar técnicas aprendidas ao longo de todo o curso, não só nesta disciplina. Testar e validar cada componente separadamente antes da integração final.
3. **Apresentar e discutir os resultados:** destacar benefícios e desafios. O PDF trata a apresentação como forma de aprendizado e de encontrar lacunas no próprio conhecimento, e recomenda pedir feedback.
4. **Discutir a ética:** privacidade na coleta e no uso dos dados, risco de viés algorítmico e como mitigá-lo, impacto socioeconômico e ambiental, e efeito sobre a inclusão digital.

> **Nota do resumo:** uma forma de ver como as unidades se encaixam num projeto desse tipo (é um esqueleto, não a resposta da atividade):
>
> ```text
> câmera na linha (U7) → pré-processamento com OpenCV (U6)
>   → classificação do defeito: CNN com transfer learning (U8) ou descritores + árvore (U6 + U5)
>   → regras de especialista decidem a ação: parar, agendar manutenção, seguir (U3, U4)
>   → os dados vão para um painel ou para a nuvem (U7)
> ```
>
> Pela Unidade 2, cabe perguntar: as câmeras filmam operadores? As imagens de treino cobrem todos os turnos, iluminações e fornecedores, ou o modelo vai errar mais com alguns deles?

A solução desse enunciado está no repositório IA, em [visão computacional/deteccao-trincas-disco-freio](https://github.com/marcospontoexe/IA/tree/main/vis%C3%A3o%20computacional/deteccao-trincas-disco-freio), com a documentação no [README.md](https://github.com/marcospontoexe/IA/blob/main/vis%C3%A3o%20computacional/deteccao-trincas-disco-freio/README.md). O código [deteccao_trincas.py](https://github.com/marcospontoexe/IA/blob/main/vis%C3%A3o%20computacional/deteccao-trincas-disco-freio/deteccao_trincas.py) analisa a foto de um disco de freio com trincas térmicas, tirada do Wikimedia Commons:

- A ideia central é a direção das linhas. O código "desenrola" a pista do disco numa faixa retangular, com uma transformação geométrica. Na faixa, as trincas, que são radiais, viram linhas horizontais, e os riscos de desgaste, que são circulares, viram linhas verticais. Um Sobel de segunda ordem numa direção só realça as trincas e ignora os riscos, mesmo onde os dois se cruzam.
- A sequência tem 9 etapas: escala de cinza, equalização, filtro gaussiano, pista desenrolada, filtro de média ao longo do raio, Sobel, limiarização, classificação das manchas por forma e resultado de volta na foto. A elipse do disco vem de uma limiarização de Otsu.
- Na foto, o código marcou 81 trincas e reprovou o disco na triagem. Um teste com um disco sintético confere que ele acha as 8 trincas desenhadas, sem confundi-las com os riscos.

Os números vêm da saída de `python deteccao_trincas.py` e de `python deteccao_trincas.py --teste`, conferidas em 2026-11-22. O enunciado não pede a discussão ética das diretrizes, e o relatório não a inclui.

### Para fixar

<details>
<summary>1. O que o transfer learning economiza, e por que ele funciona?</summary>

Economiza dados, tempo e poder computacional, porque aproveita uma rede já treinada com milhões de imagens. Funciona porque as primeiras camadas aprendem características genéricas (bordas, texturas, formas), que servem para qualquer tipo de imagem. Só a parte final precisa aprender a tarefa nova.
</details>

<details>
<summary>2. O que é um modelo híbrido, no sentido da Unidade 8?</summary>

A combinação de técnicas de processamento de imagens com modelos de aprendizado de máquina. Por exemplo, detectar bordas com OpenCV e passar o resultado para uma CNN identificar objetos em tempo real.
</details>

<details>
<summary>3. No aprendizado federado, o que viaja pela rede e o que fica no dispositivo?</summary>

Os dados ficam no dispositivo. Viajam só as atualizações do modelo, na forma de pesos ou gradientes, e o modelo global que o servidor devolve.
</details>

<details>
<summary>4. Por que o FedAvg faz uma média ponderada, e não uma média simples?</summary>

Porque os participantes têm volumes de dados diferentes. Quem treinou com mais exemplos tem um modelo mais confiável e deve pesar mais. É a agregação ponderada que o PDF cita contra a heterogeneidade dos dispositivos.
</details>

<details>
<summary>5. O aprendizado federado garante sozinho a privacidade? Por quê?</summary>

Não totalmente. Os dados não saem do dispositivo, mas os pesos enviados ainda podem revelar algo sobre eles, e a comunicação pode ser atacada. Por isso o PDF pede criptografia e autenticação, e na prática também se usam agregação segura e privacidade diferencial.
</details>

<details>
<summary>6. Quais aspectos éticos a atividade somativa pede para discutir?</summary>

A privacidade na coleta e no uso dos dados, o risco de viés algorítmico e como mitigá-lo, o impacto socioeconômico e ambiental da solução e o efeito dela sobre a inclusão digital.
</details>

---

## Mapa: técnicas de IA e usos na indústria

Uma visão de conjunto, montada com os exemplos do próprio material:

| Técnica | Unidade | Família | Uso industrial citado |
|---|---|---|---|
| Sistema especialista | 3, 4 | Baseada em conhecimento: regras SE–ENTÃO | Diagnóstico de falhas, impressora industrial, qualidade, agendamento, assistência técnica |
| Lógica fuzzy | 4 | Raciocínio com incerteza | Probabilidade de problema no mecanismo de alimentação de papel |
| Classificação | 5 | Supervisionada | Identificar defeitos em produtos |
| Regressão | 5 | Supervisionada | Previsão de demanda, estoques, planejamento da produção |
| Árvore de decisão | 5 | Supervisionada e interpretável | Prever se o sistema de aquecimento precisa de manutenção; análise de riscos |
| Agrupamento (k-means) | 5, 6 | Não supervisionada | Segmentar clientes, produtos e processos; segmentar imagens por cor |
| Filtros e detecção de bordas | 6, 8 | Processamento de imagens | Remover ruído e realçar detalhes antes da análise |
| Limiarização | 6 | Segmentação | Separar o objeto do fundo |
| HOG, GLCM, wavelet, SIFT | 6 | Extração de características | Descrever forma, textura e pontos de interesse |
| CNN e transfer learning | 8 | Deep learning | Reconhecer e classificar objetos industriais |
| Edge, nuvem e híbrida | 7 | Arquitetura de IoT | Processar dados de sensores perto da máquina ou de forma centralizada |
| Aprendizado federado | 8 | ML distribuído | Treinar modelos sem centralizar dados sensíveis |

Todas estão sujeitas à mesma ressalva da Unidade 2: a técnica precisa ser justa, transparente e segura, e alguém precisa responder pelas decisões dela.

---

## Glossário

- **Aprendizado federado:** treinamento colaborativo em que os dados ficam nos dispositivos e só as atualizações do modelo vão para um servidor central.
- **Aquisição de conhecimento:** coleta do conhecimento de especialistas (entrevistas, documentos, dados) e tradução em regras para o sistema especialista.
- **Árvore de decisão:** modelo supervisionado que faz uma sequência de perguntas sobre as variáveis até chegar a uma resposta. Cada caminho é uma regra SE–ENTÃO.
- **Base de conhecimento:** parte do sistema especialista que guarda fatos, regras e heurísticas do domínio.
- **Canny:** detector de bordas em quatro etapas: suavização, gradiente, afinamento e dupla limiarização.
- **CLP (controlador lógico programável):** computador industrial que lê sensores e comanda máquinas seguindo um programa.
- **CNN (rede neural convolucional):** rede que aprende filtros de convolução para reconhecer padrões em imagens.
- **Conjunto difuso (fuzzy):** conjunto em que cada elemento pertence com um grau entre 0 e 1.
- **Convolução:** operação em que um kernel desliza sobre a imagem e cada pixel vira a soma ponderada dos vizinhos.
- **Defuzzificação:** conversão do resultado fuzzy num número nítido, por exemplo pelo centro de gravidade.
- **Desvio dos dados (*data drift*):** mudança na distribuição das entradas de um modelo em produção. Pode piorar as previsões sem nenhuma mudança no código.
- **DevOps:** prática que junta desenvolvimento e operação e automatiza o caminho do código até a produção, com integração e entrega contínuas.
- **Edge computing (computação de borda):** processamento perto dos dispositivos, para reduzir a latência.
- **Encadeamento para frente / para trás:** raciocínio dos fatos para as conclusões / da hipótese para os fatos que a confirmam.
- **Entropia:** medida da incerteza de um grupo de exemplos. É máxima quando as classes estão misturadas meio a meio.
- **Equalização de histograma:** redistribuição dos tons pela faixa 0–255, que aumenta o contraste.
- **FedAvg:** algoritmo de aprendizado federado que faz a média dos pesos ponderada pelo volume de dados de cada participante.
- **Fuzzificação:** cálculo do grau de pertinência de uma entrada numérica a cada termo linguístico.
- **Gain ratio:** ganho de informação dividido pela informação da própria divisão. Penaliza colunas com muitos valores diferentes e é o critério padrão da árvore do RapidMiner.
- **Ganho de informação:** redução da entropia obtida por uma divisão. A árvore escolhe a divisão de maior ganho.
- **Gateway:** dispositivo que liga os sensores IoT aos sistemas de processamento.
- **GLCM:** matriz de coocorrência de níveis de cinza. Descreve a textura pela frequência de pares de tons vizinhos.
- **HOG:** histograma de gradientes orientados. Descreve a forma pelas direções das bordas em cada célula da imagem.
- **Integração e entrega contínuas (CI/CD):** cada alteração enviada ao repositório é compilada e testada automaticamente (CI) e, se passar, fica pronta para ir à produção (CD).
- **Interoperabilidade:** capacidade de componentes de fabricantes diferentes trabalharem juntos.
- **Kernel:** matriz pequena de pesos usada na convolução.
- **Label (rótulo):** a variável de resposta no aprendizado supervisionado. No HeatingSystem, `Maintenance` (`MANUTENCAO` nas capturas do PDF).
- **Limiarização:** segmentação que separa os pixels em duas classes por um valor limite. O método de Otsu escolhe o limite sozinho.
- **Manutenção preditiva:** intervenção baseada na condição medida da máquina, antes da falha.
- **Metodologia ágil:** desenvolvimento em iterações curtas, os *sprints*, cada uma terminando com algo que funciona, com o plano refeito a partir do feedback.
- **MLOps:** DevOps aplicado a modelos de aprendizado de máquina. Versiona dados e modelos, treina de novo continuamente e monitora as previsões em produção.
- **Modelo V:** metodologia em que cada fase de desenvolvimento tem uma fase de teste correspondente.
- **Módulo de explicação:** componente do sistema especialista que justifica as conclusões. O PDF o chama de "sistema de explicação" ou "módulo explanador".
- **Motor de inferência:** parte do sistema especialista que aplica as regras aos fatos para chegar a conclusões.
- **Pixel:** menor elemento de uma imagem digital, com valores de cor e intensidade.
- **Regra de produção:** regra no formato SE–ENTÃO.
- **Resolução:** quantidade de pixels de uma imagem.
- **SIFT:** algoritmo que encontra pontos de interesse robustos a rotação e escala e descreve cada um com 128 números.
- **Sobel / Laplaciano:** filtros de borda: o Sobel mede a primeira derivada numa direção; o laplaciano mede a segunda derivada em todas as direções.
- **Sobreajuste:** quando o modelo decora os dados de treino e erra com dados novos.
- **Sprint:** na metodologia ágil, ciclo fixo de até um mês que termina com um incremento utilizável do produto.
- **Transfer learning:** reaproveitar um modelo pré-treinado numa tarefa nova, treinando só a parte final.
- **Variável linguística:** variável descrita por termos como baixa, média e alta, cada um associado a um conjunto difuso.
- **Viés:** distorção nos dados ou no algoritmo que leva a decisões injustas ou sistematicamente erradas.
