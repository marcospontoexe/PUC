# Resumo — IA Aplicada à Computação Forense

Resumo de estudo das 8 unidades da disciplina **IA Aplicada à Computação Forense** (PUCPR EAD). Ele segue a ordem do material e usa os mesmos exemplos dos PDFs.

**Como usar este resumo**

- Cada unidade termina com perguntas de fixação. A resposta fica escondida: tente responder antes de abrir.
- Os trechos marcados com **Nota do resumo** não estão nos PDFs. São complementos que explicam termos que o material só cita, dão um exemplo numérico ou ligam uma unidade à outra.
- Videoaulas e podcasts não fazem parte dos PDFs. Quando um tema só aparece neles, o resumo avisa.

## Sumário

| Unidade | Tema | PDF |
|---|---|---|
| — | [A ideia central da disciplina](#a-ideia-central-da-disciplina) | — |
| 1 | [Objetivo da computação forense](#unidade-1-objetivo-da-computação-forense) | [PDF](1-Objetivo%20da%20Computa%C3%A7%C3%A3o%20Forense.pdf) |
| 2 | [O processo de computação forense](#unidade-2-o-processo-de-computação-forense) | [PDF](2-Processo%20de%20Computa%C3%A7%C3%A3o%20Forense.pdf) |
| 3 | [Modalidades de perícia e suítes forenses](#unidade-3-modalidades-de-perícia-e-suítes-forenses) | [PDF](3-Per%C3%ADcia%20computacional%3B%20fundamentos,%20modalidades%20e%20su%C3%ADtes%20forenses.pdf) |
| 4 | [A IA na investigação forense](#unidade-4-a-ia-na-investigação-forense) | [PDF](4-A%20intelig%C3%AAncia%20artificial%20empregada%20na%20investiga%C3%A7%C3%A3o%20forense.pdf) |
| 5 | [Árvore de decisão, sistemas especialistas, lógica fuzzy e tipos de perícia](#unidade-5-árvore-de-decisão-sistemas-especialistas-lógica-fuzzy-e-tipos-de-perícia) | [PDF](5-Aux%C3%ADlio%20da%20IA%20nas%20etapas%20da%20computa%C3%A7%C3%A3o%20forense%20%E2%80%93%20parte%201.pdf) |
| 6 | [Visão computacional e dispositivos móveis](#unidade-6-visão-computacional-e-dispositivos-móveis) | [PDF](6-Aux%C3%ADlio%20da%20IA%20nas%20etapas%20da%20Computa%C3%A7%C3%A3o%20Forense%20%E2%80%93%20parte%202.pdf) |
| 7 | [Machine learning, mineração de processos, laudo e antiforense](#unidade-7-machine-learning-mineração-de-processos-laudo-e-antiforense) | [PDF](7-Aux%C3%ADlio%20da%20IA%20nas%20etapas%20da%20Computa%C3%A7%C3%A3o%20Forense%20%E2%80%93%20parte%203.pdf) |
| 8 | [Fechamento](#unidade-8-fechamento) | [PDF](8-Fechamento.pdf) |
| — | [Mapa: técnicas de IA e usos forenses](#mapa-técnicas-de-ia-e-usos-forenses) | — |
| — | [Glossário](#glossário) | — |

---

## A ideia central da disciplina

A disciplina tem quatro fios que atravessam todas as unidades:

1. **Preservar vem antes de investigar.** É a "dica de ouro" do fechamento. Uma evidência alterada, mesmo sem querer, pode anular toda a perícia. Por isso, cadeia de custódia, cópias bit a bit e hashes aparecem em quase todas as unidades.
2. **A perícia segue um processo.** Coleta → exame → análise → resultados. Em cada etapa, o material bruto vira algo mais refinado: mídias viram dados, dados viram informações e informações viram evidências. O produto final é o **laudo pericial**.
3. **A IA é apoio, não autoridade.** Ela entra principalmente na etapa de análise: triagem de grandes volumes, detecção de padrões e anomalias, correlação de eventos. A decisão final, a interpretação e a responsabilidade continuam com o perito.
4. **Imparcialidade e clareza.** O perito não pode fazer juízo de valor nem ter vínculo com as partes. O laudo precisa ser técnico, mas compreensível para juízes e advogados.

As Unidades 1 a 3 dão a base de computação forense: conceitos, processo, modalidades e ferramentas. As Unidades 4 a 7 mostram onde a IA ajuda: árvores de decisão, sistemas especialistas, lógica fuzzy, visão computacional, machine learning e mineração de processos. A Unidade 7 fecha com o laudo, que é onde todo o trabalho vira prova.

---

## Unidade 1: objetivo da computação forense

### Ciência forense e computação forense

- **"Forense"** é o que é próprio dos tribunais e do foro jurídico. **"Ciência"** indica um estudo sistemático, com procedimentos rigorosos e verificáveis.
- A **ciência forense** usa métodos científicos para investigar fatos, analisar evidências e subsidiar decisões da justiça. Ela reúne áreas como criminologia, medicina legal e psicologia, conforme o caso. Para Athayde (2019), é "a busca pela verdade", em apoio à justiça civil e criminal.
- A **computação forense** leva esse rigor científico para dispositivos, redes e dados eletrônicos. Seu objetivo é **identificar, preservar, analisar e apresentar evidências digitais** de forma tecnicamente confiável e juridicamente válida. Ela combina direito e ciência da computação.
- Outros nomes para a mesma área: perícia digital, forense digital, forense computacional.
- Para Dalla Vecchia (2019), forense computacional é o **exame técnico, feito por um especialista, de informações armazenadas em mídias digitais**, incluindo o hardware quando necessário. A perícia pode ser criminal, cível ou particular, quando uma empresa investiga sem envolver a justiça, ao menos no início.

**Crime cibernético**, segundo a Norton (2021), é todo crime executado on-line ou principalmente on-line: roubo de identidade, violações de segurança, pornografia de vingança, cyberstalking, assédio, bullying, exploração sexual infantil e até terrorismo. A perícia também examina ataques como ransomware, phishing e negação de serviço (DoS).

### As quatro perguntas do cientista forense

Segundo Arnes (2018), o cientista forense estabelece fatos que respondem a:

1. **O que** aconteceu?
2. **Como** aconteceu?
3. **Quem** esteve envolvido?
4. **Quando** aconteceu?

Nem sempre é possível responder com certeza total. Nesses casos, o profissional usa estatística e expressa os resultados **em termos de probabilidade**.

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
| **Evidência** | O vestígio que, depois de avaliado, analisado ou examinado, **comprovou vínculo direto** com o fato. No processo, é a **prova material** | Depois do exame e da análise |
| **Indício** | Circunstância conhecida, provada e relacionada ao fato, que permite, combinada com outros elementos, uma conclusão indutiva | No raciocínio sobre o caso |

- **Toda evidência é um indício, mas nem todo indício é uma evidência.** O indício pode ter natureza subjetiva e abrange todos os demais meios de prova.
- Os **indícios objetivos** nascem de uma evidência e sempre decorrem de um procedimento pericial. Na justiça, são chamados de **prova indiciária**.

> **Nota do resumo:** um exemplo para fixar. Num caso de vazamento, o pendrive encontrado na mesa do suspeito é um **vestígio**. Se o exame mostrar que ele contém os arquivos sigilosos copiados na data do vazamento, vira **evidência**. O fato provado de que o suspeito pediu demissão dois dias depois é um **indício**: sozinho não prova nada, mas reforça a conclusão quando combinado com a evidência.

### Dois princípios vindos da criminalística

- **Juízo de valor:** o perito precisa se despir de preconceitos. Se deixar a opinião pessoal sobre alguém guiar a análise, chega a conclusões não fundamentadas e prejudica a busca pela verdade.
- **Princípio da troca de Locard:** quando coisas ou pessoas entram em contato, sempre há transferência entre elas. Na forense digital, o alerta é que a evidência pode não ser só de quem a produziu: o próprio perito pode contaminá-la durante a investigação.

### Crimes cibernéticos: próprios e impróprios

Um cibercrime é qualquer delito que use computador, rede ou dispositivo de hardware. O dispositivo pode ser o **agente**, o **facilitador** ou o **alvo**. Muitos são crimes clássicos que só ganharam o poder da tecnologia (Velho, 2016).

| Tipo | Definição | Exemplos do material |
|---|---|---|
| **Próprio** (exclusivamente cibernético) | Só existe em ambiente computacional: a tecnologia é meio e objeto do delito | Criar e disseminar vírus e códigos maliciosos |
| **Impróprio** (aberto) | Usa a tecnologia, mas poderia acontecer sem ela | Ameaças e furtos |

### Para que serve a forense

- **Fins legais:** espionagem industrial ou política, roubo de identidade, extorsão, ameaças.
- **Ações disciplinares internas:** uso indevido de recursos da empresa, como acesso a sites ou e-mails indevidos, inclusive por quem foi vítima de engenharia social.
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

### Vários modelos, mesma lógica

Cada autor divide o processo à sua maneira, e não há modelo certo ou errado:

| Fonte | Etapas |
|---|---|
| SWGDE (grupo de trabalho científico sobre evidência digital), da IOCE (organização internacional de provas de computador) | Obtenção e coleta, identificação, preservação, análise e apresentação |
| Jordaan (2013), do DFIRLABS da África do Sul | Identificação, preservação, exame e análise, e apresentação em tribunal |
| Dalla Vecchia (2019) | Identificação, coleta, exame, análise e resultados |
| **Esta disciplina** | **Coleta, exame, análise e resultados** |

O termo "forense computacional" também é usado para qualquer investigação de ataque, mesmo sem envolver a justiça.

### O fluxo: de mídias a evidências

O diagrama da unidade (p. 4) mostra o que entra e o que sai de cada etapa:

| Etapa | Transforma | Atividades |
|---|---|---|
| **Coleta** | Mídias | Identificar, isolar a área, preservar dados, coletar evidências, garantir integridade, embalar, etiquetar e registrar a cadeia de custódia |
| **Exame** | → Dados | Identificar, extrair, filtrar e documentar |
| **Análise** | → Informações | Identificar e correlacionar pessoas, locais e eventos, reconstruir a cena e documentar |
| **Resultados** | → Evidências | Redigir o laudo e anexar evidências e documentos |

Uma seta liga o fim ao começo: as etapas podem se repetir quantas vezes forem necessárias.

### 1. Coleta

É a primeira fase, feita na cena do crime ou no local de busca e apreensão. Os dados do material **não podem ser alterados**.

**Cadeia de custódia** é uma das principais obrigações do perito: garantir a proteção e a integridade da prova, para que ninguém questione sua origem ou seu estado inicial. Qualquer suspeita pode anular a prova.

A primeira atitude é **preservar os dados digitais**: os equipamentos não podem ser usados de forma alguma. O que fazer depende do estado em que o equipamento é encontrado:

| Situação | Nome | O que fazer | Por quê |
|---|---|---|---|
| Desligado | **Post mortem** ("após a morte") | Manter desligado e proteger as mídias contra gravação para duplicá-las | Ligar o equipamento altera arquivos e datas de último acesso e cria arquivos temporários, mesmo sem nenhuma ação |
| Ligado | **Live forensics** (forense ao vivo) | Antes de qualquer ação, copiar a memória RAM | A RAM tem informações voláteis, que se perdem ao desligar |

A data e a hora do equipamento precisam ser registradas, porque ajudam a explicar inconsistências de horário nos arquivos (Dalla Vecchia, 2019):

1. Se o equipamento estiver **ligado**, verifique a data e a hora **antes** de desligar e retirar as mídias.
2. Se estiver **desligado**, retire as mídias, ligue a máquina **sem nenhuma mídia** e confira a data e a hora no setup.

Às vezes é preciso apreender o equipamento inteiro, e não só as mídias. Isso acontece quando há quesitos sobre o próprio equipamento (por exemplo, componentes falsificados) ou quando ele grava num sistema de arquivos proprietário, como alguns gravadores de vídeo (DVR).

Cuidados físicos na coleta:

- Identificar no local o que é útil: gabinetes, notebooks, tablets, HDs, pendrives, cartões de memória.
- Usar embalagens antiestáticas e com proteção contra quedas para mídias sensíveis.
- Fotografar ou filmar os itens e todo o ambiente. Etiquetar, embalar e lacrar.
- Descrever cada item em detalhe, para o caso de as etiquetas ou fotos se perderem.

**Duplicação (espelhamento):** antes da análise, faz-se uma cópia fiel do original, bit a bit, **incluindo a área não alocada** do disco. O disco de destino precisa ter capacidade igual ou maior. A análise é feita na cópia, e dá até para recuperar arquivos excluídos nela. Analisar a mídia original poderia alterar dados e comprometer a prova.

> **Nota do resumo:** a cópia vem acompanhada de um **hash**, uma espécie de impressão digital do conteúdo (MD5, SHA-1, SHA-256). Se um único bit mudar, o hash muda completamente. Calcula-se o hash do original e o da cópia: se forem iguais, a cópia é fiel. Recalculado depois, ele prova que nada foi alterado durante a investigação. A Unidade 3 e o [Modelo de Laudo Técnico](Modelo%20de%20Laudo%20T%C3%A9cnico.pdf) mostram isso na prática.

### 2. Exame

Aqui se aplicam **filtros, buscas por palavra-chave e recuperação de dados excluídos**. O objetivo é **reduzir a quantidade de dados** a analisar, descartando o que não interessa ao caso, como drivers e jogos.

- É uma etapa crítica: a análise parte do resultado do exame. Se uma parte do disco não for examinada, todo o processo pode ficar comprometido.
- O disco tem "camadas" (Almeida, 2011). Na mais superficial estão os arquivos visíveis do usuário. Nas mais internas estão arquivos ocultos, criptografados, temporários e apagados, fragmentos, bancos de dados e registros de impressão. Quanto mais fundo, mais complexa a exploração.
- **Indexação:** ao varrer todos os bits, localizam-se as assinaturas de arquivos conhecidas e monta-se um catálogo das cadeias alfanuméricas e de suas posições. Isso permite buscas rápidas por palavra-chave.

### 3. Análise

É a busca por vestígios ligados ao crime dentro do que foi extraído no exame.

- As autoridades precisam formular **quesitos claros e específicos**, como os tipos de arquivo procurados e nomes de pessoas ou empresas, que viram palavras-chave. Analisar manualmente todo o conteúdo seria inviável.
- O perito confere os resultados manualmente para decidir o que é evidência e vai para o laudo.
- **A análise pode voltar ao exame.** Exemplo do material: a autoridade pede buscas por X e Y. Na análise, o perito descobre que X e Y citam Z e uma "operação". Ele volta ao exame, acrescenta Z e "operação" aos filtros e analisa de novo, quantas vezes for preciso.
- Para Velho (2016), nesta etapa a intuição, a experiência e a habilidade técnico-investigativa do perito pesam tanto quanto a escolha das ferramentas.

### 4. Resultados

Os resultados são relatados num **laudo pericial** ou num **parecer técnico**. O documento traz a metodologia, os procedimentos aplicados, a relação das evidências encontradas e as respostas aos quesitos.

- O laudo é o principal documento emitido por um perito oficial.
- Deve ser claro e objetivo, evitar termos técnicos sempre que possível e ser **imparcial**: o perito observa, executa os procedimentos e relata o que encontrou, sem opinião pessoal.
- Depois da entrega, as autoridades podem devolver o laudo com dúvidas sobre os quesitos, e o perito presta os esclarecimentos.

> **Nota do resumo:** no processo judicial, o **laudo** é feito pelo perito nomeado pelo juiz. O **parecer técnico** costuma ser o documento do **assistente técnico** contratado por uma das partes, que acompanha e pode contestar a perícia. Essa figura reaparece na Unidade 7, na diligência.

O podcast da unidade comenta os desafios da área, como criptografia, esteganografia e o volume de dados. Esses temas voltam na Unidade 7, em antiforense.

### Para fixar

<details>
<summary>1. O perito encontra um computador ligado. O que ele faz primeiro?</summary>

Copia a memória RAM (live forensics), porque ela tem dados voláteis que se perdem ao desligar. Antes de desligar e retirar as mídias, também registra a data e a hora do equipamento.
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

### Seis modalidades de perícia

Todas seguem o mesmo rigor (integridade, autenticidade, nada de contaminação) e todas terminam num **laudo pericial** com os métodos, as evidências e as conclusões.

| Modalidade | Foco | Exemplo do material |
|---|---|---|
| **Informática forense** | Coletar, analisar e preservar evidências de crimes cibernéticos e incidentes de segurança | Vazamento de dados: os logs mostram acessos não autorizados aos servidores, e o exame revela que um funcionário copiou documentos para um dispositivo externo. Arquivos apagados recuperados confirmam o vazamento |
| **Recuperação de dados** | Reaver dados de dispositivos danificados, corrompidos ou formatados | Falha no armazenamento que a TI não resolveu: o perito acessa setores danificados, reconstrói arquivos e recomenda medidas preventivas |
| **Análise de malware** | Entender o comportamento, a origem e o impacto de vírus, worms, trojans, ransomware e spyware | Ataque de ransomware: o perito analisa as amostras em ambiente controlado e isolado (análise dinâmica), observando comunicações com servidores remotos e mudanças no sistema |
| **Auditoria digital** | Analisar logs e registros para verificar conformidade com políticas, normas e boas práticas | Empresa financeira: o perito examina datas e horários de acesso, logins com credenciais inválidas, acessos a áreas restritas e a configuração de firewalls |
| **Engenharia reversa** | Desmontar ou descompilar um programa para entender sua lógica | Malware novo: o perito converte o binário para linguagem de máquina e, se possível, para alto nível, e descobre como ele se espalha e quem pode tê-lo criado |
| **Crimes eletrônicos** | Investigar fraudes, invasões, phishing e disseminação de malware | Transações fraudulentas num banco: a trilha digital mostra credenciais obtidas por phishing e comunicação com servidores de controle dos criminosos |

> **Nota do resumo:** a análise de malware tem duas abordagens. Na **estática**, o código é examinado sem ser executado (é onde entra a engenharia reversa). Na **dinâmica**, o malware é executado num ambiente isolado (sandbox) para observar o que ele faz. O material cita só a dinâmica pelo nome.

### O que são suítes forenses

São **pacotes integrados de ferramentas** que apoiam todas as etapas do processo, num único ambiente:

- **Coleta:** imagens forenses bit a bit de discos, celulares, mídias removíveis e nuvem, com hashes para garantir a cadeia de custódia.
- **Exame:** recuperação de apagados, análise do sistema de arquivos, extração de metadados e de artefatos.
- **Análise:** correlação de dados, linhas do tempo, atividades do usuário e padrões suspeitos.
- **Resultados:** relatórios claros e auditáveis.

A padronização e a automação reduzem erros humanos e aumentam a confiabilidade.

### Quatro suítes conhecidas

| Suíte | Foco | Destaques |
|---|---|---|
| **EnCase Forensic** (OpenText) | Computadores, servidores, mídias e imagens de disco. Uma das mais tradicionais, usada por polícias e perícia oficial | Aquisição bit a bit com hash (MD5, SHA-1/SHA-256). Arquitetura modular: aquisição → processamento (indexa arquivos, metadados, registros, apagados e espaço não alocado) → análise (navegação, arquivos acessados, programas executados, e-mails; filtros, palavras-chave, expressões regulares e scripts) → relatórios. É considerada padrão de referência |
| **FTK Imager** (Exterro, parte do ecossistema FTK) | **Aquisição** e visualização, nas fases iniciais | Captura discos, pendrives, cartões, partições e a **RAM de sistemas ligados**. Copia todos os setores, inclusive não alocados, e calcula hashes. Permite navegar pelos arquivos para uma triagem rápida. Formatos RAW (dd), E01 e AFF. **Não é uma suíte completa de análise**: é o elo entre a coleta e as etapas seguintes |
| **Oxygen Forensics Suite** | **Celulares e nuvem** (Android e iOS) | Mensagens, chamadas, contatos, localização, fotos e dados de aplicativos de mensagem e redes sociais. Extração lógica, física e por backup. Análise de vínculos, linhas do tempo, geolocalização e contas sincronizadas na nuvem |
| **ProDiscover Forensic** | **Computadores**, inclusive coleta remota pela rede | Arquivos ativos, apagados e áreas não alocadas; metadados, registros, histórico de navegação e arquivos ocultos. Detecta ocultação simples (arquivos comprimidos, esteganografia simples). Muito usado em cursos pela abordagem didática |

O material lembra que existem muitas outras ferramentas. O [Modelo de Laudo Técnico](Modelo%20de%20Laudo%20T%C3%A9cnico.pdf), por exemplo, usa o FTK Imager para gerar a imagem `.E01` e o **Autopsy** para a análise.

### Caso prático: o FTK Imager na coleta

Uma empresa suspeita de vazamento depois da saída repentina de um funcionário. Antes de olhar o conteúdo do computador dele, os peritos usam o FTK Imager para criar uma **imagem forense** do disco. O original fica guardado como evidência, e a cópia é usada nas análises, inclusive em outras ferramentas.

**Curiosidade:** um arquivo pode "denunciar" sua própria alteração mesmo parecendo idêntico. Os metadados (data de criação, último acesso, permissões) e o hash mudam com qualquer modificação, até com uma simples abertura indevida. Assim o perito detecta manipulação ou quebra da cadeia de custódia.

### Questões reflexivas da unidade

- **O papel da forense diante de provas fáceis de copiar e alterar:** garantir integridade, autenticidade e rastreabilidade, com preservação do original, cópias forenses e registro da cadeia de custódia. Sem esse rigor, as provas podem ser invalidadas, mal interpretadas ou violar direitos, levando a decisões injustas.
- **Como a IA ajuda com grandes volumes:** automatizando a classificação de arquivos, a detecção de padrões e anomalias e a correlação entre fontes. Mas modelos têm vieses e erros: os resultados precisam ser analisados criticamente por especialistas, com transparência e explicabilidade. A IA é apoio, não substituta do julgamento do perito.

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

### A sinergia entre as áreas

A IA busca replicar a inteligência humana: processar informações, aprender com a experiência e resolver tarefas complexas. Diferente da programação tradicional, em que a máquina segue instruções fixas, ela usa algoritmos e modelos matemáticos para analisar grandes volumes de dados, achar padrões e generalizar. O **aprendizado de máquina** é o subcampo que faz o desempenho melhorar com o tempo. O desenvolvimento da IA traz desafios éticos e de segurança, que pedem abordagens responsáveis.

### Duas formas de detectar padrões em dados forenses

| Abordagem | Como funciona | Exemplo do material |
|---|---|---|
| **Aprendizado de máquina** | Treinado com dados de evidências, aprende a reconhecer padrões que indicam crime | Detectar e-mails de phishing por frases típicas, links maliciosos e técnicas de engenharia social |
| **Mineração de dados** | Encontra padrões em grandes volumes, mesmo os que não são óbvios para humanos | Detectar ataque pelo tráfego de rede anormal: aumento repentino ou protocolo/porta incomum |

A escolha do algoritmo depende do tipo de dados, do tamanho do conjunto e do objetivo da análise.

### Os cinco passos para aplicar IA

1. **Coletar os dados**, que devem representar o tipo de dado que o algoritmo vai analisar.
2. **Preparar os dados:** limpeza, remoção de valores ausentes e normalização.
3. **Escolher o algoritmo**, conforme os dados e os objetivos.
4. **Treinar** (se for aprendizado de máquina), com evidências reais ou dados simulados.
5. **Testar** num conjunto de teste, para avaliar o desempenho.

Aplicações citadas: **detecção de intrusão**, **análise de logs** de sistema e de rede, e **recuperação de dados** perdidos ou corrompidos.

### Cenário fictício: dados bancários comprometidos

Uma corporação financeira teve dados bancários confidenciais vazados. Os especialistas seguem os cinco passos:

1. **Coleta:** logs do servidor com IPs de acesso, quantidade de acessos simultâneos, portas usadas, usuário comprometido, histórico de acessos desse usuário, atividades realizadas e a função dele no servidor.
2. **Preparação:** limpeza dos logs, remoção de ausentes e normalização.
3. **Escolha:** um algoritmo de aprendizado de máquina capaz de lidar com dados multidimensionais.
4. **Treino:** com evidências reais de violações anteriores, para aprender padrões de comportamento malicioso.
5. **Teste:** nos dados do incidente atual, avaliando se o modelo detecta atividades suspeitas e correlaciona eventos.

Os resultados direcionam a investigação, as medidas corretivas e o reforço das defesas.

> **Nota do resumo:** o notebook [AlgoritmoSupervisionadoClassificacao.ipynb](C%C3%B3digos/AlgoritmoSupervisionadoClassificacao.ipynb) faz algo parecido em pequena escala. Ele treina uma regressão logística com eventos de login sintéticos (falhas nas últimas 24h, horário, país novo, IP externo, VPN, dispositivo novo, distância) e dá a probabilidade de um login novo ser suspeito.

### Onde a IA mais ajuda: na análise

A IA é usada sobretudo na **etapa de análise** do processo forense, para extrair insights e ajudar a entender as evidências. Seis formas:

| Técnica | O que faz na perícia |
|---|---|
| **Detecção de anomalias** | Aponta comportamentos incomuns em grandes volumes, destacando áreas de interesse |
| **Processamento de linguagem natural (PLN)** | Analisa e-mails e mensagens: sentimentos, entidades citadas e temas |
| **Agrupamento (clustering)** | Organiza os dados em grupos por similaridade, revelando padrões que escapam à análise manual |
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

### Árvore de decisão

Ao contrário da regressão linear, a árvore não é uma fórmula única: é uma **estrutura hierárquica de regras de decisão** em sequência.

- **Nós:** cada um faz uma pergunta sobre uma característica, como "o valor de X é maior que 5?".
- **Ramificações:** ligam os nós e representam as respostas possíveis.
- **Folhas:** os nós finais, com a decisão ou a classe.

Tecnicamente, cada nó interno compara uma variável com um limiar e divide os dados em subconjuntos cada vez mais homogêneos, até chegar às folhas. O exemplo da unidade (p. 6) seleciona transações:

```text
Transação
├── Crédito ──────────────────────────────── Não
└── Débito
    ├── antes das 20h ─────────────────────── Não
    └── depois das 20h
        ├── valor menor que R$ 10.000 ─────── Não
        └── valor maior que R$ 10.000 ─────── Sim
```

"Sim" são as transações que satisfazem todas as condições do caminho. Aqui, só débitos depois das 20h e acima de R$ 10.000. O PDF anexa o notebook `ExemploSistemaEspecialistaEFuzzyAula5.ipynb`, que não está nesta pasta.

### Sistema especialista

É um sistema que **simula o raciocínio de um especialista humano** num domínio (medicina, direito, finanças, computação forense). Ele avalia situações e emite recomendações com base em conhecimento estruturado. É usado para apoio à decisão, treinamento, simulação e padronização de procedimentos.

Sua marca é a **separação entre conhecimento e processamento**: o conhecimento fica explícito em regras e fatos, e um mecanismo à parte raciocina sobre ele. Isso facilita atualizar, expandir e **auditar** o sistema.

| Componente | Papel |
|---|---|
| **Base de conhecimento** | O "cérebro conceitual": regras SE–ENTÃO (ex.: SE a temperatura é alta E a pressão é baixa, ENTÃO o risco é elevado) e fatos sobre o problema |
| **Entrada de dados** | Dados de formulários, sensores, sistemas externos ou do usuário |
| **Motor de inferência** | O raciocínio lógico: aplica as regras aos fatos para chegar a conclusões |
| **Mecanismo de raciocínio** | Avalia alternativas, justifica e explica as decisões. Pode incluir lógica fuzzy, probabilidade ou aprendizado de máquina |
| **Interface do usuário** | Recebe perguntas e apresenta respostas e recomendações |

O motor de inferência trabalha de duas formas:

| Estratégia | Ponto de partida | Pergunta que guia |
|---|---|---|
| **Encadeamento para frente** | Os fatos disponíveis. Cada regra ativada gera fatos novos, que ativam outras regras | "Com base no que eu sei agora, o que posso concluir?" |
| **Encadeamento para trás** | Uma hipótese ou objetivo. O sistema procura regras que a sustentem e pede dados ao usuário quando falta algo | "O que precisa ser verdadeiro para essa conclusão valer?" |

Funcionamento geral: o usuário informa dados → eles viram fatos → o motor aplica as regras → o sistema processa e conclui → as conclusões são apresentadas. O computador **não "pensa"**: executa um conhecimento formalizado por humanos. Sistemas especialistas são a base para entender lógica fuzzy, sistemas híbridos e IA explicável (XAI).

> **Nota do resumo:** um exemplo forense de regra: "SE houve mais de 5 falhas de login E o acesso veio de um país novo E passou por VPN, ENTÃO classificar o evento como suspeito e priorizar a análise". Num encadeamento para trás, o sistema partiria da hipótese "o evento é suspeito" e pediria ao perito os dados que faltam para confirmá-la.

### Lógica fuzzy (nebulosa)

A lógica clássica só aceita verdadeiro ou falso (1 ou 0). A **lógica fuzzy** aceita **graus de verdade** entre 0 e 1, associados a termos como baixo, médio e alto. Isso aproxima o sistema do raciocínio humano em situações sem fronteiras rígidas.

O funcionamento tem cinco passos:

1. **Fuzzificação:** cada entrada numérica recebe um **grau de pertinência** a cada conjunto (baixo, médio, alto). Esses são os conjuntos **antecedentes**.
2. **Aplicação das regras:** regras SE–ENTÃO definidas por especialistas, com os conjuntos fuzzy nas condições.
3. **Inferência fuzzy:** cada regra é ativada em maior ou menor grau, e os resultados são combinados com operadores como mínimo, máximo ou produto. Saem os conjuntos **consequentes**.
4. **Defuzzificação:** o resultado fuzzy vira um número claro. O método mais comum é o **centro de gravidade**.
5. **Resultado:** um valor nítido ou uma ação concreta.

Vantagens destacadas: lida com incerteza e subjetividade, mantém as decisões explicáveis e **não depende de grandes volumes de dados**. A qualidade depende das regras e das funções de pertinência criadas pelos especialistas. Pode ser combinada com redes neurais e algoritmos genéticos em sistemas híbridos.

> **Nota do resumo:** um exemplo numérico. Com 7 tentativas de login falhas, a fuzzificação poderia dizer que esse valor é "médio" com grau 0,4 e "alto" com grau 0,6, em vez de escolher um só. A regra "SE tentativas é alto ENTÃO risco é alto" seria ativada com força 0,6, e a regra "SE tentativas é médio ENTÃO risco é médio", com 0,4. A defuzzificação combinaria as duas num único número de risco, como 72 numa escala de 0 a 100.

**Sistema especialista + fuzzy:** as regras passam a usar termos como baixo, médio e alto com funções de pertinência. O sistema deixa de tomar decisões abruptas e avalia níveis intermediários, sem perder a explicabilidade, porque as regras continuam legíveis. É útil em diagnóstico, avaliação de risco e forense, onde a informação raramente é precisa.

### Perícias forenses no meio digital

**Itens passíveis de perícia** vão muito além do computador: celulares, e-mails, perfis em redes sociais, histórico de navegação, mensagens, nuvem, servidores, aplicações web, logs, imagens, vídeos e metadados. Três cuidados:

- Dispositivos físicos pedem **bloqueadores de escrita** e imagens forenses.
- Evidências on-line são **voláteis**: podem ser apagadas a qualquer momento, e o tempo é crítico.
- A evidência é **distribuída**: uma única ação deixa rastros no dispositivo, no servidor, em caches, logs e backups.

**A internet como fonte de evidências:**

1. Delimitar o escopo: quais sites, perfis, domínios, fóruns ou serviços interessam.
2. Coletar: capturas de tela, download de páginas, ferramentas de arquivamento e registro de URLs, datas e horários.
3. Analisar: código-fonte, scripts, redirecionamentos, certificados digitais e logs de acesso (IPs, horários, tentativas de ocultar identidade).
4. Correlacionar dados abertos (**OSINT**, inteligência de fontes abertas): comentários, curtidas, seguidores e conexões podem revelar relações e autoria. Sempre confirmar em várias fontes.

**Nuvem:** os dados ficam com o provedor, não com o usuário.

- Identificar o serviço (armazenamento, e-mail, colaboração) e entender suas políticas de retenção, versionamento e logs.
- O acesso costuma depender de credenciais obtidas por ordem judicial ou da cooperação do provedor.
- A coleta inclui downloads controlados, exportação de históricos, versões anteriores de arquivos e logs de acesso.
- Os metadados (criação, modificação, compartilhamento) são valiosos para montar linhas do tempo.

**Imagens e vídeos falsos (deepfakes):**

1. **Origem:** quando e onde foi a primeira publicação. A busca reversa de imagens acha versões anteriores.
2. **Conteúdo:** inconsistências de iluminação, sombras, proporções, reflexos e compressão.
3. **Metadados:** dispositivo, data, local e histórico de edição. Mas metadados podem ser removidos ou alterados, então nunca bastam sozinhos.
4. **Contexto de disseminação:** quem compartilhou, em quais grupos, com que narrativa e objetivo. Às vezes o valor de prova está no impacto e na intenção, não só na falsificação.

**Crimes em serviços on-line e redes sociais:** fraudes, golpes, estelionato, crimes contra a honra, assédio, stalking, vazamento de dados, engenharia social e desinformação. O grande desafio é a **autoria**, por causa de perfis falsos e VPNs. O perito correlaciona registros de login, IPs, padrões de linguagem, horários e vínculos entre contas. Em crimes financeiros, rastreia transações, carteiras digitais e intermediários. A preservação precisa ser rápida, porque contas e conteúdos somem.

### Exercício: Forensic Lab, case #404

Um jogo em que o aluno é perito num caso de invasão e fraude, com uma barra de "integridade" do caso. O PDF traz só a descrição das fases e a resposta comentada:

| Fase | O que treina |
|---|---|
| 1 e 2: identificação e preservação | A **ordem de volatilidade** (RFC 3227, da IETF). Desligar o computador antes de coletar a RAM perde chaves de criptografia e processos ativos, e o jogo reduz a integridade |
| 3: análise técnica | Uso de visualizadores de metadados (EXIF) e analisadores de logs. O desafio é perceber que uma imagem foi editada no Adobe Photoshop, o que pode desqualificar a prova ou indicar autoria |
| 4: correlação e relatório | Montar uma linha do tempo clara para o juiz, coerente com os achados anteriores |

A lição: perícia digital não é "hackear", é um processo técnico e juridicamente rigoroso, em que cada erro fragiliza a prova.

> **Nota do resumo:** a RFC 3227 manda coletar primeiro o que some mais rápido. A ordem é: registradores e cache → tabelas de rede, processos e memória RAM → sistemas de arquivos temporários → disco → logs remotos e dados de monitoramento → configuração física e topologia da rede → mídias de arquivo (backups).

**Saiba mais:** o FBI usa IA e machine learning para triar grandes volumes de evidências (discos, imagens, celulares), priorizando arquivos relevantes. A interpretação final continua com o perito humano.

### Questões reflexivas da unidade

- **Integrar árvore, sistema especialista e fuzzy:** a árvore dá clareza estrutural, o sistema especialista registra regras explícitas e a fuzzy trata graus de evidência. Os cuidados: validar as regras com especialistas, documentar critérios, testar em vários cenários, não depender cegamente da automação e manter a decisão final humana.
- **Automação sem perder autonomia e imparcialidade:** a IA serve para triagem, padrões e priorização, como ferramenta de apoio, não como autoridade. O equilíbrio vem da validação humana, da auditoria dos modelos, da documentação do método e do conhecimento das limitações. O perito deve questionar o resultado do sistema e saber justificá-lo em juízo.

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

Porque é volátil (pode ser apagada ou alterada em segundos) e distribuída (deixa rastros em vários lugares). A coleta precisa ser rápida e documentada, com capturas, URLs, datas e horários.
</details>

<details>
<summary>5. No Forensic Lab, por que desligar o computador logo de cara é punido?</summary>

Porque viola a ordem de volatilidade: a RAM se perde ao desligar, levando chaves de criptografia e processos ativos. Num equipamento ligado, a RAM é coletada antes.
</details>

---

## Unidade 6: visão computacional e dispositivos móveis

### Um pouco de história

- **Anos 1960:** primeiros estudos sobre como extrair informação de imagens. Em **1966**, Marvin Minsky propôs no MIT fazer um computador reconhecer objetos, e o experimento revelou como o problema era difícil.
- **David Marr**, na obra *Vision*, descreveu a visão como um processo hierárquico: das bordas às representações tridimensionais.
- **Gonzalez e Woods** consolidaram o processamento digital de imagens: filtragem, segmentação e realce.
- **Anos 2010:** o aprendizado profundo e as **redes neurais convolucionais (CNNs)** superaram as abordagens clássicas. **LeNet** e **AlexNet** marcaram a virada.

A inspiração é a visão humana: a retina capta o estímulo e o córtex visual interpreta formas, contornos e relações espaciais, mesmo com objetos parcialmente ocultos ou mal iluminados.

### Os dados de treinamento

- O conjunto de imagens deve ser **numeroso, diverso e representativo**: o mesmo objeto em posições, cores, iluminações, ângulos e contextos diferentes.
- **ImageNet:** milhares de categorias. Só a classe "gato" tem mais de 1.800 imagens.
- **MNIST:** dezenas de milhares de dígitos manuscritos, cada um em estilos diferentes, todos com **28 × 28 pixels**.
- Datasets pobres causam **overfitting**, baixa generalização e erros recorrentes.
- Com poucas imagens, usa-se **data augmentation** (aumento de dados): rotação, espelhamento, inclinação, zoom, deslocamento e pequenas distorções geram novas amostras.
- As imagens precisam ter **tamanho padronizado**. Cada imagem é uma matriz de pixels: um valor por pixel em tons de cinza, três (R, G e B) em imagens coloridas.

### Como funciona uma CNN

```text
imagem (matriz de pixels)
  → convolução: filtros (kernels) percorrem a imagem e geram feature maps
  → função de ativação (introduz não linearidade)
  → pooling (reduz a dimensão)
  → ... repete em várias camadas: bordas → partes → objeto inteiro
  → flattening: os mapas viram um único vetor
  → camadas densas (fully connected), com dropout no treino
  → classe prevista

treino: forward pass → erro (função de perda) → backward pass (backpropagation) → ajuste dos pesos
```

- **Convolução:** um **filtro (kernel)**, pequena matriz de números, desliza pela imagem. Em cada posição combina os pixels com os valores do filtro (a operação I * K) e gera um **feature map** (mapa de características), que realça bordas, contornos e variações de intensidade. O passo do deslocamento é o **stride**. O mesmo filtro detecta a característica em qualquer posição da imagem. Camadas sucessivas extraem características cada vez mais abstratas.
- **Pooling:** reduz a dimensão dos feature maps, deixando o modelo mais eficiente e menos sensível a pequenas variações.
- **Padding:** preserva o tamanho da imagem e evita perder informação nas bordas.
- **Funções de ativação:** introduzem não linearidade, para aprender padrões complexos.
- **Flattening:** converte as matrizes num vetor coluna de N elementos, porque as camadas densas só aceitam entradas lineares. É o elo entre extrair características e decidir.
- **Camada densa:** cada neurônio recebe o vetor inteiro e combina as características para chegar à classe. O **dropout** desliga neurônios aleatoriamente no treino, reduzindo o overfitting.
- **Backpropagation:** no **forward pass**, os dados atravessam a rede até a saída. No **backward pass**, o erro calculado pela função de perda volta pelas camadas (regra da cadeia) e os pesos são ajustados. Otimizadores como **gradient descent**, **momentum** e **Adam** aceleram e estabilizam a convergência.

Configurar camadas, filtros e parâmetros é o grande desafio: exige teoria e muita experimentação.

> **Nota do resumo:** um exemplo de convolução. O filtro de borda vertical `[[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]]` aplicado sobre uma região com fundo escuro à esquerda e claro à direita, `[[0, 0, 9], [0, 0, 9], [0, 0, 9]]`, dá (−1·0 + 0·0 + 1·9) × 3 = **27**: forte resposta, há uma borda ali. Sobre uma região uniforme, o resultado seria **0**. O feature map é a coleção desses valores em todas as posições.

**YOLO (you only look once)** é um modelo de **detecção de objetos** baseado em CNN. Ele identifica e localiza os objetos numa **única passagem** pela imagem, tratando a detecção como um problema de regressão. Por isso é muito rápido e usado em tempo real: carros autônomos, drones e vigilância. O PDF anexa os notebooks `DetectorDeObjetosComYOLO.ipynb` e `Exemplo_Visao_Computacional_Deteccao_de_Bordas_V2.ipynb`, que não estão nesta pasta.

### Forense em dispositivos móveis e portáteis

Smartphones, tablets, notebooks e smartwatches concentram dados pessoais, profissionais e sensíveis. As etapas:

1. **Planejamento:** entender o contexto, os objetivos e o **escopo legal** (mandado judicial, autorização do dono). Definir o que é relevante (mensagens, chamadas, localização, mídia, aplicativos, navegação, metadados) e evitar coleta excessiva, que viola direitos.
2. **Identificação e preservação:** os dados são muito voláteis. Desbloquear, conectar à internet ou desligar errado pode alterá-los. Isole o aparelho com **modo avião** ou **bolsa de Faraday** e registre o estado inicial: modelo, fabricante, número de série, sistema, bateria, data e hora, condições físicas e o que aparecia na tela.
3. **Cadeia de custódia:** quem acessou, quando, por quê e em que condições, do primeiro contato ao laudo. Em celulares é ainda mais importante, porque a defesa questiona facilmente a integridade.
4. **Aquisição:**

   | Tipo | O que obtém | Limitação |
   |---|---|---|
   | **Lógica** | O que as interfaces do sistema expõem: contatos, mensagens, chamadas, alguns arquivos de apps | Não alcança dados apagados |
   | **Física** | Cópia bit a bit da memória, inclusive dados apagados | Complexa; muitas vezes impedida por criptografia, bloqueios de hardware e atualizações |
   | **Por backup** | Dados dos backups do aparelho | Usada em casos específicos |

   Em todos os casos, gerar **hashes** é indispensável para provar a integridade.
5. **Análise:** sistemática e **orientada por hipóteses**. Numa fraude, buscar comunicação entre envolvidos, apps suspeitos e transferências de arquivos. Em violência ou ameaça, mensagens, áudios, imagens e localização. Em empresas, vazamento, uso indevido de apps e acesso não autorizado.
6. **Interpretação contextual:** a localização pode vir de GPS, Wi-Fi ou torres de celular, cada uma com precisão diferente. Mensagens podem ter sido apagadas, editadas ou sincronizadas com a nuvem.
7. **Dados apagados e artefatos residuais:** fragmentos podem ser recuperados, mas nem sempre é possível saber quando ou como foram criados ou excluídos. Cuidado com conclusões.
8. **Documentação e laudo:** metodologia, ferramentas, preservação, aquisição e resultados, explicando as **limitações** (dados inacessíveis por criptografia, falhas de aquisição).
9. **Atualização constante:** sistemas, aparelhos e apps mudam rápido e tornam técnicas obsoletas.

### Questões reflexivas da unidade

- **Quem responde pelo erro de um sistema de visão?** Em geral, os humanos que projetaram o modelo, escolheram os dados e decidiram aplicá-lo. Erros vêm de dados enviesados, limites do modelo ou uso inadequado. Por isso: transparência, validação rigorosa e supervisão humana.
- **Riscos de decidir só pela classificação automática:** erros de classificação, vieses de treino e interpretação inadequada, com consequências graves em medicina ou segurança (diagnóstico errado, identificação equivocada de pessoas). O sistema deve apoiar, não substituir, a análise humana.
- **Qualidade dos dados:** dados incompletos, enviesados ou pouco representativos ensinam padrões errados. Seleção cuidadosa, diversidade e validação são o que torna o modelo robusto e justo.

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

Reduz a dimensão dos feature maps, deixando o modelo mais eficiente e menos sensível a pequenas variações locais na imagem.
</details>

---

## Unidade 7: machine learning, mineração de processos, laudo e antiforense

### Machine learning

É a área da IA que cria algoritmos capazes de **identificar padrões nos dados e fazer previsões ou tomar decisões sem que cada passo seja programado**. Os modelos se ajustam à medida que recebem dados novos.

**Linha do tempo:**

| Quando | Marco |
|---|---|
| 1950 | Alan Turing questiona se máquinas podem aprender |
| 1959 | Arthur Samuel cria o termo *machine learning* e um programa de damas que melhora com a experiência |
| 1960–1970 | Métodos estatísticos, foco em reconhecimento de padrões |
| 1980–1990 | Redes neurais e o algoritmo de retropropagação (Rumelhart, Hinton e Williams, 1986) |
| Século XXI | Explosão de dados digitais; recomendação, visão, voz, fraudes |
| Hoje | Assistentes virtuais, reconhecimento de voz, veículos autônomos |

**Algoritmo × modelo:** o **algoritmo** é o conjunto de métodos matemáticos usados para aprender. O **modelo** é o conhecimento resultante do treinamento, capaz de fazer previsões. Antes do treino, só existe o mecanismo; depois, um sistema que generaliza.

**Capacidades:** descobrir padrões automaticamente, prever resultados, gerar insights para decisões e processar milhões de registros com eficiência.

**Quatro abordagens:**

| Abordagem | Como aprende | Exemplos |
|---|---|---|
| **Supervisionado** | Com dados rotulados (já se sabe a resposta) | Filtro de spam, classificador de imagens |
| **Não supervisionado** | Com dados sem rótulo, buscando grupos, correlações e anomalias | Recomendação, detecção de fraudes |
| **Semissupervisionado** | Poucos dados rotulados e muitos sem rótulo | Quando rotular é caro |
| **Por reforço** | Um agente interage com um ambiente e recebe recompensas e punições | Robótica, jogos, planejamento sequencial |

### Principais algoritmos

| Algoritmo | Tipo | Como funciona | Exemplo do material | Limitação |
|---|---|---|---|---|
| **Regressão linear** | Regressão | Ajusta uma reta (ou plano) que minimiza o erro, por mínimos quadrados | Preço de imóveis | Só modela relações lineares; sensível a outliers |
| **Regressão logística** | Classificação binária | Aplica a função sigmoide a uma combinação linear e devolve uma probabilidade entre 0 e 1 | Churn, detecção de fraude | Supõe relação linear com o log das chances (log-odds) |
| **KNN** | Classificação | Olha os K vizinhos mais próximos e atribui a classe predominante. Não há treino de fato | Spam ou não spam | Lento com muitos dados; sensível à escala |
| **Naive Bayes** | Classificação | Teorema de Bayes, supondo variáveis independentes | PLN, análise de sentimentos | A suposição de independência nem sempre vale |
| **Árvore de decisão** | Classificação e regressão | Perguntas em sequência, divisões medidas por Gini ou entropia | Risco de crédito, apoio à decisão | Overfitting se crescer demais |
| **Random Forest** | Ensemble | Muitas árvores com amostras e variáveis aleatórias; votação ou média | Diagnóstico médico | Menos interpretável; mais custo computacional |
| **SVM** | Classificação e regressão | Hiperplano com margem máxima entre as classes; funções kernel para dados não separáveis | Reconhecimento facial | Escolher o kernel é difícil; caro em bases grandes |
| **K-means** | Clusterização | Agrupa em K clusters ajustando os centroides até estabilizar | Segmentação de clientes | Precisa definir K; sensível a outliers |
| **DBSCAN** | Clusterização | Agrupa por densidade; pontos isolados viram ruído | Detecção de anomalias, fraudes | Ajustar os parâmetros de densidade é difícil |
| **Perceptron** | Rede neural | Entradas ponderadas + função de ativação | Classificação binária simples | Só resolve problemas linearmente separáveis |
| **MLP** | Rede neural | Camadas ocultas treinadas por backpropagation | Dígitos manuscritos | Muitos dados e ajuste fino de hiperparâmetros |
| **Deep learning** | Redes profundas | Muitas camadas que extraem atributos automaticamente dos dados brutos | Visão, áudio, texto | Custo computacional alto (GPUs/TPUs) e grandes datasets |

Na tabela comparativa do PDF (pp. 15–16), a interpretabilidade cai à medida que a complexidade sobe: regressões e árvores são muito interpretáveis, e deep learning quase nada.

### Métricas de avaliação

Escolher a métrica é tão importante quanto escolher o algoritmo. Tudo depende do **impacto de cada tipo de erro** no mundo real.

**Matriz de confusão**, a base de tudo:

| | Previsto positivo | Previsto negativo |
|---|---|---|
| **Real positivo** | Verdadeiro positivo (VP) | Falso negativo (FN): deixou passar |
| **Real negativo** | Falso positivo (FP): alarme falso | Verdadeiro negativo (VN) |

| Métrica | O que mede | Quando priorizar |
|---|---|---|
| **Acurácia** | Proporção total de acertos | Classes equilibradas e erros de custo parecido. Engana em bases desbalanceadas |
| **Precisão** | Dos que o modelo chamou de positivo, quantos eram | Quando o **falso positivo** custa caro: bloqueio indevido de cartão, diagnóstico errado de doença grave |
| **Recall (sensibilidade)** | Dos positivos reais, quantos o modelo achou | Quando o **falso negativo** custa caro: fraude, diagnóstico, segurança |
| **F1-score** | Média harmônica de precisão e recall | Bases desbalanceadas; PLN, medicina, fraudes |
| **Curva ROC e AUC** | Taxa de verdadeiros × falsos positivos em vários limiares. AUC perto de 1 é excelente; perto de 0,5 é acaso | Comparar modelos probabilísticos sem fixar um limiar |
| **Validação cruzada (k-fold)** | Não é métrica, é estratégia: divide em k partes, treina em k−1 e testa na restante, k vezes | Bases pequenas; reduzir o risco de overfitting |

> **Nota do resumo:** as fórmulas são acurácia = (VP + VN) / total; precisão = VP / (VP + FP); recall = VP / (VP + FN); F1 = 2 · precisão · recall / (precisão + recall). Para ver por que a acurácia engana: em 1.000 transações com 10 fraudes, um modelo que diz "normal" para tudo acerta 990, ou seja, **99% de acurácia**. Mas seu **recall é 0**: não achou nenhuma fraude. É exatamente a Questão 2 da unidade.

### Mineração de processos

Área que une computação, gestão de processos e análise de dados para **extrair conhecimento de registros de eventos** (logs) de sistemas como ERP, CRM, sistemas hospitalares e bancários. Em vez de entrevistas e documentação, usa os dados reais para mostrar **como o processo de fato acontece**, e não como foi planejado.

Um log de eventos tem, no mínimo: identificação do caso (número do pedido, do paciente), atividade executada, data e hora, responsável e outros atributos.

**Etapas:** coleta dos logs → pré-processamento (limpar, padronizar e ligar cada evento a um caso e a uma linha do tempo) → **descoberta** do processo (modelos como redes de Petri ou BPMN gerados dos dados) → análise e avaliação (tempo de ciclo, frequência, retrabalho, paralelismo, conformidade) → melhoria.

**Três pilares**, usados em conjunto:

| Pilar | O que faz | Quando usar |
|---|---|---|
| **Descoberta de modelos** | Reconstrói automaticamente o fluxo real: sequências, paralelismos, ciclos e desvios. Revela retrabalhos e atalhos informais | Sem documentação atualizada, ou quando se suspeita que a prática diverge do modelo formal |
| **Verificação de conformidade** (*conformance checking*) | Compara os logs com um modelo de referência (regulatório, contratual, interno) e aponta desvios, omissões, atividades fora de ordem e etapas não autorizadas | Ambientes regulados: protocolos clínicos, prevenção à lavagem de dinheiro, auditorias públicas |
| **Melhoria contínua** | Usa as descobertas para eliminar gargalos, automatizar tarefas e redistribuir recursos, medindo o impacto | Busca de eficiência e redução de custos |

Usos citados: gargalos industriais, tempo de atendimento em hospitais, concessão de crédito, **desvios operacionais em órgãos públicos**, **comportamentos anômalos e fraudes** e conformidade regulatória. Exemplo do material: num pronto-socorro, os logs mostram grande espera entre pedir e fazer exames em certos turnos, e pacientes voltando à triagem por exames incompletos. A gestão reorganiza escalas e fluxos.

> **Nota do resumo:** o uso forense mais direto é a verificação de conformidade. Imagine um processo de pagamento cujo modelo é "solicitar → aprovar → pagar". Se o log mostrar o caso 1027 com "solicitar → pagar → aprovar", e sempre com o mesmo usuário fazendo as três etapas fora do expediente, há um desvio que merece investigação. A Questão 1 da unidade ensina a separar as causas: desvios **pontuais e aleatórios**, espalhados entre pessoas, sugerem falha operacional; desvios **frequentes e padronizados** sugerem falha estrutural do próprio desenho do processo.

### Laudo pericial

O laudo é o documento técnico que apresenta análises fundamentadas em evidências e conhecimento especializado. Ajuda a esclarecer o caso, identificar responsabilidades e embasar decisões judiciais. Deve ser **claro, objetivo e imparcial**, com linguagem técnica mas acessível a juízes, advogados e partes. Cada etapa precisa ser registrada, e o laudo segue normas técnicas e a legislação.

**Tópicos de um laudo:**

1. Identificação do perito (nome, formação, registro).
2. Qualificação do perito (formação, cursos, experiência, especializações).
3. Objeto da perícia (o que foi analisado: local, vestígios, documentos, equipamentos).
4. Metodologia utilizada (métodos, técnicas e procedimentos).
5. Resultados obtidos (dados quantitativos e qualitativos, observações, conclusões parciais).
6. Discussão e análise dos resultados (confronto com hipóteses, princípios científicos e normas).
7. Conclusões (claras, objetivas, fundamentadas, respondendo aos questionamentos).
8. Anexos e documentação complementar.
9. Assinatura e identificação do perito.

> **Nota do resumo:** o modelo da atividade, [Laudo pericial.docx](Laudo%20pericial.docx), segue esses tópicos e liga cada um a uma etapa do processo da Unidade 2: o **objeto** descreve a coleta; o **método** descreve o exame, a análise e a abordagem de IA (por que foi escolhida e como ajudou); os **resultados** narram os fatos sem concluir; a **discussão** reconstrói a cena do crime; as **conclusões** dizem quem fez o quê e quando, de forma imparcial. Já o [Modelo de Laudo Técnico](Modelo%20de%20Laudo%20T%C3%A9cnico.pdf) é um laudo real anonimizado, sem IA, útil para ver a linguagem: imagem `.E01` com hash MD5, formulário de cadeia de custódia, relatório do Autopsy e arquivo de hashes gravado em DVD.

**Integridade das provas** (Dalla Vecchia, 2019). O perito deve garantir que:

- nenhuma evidência seja alterada ou destruída;
- a cadeia de custódia seja estabelecida e mantida;
- num equipamento em uso, a intervenção seja a mais curta possível;
- informações fora do escopo não sejam divulgadas;
- nada impeça uma verificação futura, numa auditoria;
- todo o processo seja documentado, para poder ser reproduzido.

**Diligência:** quando o perito precisa de livros, documentos, dados ou dispositivos, ele os solicita por escrito, num **termo de diligência**, e guarda uma via assinada por quem forneceu. Se os itens não forem entregues, o termo vai para os autos. Os **assistentes técnicos** das partes acompanham a diligência. Sempre que possível, perito e assistentes fazem um laudo conjunto. Se discordarem, cada um faz o seu, registrando as divergências.

### Quesitos e imparcialidade

- **Quesitos** são as perguntas das partes que o perito deve responder. Costumam ser escritos por advogados sem domínio técnico, então o perito responde com base técnica e linguagem acessível.
- Quesitos contraditórios podem ser estratégia jurídica, e alguns são propositalmente superficiais. Os que não têm relação com o objeto técnico podem ser **indeferidos pelo juiz**.
- Não pode haver **vínculo** entre o perito e as partes. Se existir e não for declarado, o laudo perde credibilidade.

### Erros comuns numa perícia

Segundo Athayde (2019):

- Periciar um equipamento que é do funcionário, e não da empresa que pediu a perícia.
- Falta de planejamento: chegar sem discos suficientes, sem ferramentas para abrir o equipamento ou sem conhecimento do dispositivo.
- Não perceber que o equipamento tem **acesso remoto** antes de preservá-lo: terceiros podem alterar ou destruir os vestígios.
- Coletar sem experiência, sem preservar direito e até alterando a evidência. É um dos erros mais comuns.
- Documentar mal, sem cadeia de custódia, ou descrever um método que, reproduzido por outro perito, dá resultado diferente.
- **Inverter os discos na cópia**, gravando o disco vazio sobre os dados reais.
- Não validar o hash: a evidência passa a ser **inidônea** e compromete todo o trabalho.
- Fazer juízo de valor ou tomar uma premissa como verdadeira, excluindo as outras possibilidades.

O perito que comete erro pode responder pelo **art. 342 do Código Penal** (redação da Lei nº 10.268/2001): fazer afirmação falsa, negar ou calar a verdade como testemunha, perito, contador, tradutor ou intérprete. A pena é de **reclusão de dois a quatro anos e multa**.

### Antiforense

São técnicas criadas para inviabilizar, dificultar, iludir ou impossibilitar a análise forense (Velho, 2016). Dalla Vecchia (2019) as divide em três categorias:

**Destruição:** impedir a recuperação dos dados.

- **Física:** danificar o dispositivo (martelo, furadeira), tornando-o inutilizável.
- **Lógica:** **desmagnetização** de discos magnéticos (inutiliza o disco) ou **wipe**, que sobrescreve a mídia intencionalmente sem inutilizá-la.

**Ocultação:** esconder os dados.

- Apagar com "Del": o arquivo some do sistema de arquivos, mas continua fisicamente no disco.
- **Esteganografia:** esconde dados dentro de outro arquivo (imagem BMP, JPG ou PNG; vídeo; áudio), que continua funcionando normalmente. Bons algoritmos não mudam o tamanho do hospedeiro.
- **Slackering ou HDDS** (*hiding data in slack space*): esconde dados no espaço livre que sobra no fim dos clusters. O hospedeiro não pode crescer, encolher nem mudar de cluster, senão o dado escondido se perde ou se mistura.
- **ADS** (*alternate data stream*): recurso exclusivo do NTFS que anexa dados a um arquivo sem alterar o tamanho exibido.
- **HPA/DCO** (*host protected area / device configuration overlay*): áreas ocultas do disco, invisíveis ao sistema operacional. O HPA muda só o tamanho aparente do disco e pode ser desabilitado temporariamente sem alterar dados. O DCO também altera funcionalidades, e desabilitá-lo exige o comando `DEVICE_CONFIGURATION_RESET`, que modifica o disco permanentemente.

**Proteção:** a criptografia, a técnica mais usada.

| Tipo | Como funciona |
|---|---|
| **Tradicional** | Orientada a caracteres: substitui ou troca letras de posição, com a mesma chave para cifrar e decifrar. Simples o bastante para fazer à mão |
| **De chave única** | Qualquer dado binário, por computador, com uma só chave. Cifras **de fluxo** (bit a bit) ou **por blocos**. Rápida: cifra arquivos, partições ou mídias inteiras |
| **De chave pública** | Duas chaves, uma privada e uma pública. Mais lenta, mas a chave pública pode ser distribuída livremente |

> **Nota do resumo:** "tradicional" corresponde às cifras clássicas (César, transposição), e "de chave única" é a criptografia **simétrica** (como o AES). Na de chave pública, o material descreve a privada cifrando e a pública decifrando: esse é o uso para **assinatura digital**, que prova a autoria. Para **sigilo**, é o contrário: o remetente cifra com a chave **pública do destinatário**, e só a chave privada dele decifra.

O material lembra que essas técnicas também têm usos legítimos, como garantir a confidencialidade das informações.

### Os notebooks da unidade

A unidade anexa um `Códigos.zip`. Os três notebooks desta pasta, em [Códigos/](C%C3%B3digos/), cobrem as três abordagens de aprendizado. Todos geram dados sintéticos, treinam e depois pedem um caso pelo teclado:

| Notebook | Abordagem | O que faz |
|---|---|---|
| [Classificação](C%C3%B3digos/AlgoritmoSupervisionadoClassificacao.ipynb) | Supervisionado | Regressão logística que dá a probabilidade de um login ser suspeito |
| [Clusterização](C%C3%B3digos/AlgoritmoN%C3%A3oSupervisionadoClusterizacao.ipynb) | Não supervisionado | K-means com 4 grupos de transações financeiras e um gráfico valor × tentativas. Uma heurística aponta o grupo prioritário para investigação |
| [Q-Learning](C%C3%B3digos/AlgoritmoAprendizagemPorReforcoQLearning.ipynb) | Por reforço | Um agente aprende a decidir entre investigar, mandar para a fila ou ignorar alertas de um SOC (centro de operações de segurança), conforme o risco e a pressão de trabalho |

> **Nota do resumo:** dois cuidados ao estudar os resultados. Na clusterização, o texto do notebook chama o grupo anômalo de "Cluster 4", mas na execução ele aparece com o rótulo 1: os números do K-means são arbitrários. No Q-Learning, a política ideal seria ignorar no risco baixo, fila no médio e investigar no alto, e a política aprendida erra em 3 dos 6 casos, porque a taxa de aprendizado fixa com recompensas muito variáveis deixa a tabela ruidosa. Bom exemplo de por que o resultado da IA precisa ser conferido pelo perito.

### Questões reflexivas da unidade

- **Processo real muito diferente do documentado:** não culpe automaticamente as pessoas nem o desenho. Desvios pontuais, aleatórios e espalhados indicam falha operacional (erro humano, falta de treino). Desvios frequentes e padronizados indicam falha estrutural. A análise de variantes, de frequência de caminhos e as métricas de conformidade dão a evidência.
- **Alta acurácia com erros graves em casos críticos:** não é necessariamente um bom modelo. A acurácia mascara falhas, principalmente com classes desbalanceadas. Use recall, precisão, F1 ou matrizes de custo, e ajuste o algoritmo e o limiar ao contexto. Às vezes um modelo com acurácia menor, mas menos erros críticos, é melhor.
- **Até onde o perito interpreta:** o laudo equilibra descrição e interpretação fundamentada. O perito traduz as evidências para quem decide, mas só com base em evidências, métodos reconhecidos e critérios objetivos. A imparcialidade vem da transparência do método, da rastreabilidade dos dados, da justificativa das conclusões e de não extrapolar além do que os dados sustentam.

### Para fixar

<details>
<summary>1. Num detector de fraudes, o que é pior: falso positivo ou falso negativo? Que métrica priorizar?</summary>

Em geral o falso negativo (deixar a fraude passar), então se prioriza o recall. Se o custo do bloqueio indevido for muito alto, a precisão também pesa, e o F1 equilibra as duas.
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

Pode ser indeferido pelo juiz. De todo modo, o perito responde aos quesitos com base técnica, linguagem clara e imparcialidade.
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

Porque o arquivo só deixa de aparecer no sistema de arquivos: os dados continuam fisicamente no disco e podem ser recuperados. Destruição exige danificar a mídia ou sobrescrever os dados (wipe).
</details>

---

## Unidade 8: fechamento

A computação forense existe para **identificar, preservar, analisar e apresentar evidências digitais com validade técnica e jurídica**. A disciplina percorreu:

- as etapas do processo, da coleta ao laudo, com destaque para a cadeia de custódia e o rigor do método;
- os cuidados específicos de cada mídia: computadores, celulares, nuvem e serviços on-line;
- as suítes e ferramentas forenses, que exigem validação, documentação e reprodutibilidade;
- a IA como apoio técnico: árvores de decisão, sistemas especialistas, lógica fuzzy, visão computacional, machine learning, Q-Learning, clustering e mineração de processos;
- o laudo com auxílio de IA, que precisa ser transparente, fundamentado, tecnicamente justificável e **sempre de responsabilidade do perito**.

**Dica de ouro:** "na informática forense, preservar é mais importante do que investigar."

**Para ir além:**

- *POP Perícia Criminal 2024 – Informática Forense*, vol. 5: os procedimentos operacionais padrão, para quem quer atuar no campo forense nacional.
- Livro: DALLA VECCHIA, E. *Perícia digital: da investigação à análise forense* (2019).
- Documentário: *Citizenfour* (Laura Poitras, 2014), sobre Edward Snowden e vigilância em massa.
- Série: *CSI: Cyber* (CBS, 2015–2016), ficção sobre crimes digitais.

---

## Mapa: técnicas de IA e usos forenses

Uma visão de conjunto, montada com os exemplos do próprio material:

| Técnica | Unidade | Família | Uso forense citado |
|---|---|---|---|
| Detecção de anomalias | 4 | — | Destacar comportamentos atípicos; tráfego de rede incomum |
| PLN | 4 | — | E-mails e mensagens: entidades, temas, sentimentos; e-mails de phishing |
| Árvore de decisão | 5, 7 | Supervisionado, regras | Selecionar transações (débito depois das 20h acima de R$ 10.000) |
| Sistema especialista | 5 | Regras SE–ENTÃO | Apoio à decisão e padronização de procedimentos, com explicação |
| Lógica fuzzy | 5 | Raciocínio com incerteza | Graus de evidência em vez de sim/não |
| CNN e visão computacional | 6 | Deep learning | Identificar objetos, pessoas e padrões em imagens e vídeos |
| YOLO | 6 | Detecção de objetos | Localizar objetos em imagens e vídeos em tempo real |
| Regressão logística | 7 + notebook | Supervisionado | Probabilidade de login suspeito; fraude |
| K-means e DBSCAN | 4, 7 + notebook | Não supervisionado | Triagem de transações; DBSCAN marca anomalias como ruído |
| Q-Learning | 8 + notebook | Por reforço | Triagem de alertas: investigar, fila ou ignorar |
| Mineração de processos | 7 | Análise de logs de eventos | Desvios, conformidade e fraudes em processos |

Em todas, vale a mesma regra: a técnica **prioriza e sugere**, e o perito **valida, interpreta e assina**.

---

## Glossário

- **ADS (*alternate data stream*):** recurso do NTFS que anexa dados ocultos a um arquivo sem mudar o tamanho exibido.
- **Aquisição lógica / física:** extração do que o sistema expõe / cópia bit a bit da memória, inclusive apagados.
- **Assistente técnico:** profissional indicado por uma das partes para acompanhar a perícia.
- **Bloqueador de escrita:** dispositivo ou software que impede gravações na mídia durante a cópia.
- **Bolsa de Faraday:** invólucro que isola o aparelho de sinais de rede.
- **Cadeia de custódia:** registro contínuo de quem teve acesso à evidência, quando, por quê e em que condições.
- **Crime próprio / impróprio:** só existe no meio digital / usa o meio digital, mas existiria sem ele.
- **Data augmentation:** geração de novas imagens de treino por rotação, espelhamento, zoom etc.
- **Defuzzificação:** conversão do resultado fuzzy num número claro (ex.: centro de gravidade).
- **Diligência:** solicitação formal, pelo perito, de documentos, dados ou dispositivos necessários ao laudo.
- **E01:** formato de imagem forense (EnCase/Expert Witness), usado pelo FTK Imager. Outros: RAW (dd) e AFF.
- **Espelhamento:** cópia bit a bit de uma mídia, incluindo a área não alocada.
- **Esteganografia:** esconder dados dentro de outro arquivo que continua funcionando normalmente.
- **Evidência:** vestígio que comprovou vínculo direto com o fato; a prova material.
- **Feature map:** resultado da aplicação de um filtro de convolução sobre a imagem.
- **Hash:** "impressão digital" do conteúdo (MD5, SHA-1, SHA-256). Muda com qualquer alteração.
- **HPA/DCO:** áreas ocultas do disco, invisíveis ao sistema operacional.
- **Indício:** circunstância provada e relacionada ao fato, que apoia uma conclusão indutiva.
- **Laudo pericial:** documento técnico do perito com método, resultados, discussão, conclusões e respostas aos quesitos.
- **Live forensics / post mortem:** coleta com o equipamento ligado (RAM primeiro) / com ele desligado.
- **Locard (princípio da troca):** todo contato deixa transferência; o perito pode contaminar a evidência.
- **Matriz de confusão:** tabela com VP, VN, FP e FN de um classificador.
- **OSINT:** inteligência obtida de fontes abertas (perfis, comentários, conexões públicas).
- **Ordem de volatilidade (RFC 3227):** coletar primeiro o que se perde mais rápido, como a RAM.
- **Parecer técnico:** documento técnico, em geral do assistente técnico de uma parte.
- **Quesito:** pergunta formulada pelas partes ou pela autoridade, que o perito deve responder.
- **Slack space:** espaço livre no fim de um cluster, que pode esconder dados (slackering/HDDS).
- **Suíte forense:** pacote integrado de ferramentas para todas as etapas da perícia.
- **Vestígio:** qualquer objeto ou material encontrado que possa ser relevante.
- **Wipe:** sobrescrita intencional da mídia para impedir a recuperação dos dados.
