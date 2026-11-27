# Atividade Somativa 2: Sistema de Matrícula PUCPR na nuvem

Este documento apresenta a arquitetura proposta para o novo sistema de matrícula on-line da PUCPR no Microsoft Azure, com a justificativa de cada escolha. Ele cobre os cinco tópicos pedidos na atividade: arquitetura, provisionamento, gerenciamento e monitoramento, segurança, e redundância, escalabilidade, resiliência, backup e restore. No fim estão o protótipo criado na conta Azure for Students, só com recursos gratuitos, e o link do vídeo de overview.

## Índice

- [1. Contexto e requisitos](#1-contexto-e-requisitos)
- [2. Arquitetura proposta](#2-arquitetura-proposta)
- [3. Provisionamento e dimensionamento](#3-provisionamento-e-dimensionamento)
- [4. Gerenciamento e monitoramento](#4-gerenciamento-e-monitoramento)
- [5. Segurança](#5-segurança)
- [6. Redundância, escalabilidade, resiliência, backup e restore](#6-redundância-escalabilidade-resiliência-backup-e-restore)
- [7. Protótipo na conta Azure for Students](#7-protótipo-na-conta-azure-for-students)
- [8. Vídeo de overview](#8-vídeo-de-overview)
- [9. Fontes](#9-fontes)

## 1. Contexto e requisitos

O sistema tem dois fluxos. No primeiro, o estudante informa os dados, escolhe o curso, paga e envia os documentos, e o sistema avisa que os dados estão sendo processados. No segundo, o sistema confere sozinho o pagamento e os documentos, gera o contrato, libera a consulta do contrato para outros sistemas e dá as boas-vindas ao estudante.

O volume de inscrições, antes e depois da ampliação de escopo anunciada na semana 7:

| Situação | Média de inscrições | Pico de inscrições |
|---|---|---|
| Escopo original | 10.000 | 20.000 |
| Escopo ampliado (público 10 vezes maior) | 100.000 | 200.000 |

Fonte: enunciado da Atividade Somativa 2. Escopo ampliado = escopo original × 10 (10.000 × 10 = 100.000; 20.000 × 10 = 200.000).

Os picos acontecem nas aberturas de inscrição, em geral duas vezes por ano. Nesses períodos o sistema é crítico, porque sem ele não há matrícula, e depois da ampliação ele passa a ser fundamental para a estratégia da universidade.

Para transformar esses requisitos em decisões, usei as perguntas de levantamento da Unidade 3 (ficha do PDF 3.1). As respostas que mais pesaram:

| Pergunta da Unidade 3 | Resposta para o sistema de matrícula |
|---|---|
| Quantidade de usuários e pico | 100.000 inscrições em média e 200.000 no pico, concentradas em duas janelas por ano. O enunciado não informa quantos estudantes ficam conectados ao mesmo tempo, então a capacidade precisa crescer e diminuir sozinha |
| O sistema é crítico e funciona 24 horas? | Sim nos períodos de matrícula: exige redundância e plano de disaster recovery |
| Funcionalidades síncronas e assíncronas | Síncrono: o estudante preencher os dados e enviar pagamento e documentos. Assíncrono: validar pagamento e documentos e gerar o contrato (o próprio fluxo diz "avisaremos quando terminar") |
| Integrações | Outros sistemas consultam o contrato, o que pede uma API separada do site |
| Segurança | Aplicação aberta ao público, com dados pessoais: WAF na frente, LGPD |
| Autenticação e permissões | Login próprio para estudantes, SSO da PUCPR para funcionários e permissões pelo IAM do Azure |

## 2. Arquitetura proposta

![Arquitetura proposta](arquitetura.png)

O desenho mostra a arquitetura de produção. As caixas azuis foram criadas no protótipo gratuito, e as tracejadas são recursos pagos, que entram só em produção. O estudante e os outros sistemas entram pelo Gateway de Aplicativo com WAF. O gateway entrega as requisições ao conjunto de dimensionamento de VMs, que fica numa sub-rede protegida. As VMs gravam no Banco de Dados SQL e mandam a validação para uma fila, processada em segundo plano pelo Aplicativo de Funções.

| Componente | Papel no sistema | Por que essa escolha |
|---|---|---|
| Região Brazil South | Onde todos os recursos ficam | Os dados dos estudantes são pessoais, e a LGPD pesa a favor de mantê-los no Brasil. A latência também é menor para quem acessa daqui. O preço é mais alto: na Unidade 3 (p. 11), a mesma VM custa US$ 12,26 por mês no Brasil e US$ 7,59 nos EUA, cerca de 62% a mais (12,26 ÷ 7,59 ≈ 1,62), mas a lei e a experiência do estudante justificam |
| Gateway de Aplicativo com WAF | Porta de entrada única, balanceador de carga e firewall de aplicação | É o portão de entrada e o balanceador estudados nas Unidades 6 e 7. Ele testa a integridade de cada VM e só manda tráfego para as que respondem |
| Conjunto de dimensionamento de VMs (VMSS) | Roda o site da matrícula e a API de consulta do contrato | Cresce e diminui sozinho conforme a carga (Unidade 7). Para os picos previsíveis, prefiro várias VMs menores a uma VM gigante, porque assim uma falha derruba só parte dos usuários (Unidade 3) |
| Galeria de Computação | Guarda a imagem das VMs em versões (1.0.0, 1.0.1...) | Toda instância nasce da mesma versão, então as cópias são idênticas (Unidade 7) |
| Banco de Dados SQL | Guarda inscrições, pagamentos e contratos | É PaaS: o Azure cuida do sistema operacional e dos backups (Unidade 4) |
| Aplicativo de Funções e fila | Valida pagamento e documentos e gera o contrato, em segundo plano | Tira o processamento pesado das VMs do site, o papel do FaaS na Unidade 1. A fila segura os pedidos no pico, e o estudante recebe "estamos processando" na hora |
| Armazenamento de documentos | Guarda os arquivos enviados | Separa os arquivos do banco, que fica menor e mais rápido |

## 3. Provisionamento e dimensionamento

A Unidade 3 diz que não existe receita pronta para o tamanho dos recursos. Por isso o dimensionamento combina três abordagens do material:

1. **Superdimensionar no início.** O sistema é fundamental para a estratégia, e falhar numa abertura de matrícula afeta a imagem da universidade. Antes de cada janela, um agendamento da autoescala aumenta o número mínimo de VMs.
2. **Piloto e teste de carga.** O número de VMs para o pico de 200.000 inscrições sai de um teste de carga antes da primeira janela, e não de um chute. O enunciado não informa o volume de acessos simultâneos, que é o número que define a capacidade.
3. **Várias VMs menores.** Fora dos picos ficam no mínimo 2 VMs, para ter redundância. Nos picos, a autoescala acrescenta VMs conforme a CPU.

Em produção, as VMs seriam da série D, de uso geral. A série B, usada no protótipo, é feita para cargas que não usam a CPU cheia o tempo todo (Unidade 3), e um pico de matrícula usa. O tamanho exato e o custo mensal saem do teste de carga e da calculadora de preços do Azure. Por isso não estão aqui.

O banco é a parte mais difícil de escalar (Unidade 3). A arquitetura alivia o banco de dois jeitos: a validação roda em segundo plano, e os documentos ficam no armazenamento de arquivos, fora do banco.

## 4. Gerenciamento e monitoramento

Os alertas avisam a equipe de plantão por e-mail, por meio do grupo de ações. A Unidade 5 diz que um alerta sem plano de ação não serve para nada, então cada alerta tem a sua resposta:

| Alerta | Condição | Plano de ação | Prioridade | Tempo estimado |
|---|---|---|---|---|
| CPU alta | CPU média das VMs acima de 80% por 5 minutos | Conferir se a autoescala está criando instâncias. Se chegou ao máximo, subir o limite máximo | Alta no período de matrícula | 15 minutos |
| Conjunto parado | Alguém parou (desalocou) o conjunto de VMs | Confirmar se foi planejado. Se não, iniciar de novo e investigar no log de atividades | Crítica | 10 minutos |
| Ação da autoescala | A autoescala criou ou removeu instâncias | Acompanhar as métricas e conferir se o número de instâncias faz sentido para o horário | Média | 30 minutos |
| Orçamento | O gasto chegou a 50% e a 100% do orçamento mensal | Ver na análise de custo qual recurso subiu e se era esperado | Média | 1 dia útil |

Os tempos são metas propostas por mim, não números do material. Eles devem ser revistos depois da primeira janela de matrícula.

O **plano de contingência** vale para quando a equipe não sabe o que aconteceu nem quanto vai demorar. O primeiro passo do plano de ação é ativá-lo (Unidade 5). Ele prevê três medidas:
- uma página de aviso aos estudantes;
- inscrição manual no atendimento presencial;
- a prorrogação do prazo, combinada com a área acadêmica.

Outras práticas da Unidade 5 entram no gerenciamento:
- **Gestão à vista:** um painel com as métricas e os alertas em tempo real, para o time de monitoramento acompanhar as janelas de matrícula.
- **Planejamento com métricas:** a tendência de uso de uma janela ajuda a dimensionar a próxima e a pedir orçamento.
- **Desligamento automático:** os ambientes de desenvolvimento e homologação desligam fora do horário de trabalho. A produção fica sempre ligada.
- **Custos:** um orçamento com alertas no Gerenciamento de Custos e tags (`projeto`, `ambiente`) em todos os recursos, para separar a fatura por projeto e ambiente (Unidade 8).

## 5. Segurança

- **WAF:** a política começa em modo de detecção por cerca de um mês, para conhecer o tráfego normal sem bloquear estudantes. Só depois ela passa para prevenção (Unidade 6). Ela usa as regras gerenciadas do Azure e regras personalizadas, como o bloqueio de faixas de IP suspeitas.
- **Grupo de segurança de rede (NSG):** a sub-rede das VMs só aceita HTTP vindo de dentro da rede, ou seja, do gateway. O SSH vindo da internet é negado. A administração das VMs usa o "Executar comando" do portal, que exige login no Azure.
- **Banco de dados:** sem acesso público. Só a sub-rede das VMs conecta, por uma regra de rede virtual, e a opção que libera todos os serviços do Azure fica desligada. O login é só pelo Microsoft Entra ID, então não existe senha de banco para vazar.
- **Identidade:** login próprio para estudantes e SSO da PUCPR para funcionários. As permissões de quem administra a nuvem ficam no IAM do Azure, cada pessoa só com o que precisa (Unidade 3).
- **Dados pessoais:** tudo na região Brazil South, incluindo os backups, por causa da LGPD (Unidade 2).

## 6. Redundância, escalabilidade, resiliência, backup e restore

- **Redundância:** no mínimo 2 VMs atrás do gateway, que deixa de mandar tráfego para uma VM que não responde (Unidade 7). Se o próprio gateway falhar, o plano prevê um gateway reserva com outra configuração ou um balanceador de carga temporário. São as alternativas da reflexão da Unidade 8.
- **Escalabilidade:** horizontal, pelo VMSS. Entra uma instância quando a CPU média passa de 70% e sai uma quando fica abaixo de 30%, o exemplo de regra da Unidade 3. Nas janelas de matrícula, um agendamento sobe o mínimo antes do pico.
- **Instâncias a partir de uma versão de imagem:** a VM base, com o site instalado, foi capturada como a versão 1.0.0 na Galeria de Computação. O VMSS cria cada instância a partir dessa versão, resolvendo a "pegadinha" da Unidade 7: sem imagem personalizada, as réplicas nascem vazias. Uma atualização vira a versão 1.0.1 e é aplicada a poucas instâncias por vez, e a 1.0.0 continua disponível para voltar atrás. É a lição do caso CrowdStrike (Unidade 8): um update aplicado a todas as cópias ao mesmo tempo derruba todas juntas.
- **Resiliência:** a fila guarda os pedidos de validação. Se uma função falhar, o pedido continua na fila e é processado de novo, e o estudante não precisa reenviar nada.
- **Backup e restore:**
  - As VMs não guardam dados. O backup delas é a própria imagem, numa galeria em outro grupo de recursos (`rg-matricula-backup`), porque excluir o grupo da aplicação não pode apagar o backup (Unidade 3).
  - O banco faz backup automático e restaura qualquer momento dos últimos 7 dias.
- **Disaster recovery:** um plano passo a passo, com tempos e responsáveis. Ele é testado num ambiente paralelo antes de cada janela de matrícula, como no simulado da Unidade 7, sem derrubar a produção.
- **Boas práticas:** a ISO 27017 serve de referência para segurança na nuvem, sabendo que ela não garante que nada vai falhar (Unidade 8).

## 7. Protótipo na conta Azure for Students

A atividade pede só recursos da licença de estudante que não gerem custo adicional. Por isso o protótipo tem a mesma estrutura da produção, em tamanho mínimo:

| Recurso criado | Configuração | Por que não gera custo |
|---|---|---|
| Grupos de recursos `rg-matricula-pucpr` e `rg-matricula-backup` | Tags `projeto=matricula` e `ambiente=prototipo` | Grupos e tags são gratuitos |
| Rede `vnet-matricula`, sub-rede `snet-web` e NSG `nsg-web` | Regras personalizadas de HTTP e SSH | Redes virtuais e NSGs são gratuitos |
| Galeria `galmatricula`, imagem `img-matricula-web` versão 1.0.0 | Uma réplica, armazenamento padrão | A galeria é gratuita. O armazenamento da versão pode custar centavos, acompanhados no Gerenciamento de Custos |
| VMSS `vmss-matricula-web` | Standard_B2ats_v2 (2 vCPUs, 1 GB de memória), disco SSD P6 de 64 GB, autoescala de 1 a 2 instâncias, sem IP público | A B2ats_v2 e até 2 discos P6 estão nos serviços gratuitos da conta de estudante |
| Banco `sqldb-matricula` (servidor `sql-matricula-f46844`) | Oferta gratuita em Canadá Central, pausa automática ao atingir o limite, backup com restauração de 7 dias, firewall só para o IP do administrador e login só pelo Microsoft Entra ID. Tabela `dbo.matriculas` com 2 inscrições de teste | A oferta gratuita inclui o banco e os backups |
| Política WAF `wafpol-matricula` | Modo detecção, regra personalizada `BloquearIpSuspeito` | A política sozinha não tem custo. O custo do WAF vem do Gateway de Aplicativo, que não foi criado |
| Grupo de ações e alertas | E-mail, alerta do log de atividades, notificação da autoescala | Esses alertas e os e-mails do grupo de ações são gratuitos. O alerta de CPU, se criado, custa centavos por mês |
| Orçamento no Gerenciamento de Custos | R$ 5 por mês, com alertas a 50% e 100% | Orçamentos são gratuitos |

Não foram criados, por terem custo: Gateway de Aplicativo, balanceador de carga, IPs públicos, Aplicativo de Funções, conta de armazenamento e cofre do Azure Backup. Eles aparecem tracejados no desenho.

Três restrições da conta de estudante mudaram o protótipo em relação à produção:

1. **Regiões.** Uma política da assinatura ("Allowed resource deployment regions") só permite cinco regiões: Chile Central, Itália Norte, Canadá Central, Espanha Central e França Central. Brazil South não está entre elas. Escolhi **Chile Central**, a mais próxima do Brasil e, portanto, a de menor latência para os estudantes.
2. **Tamanho da VM.** A Standard_B1s não é oferecida em Chile Central. Usei a **Standard_B2ats_v2**, o outro tamanho gratuito citado na Unidade 3.
3. **Banco gratuito.** O Azure recusou a oferta gratuita do Banco de Dados SQL em Chile Central ("Provisioning of free limit database is not supported for provided service level objective or region"). Por isso o banco ficou em **Canadá Central**. Com a rede no Chile e o banco no Canadá, o Azure também recusou a regra de rede virtual ("Only resources in chilecentral can be ACL-ed to virtual networks in chilecentral"). O banco ficou fechado: aceita só o IP do administrador, com login pelo Microsoft Entra ID.

A terceira restrição mostra na prática a lição da Unidade 3 de manter os recursos que conversam entre si na mesma região. Em produção, tudo fica em Brazil South e a regra de rede virtual liga as VMs ao banco.

Fonte das restrições: política de regiões da assinatura e mensagens de erro do Azure durante a criação do protótipo, em 23/11/2026.

Custo do protótipo no mês, consultado em 23/11/2026: **R$ 0,00** em cada um dos dois grupos de recursos (a moeda de cobrança da conta é o real), conforme a Análise de custo do Gerenciamento de Custos, agrupada por grupo de recursos. Os R$ 5,00 por mês que aparecem na mesma tela são o limite do orçamento, e não o gasto.

## 8. Vídeo de overview

Link do vídeo no YouTube (não listado): https://youtu.be/98xLZ7WZnnI

## 9. Fontes

- **Enunciado da Atividade Somativa 2:** fluxo macro, volumes de 10.000 e 20.000 inscrições, criticidade e ampliação de escopo de 10 vezes.
- **Unidade 2:** região, LGPD e latência.
- **Unidade 3:** perguntas de levantamento (PDF 3.1), abordagens de dimensionamento, séries de VM, regra de autoescala de 70% e 30%, grupo de recursos e preços da VM B1s por região.
- **Unidade 4:** VMs, Banco de Dados SQL, Aplicativo de Funções e regras de firewall do banco.
- **Unidade 5:** alertas, métricas, plano de ação, plano de contingência, gestão à vista e desligamento automático.
- **Unidade 6:** WAF, modos de detecção e prevenção, regras personalizadas e Gateway de Aplicativo.
- **Unidade 7:** redundância, VMSS, imagem personalizada, backup e restore e plano de disaster recovery.
- **Unidade 8:** caso CrowdStrike, reflexão sobre a falha do gateway, ISO 27017 e tags.
- **Microsoft Azure:** lista de serviços gratuitos da conta Azure for Students; Análise de custo da assinatura, que mostrou R$ 0,00 nos dois grupos de recursos em 23/11/2026; política de regiões permitidas da assinatura e mensagens de erro recebidas ao criar o protótipo, também em 23/11/2026.
