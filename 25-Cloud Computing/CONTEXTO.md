# CONTEXTO DA SESSÃO

- **Última atualização:** 2026-12-05 (gabarito do novo questionário de 10 questões)
- **Sessão nº:** 5
- **Status geral:** pronto para revisão (somativa 2: vídeo publicado, documento completo em .md e .docx, protótipo excluído do Azure; falta o usuário entregar no AVA)

## 1. Objetivo da tarefa
Estudar a disciplina Cloud Computing (PUCPR EAD). O usuário quer **aprender** o conteúdo, então o material de apoio é um resumo detalhado das 8 unidades em PDF.

## 2. Já feito ✅
- Sessão 1: criados [CLAUDE.md](CLAUDE.md) e [resumo.md](resumo.md), o resumo detalhado das 8 unidades com diagramas mermaid, perguntas de fixação, lições de custo e glossário.
- Entre as sessões, o usuário editou o título da Unidade 2 no resumo para incluir "TIC (Tecnologia da Informação e Comunicação)".
- Sessão 2: o usuário reexportou o PDF da Unidade 2 e adicionou o PDF 3.1. O [resumo.md](resumo.md) foi atualizado:
  - Unidade 2: tabela com os 3 exemplos completos de "como escolher" (pública × local × privada), a definição oficial de nuvem híbrida e uma pergunta de fixação nova.
  - Unidade 3: tabela de levantamento alinhada às 15 perguntas do infográfico do PDF 3.1.
  - Sumário: link da Unidade 2 corrigido e link do PDF 3.1 adicionado.
- Sessão 2: [CLAUDE.md](CLAUDE.md) atualizado: os infográficos não estão mais cortados, como ler a p. 10 da Unidade 2 e uma linha nova para o PDF 3.1.
- Sessão 2: resolvida a [atividade formativa 1](atividade%20forrmativa/atividade_1.md), sobre a estratégia de TIC na nuvem para uma agência de marketing de 15 pessoas. A solução usa Microsoft 365 e Azure (Brazil South), separa os recursos por modelo (SaaS, PaaS, IaaS, FaaS) e por local (nuvem ou escritório) e inclui segurança, custos e a ordem de implantação.
- Sessão 3: respondido um questionário antigo, de 5 questões (gabarito 1-D, 2-D, 3-D, 4-D, 5-B). Em 05/12/2026, o usuário trocou o [questionario.docx](questionario.docx) por um novo, de 10 questões.
- Sessão 5: respondido no chat o novo [questionario.docx](questionario.docx). O arquivo não foi alterado. Gabarito: 1-D, 2-D, 3-B, 4-D, 5-C, 6-B, 7-D, 8-D, 9-C, 10-D (justificativas na seção 5).
- Sessão 3: a pedido do usuário, a regra de revisar todo conteúdo do começo ao fim antes de entregar entrou no [CLAUDE.md raiz](../../CLAUDE.md), que vale para todos os repositórios. Em 2026-11-04, ela foi movida para o [CLAUDE.md global do usuário](../../../../.claude/CLAUDE.md), que vale para todas as sessões.
- Sessão 4: o [resumo.md](resumo.md) foi revisado com a skill `criar-doc`:
  - introdução diz para quem é e o que o leitor consegue fazer; "Sumário" virou "Índice";
  - cada diagrama ganhou uma explicação de como lê-lo, e a Unidade 7 ganhou um diagrama do gateway com dois servidores;
  - tabelas de preço e do caso CrowdStrike ganharam linha `Fonte:` com a página, e as diferenças de preço têm a conta;
  - correções: preços por região estão na p. 11 (e não pp. 11–13), "quase o dobro" é na verdade cerca de 62% a mais, o banco do diagrama da p. 5 é "SQL Data Warehouse", "robusto" trocado por palavras concretas, comandos da Nota da Unidade 4 com IP de exemplo copiável.
- Sessão 4: preparada a entrega da [Atividade Somativa 2](atividade_somativa_2/Orientação.pdf) (sistema de matrícula PUCPR; vídeo de no máximo 3 min só com recursos gratuitos):
  - [documento_justificativas.md](atividade_somativa_2/documento_justificativas.md): os 5 tópicos pedidos, com fontes nas Unidades 2 a 8; faltam o custo real e o link do vídeo (seções 7 e 8);
  - [guia_passo_a_passo.md](atividade_somativa_2/guia_passo_a_passo.md): 15 passos no portal para montar o protótipo gratuito (VNet, NSG, VM base → imagem 1.0.0 na galeria → VMSS, SQL oferta gratuita, política WAF sem gateway, alertas, orçamento);
  - [roteiro_video.md](atividade_somativa_2/roteiro_video.md): 12 trechos, 443 palavras (~2:57), cobrindo os 15 pontos que o usuário pediu;
  - [arquitetura.html](atividade_somativa_2/arquitetura.html) e [arquitetura.png](atividade_somativa_2/arquitetura.png): desenho (azul = criado no protótipo; tracejado = pago, só produção);
  - [criar_prototipo.sh](atividade_somativa_2/criar_prototipo.sh): script para o Cloud Shell (sintaxe conferida com `bash -n`), já com as correções descobertas na criação real.
- Sessão 4: **protótipo criado no Azure** pelo Claude, com o Azure CLI instalado localmente (o usuário autorizou e fez login com código). Recursos, todos com tags `projeto=matricula` e `ambiente=prototipo`:
  - `rg-matricula-pucpr` (Chile Central): `vnet-matricula`/`snet-web`, `nsg-web` (regras `Permitir-HTTP-da-VNet` 100 e `Negar-SSH-Internet` 110), `vmss-matricula-web` (Flexible, Standard_B2ats_v2, 1 instância `vmss-matricula-web_6e0097fb`, IP 10.0.1.5, site respondendo HTTP 200), `autoescala-matricula` (1–2, CPU >70%/<30%, e-mail), `wafpol-matricula` (Detecção, regra `BloquearIpSuspeito`), `ag-matricula-plantao`, `alerta-vmss-desalocado`;
  - servidor `sql-matricula-f46844` em **Canadá Central** com `sqldb-matricula` na oferta gratuita (AutoPause, GP_S_Gen5_2, backup local, retenção de 7 dias), login só Entra ID, firewall `ip-administrador` com o IP do usuário;
  - `rg-matricula-backup`: galeria `galmatricula`, definição `img-matricula-web` (Specialized, **TrustedLaunch**), versão 1.0.0;
  - orçamento `orcamento-matricula` (valor 5 por mês, e-mail a 50% e 100%) na assinatura. A moeda de cobrança da conta é o **real**, então o limite é de R$ 5, como mostra a Análise de custo;
  - VM base `vm-matricula-base` excluída depois de conferir a instância; 0 IPs públicos, balanceadores e gateways.
- Sessão 4: desenho, documento, roteiro, guia e script atualizados com o que foi criado de fato (regiões, B2ats_v2, banco no Canadá, sem regra de rede virtual).
- Sessão 4: a pedido do usuário, o Claude criou a tabela `dbo.matriculas` no `sqldb-matricula` pelo PowerShell, com login Entra ID (método no [CLAUDE.md](CLAUDE.md#conta-azure-do-usuário-azure-for-students)), usando o script do passo 10 do [guia](atividade_somativa_2/guia_passo_a_passo.md) em versão que pode ser repetida. O `SELECT` devolveu as 2 linhas esperadas: Ana Souza com "Gerar contrato" e Bruno Lima com "Aguardando validação". Uma segunda execução não duplicou nada, e o banco continua com `useFreeLimit: true`. O guia, o roteiro (aba 3) e o documento (seção 7) agora dizem que a tabela já existe e que, para o vídeo, basta rodar só o `SELECT`.
- Sessão 4: o usuário perguntou se o Claude gravaria o vídeo. A resposta foi não: não há ferramenta de navegador nesta sessão, e a narração precisa ser do aluno. Em vez disso, foi criado o [abrir_abas.ps1](atividade_somativa_2/abrir_abas.ps1), que lê no Azure os nomes atuais e abre as 15 abas do roteiro numa janela nova do Chrome. Os recursos dos 11 links de recurso foram conferidos com `az resource show`, e o script foi executado uma vez. O comando para rodá-lo está no [roteiro](atividade_somativa_2/roteiro_video.md#preparação-abas-abertas-na-ordem).
- Sessão 4: o usuário gravou e publicou o vídeo (não listado, https://youtu.be/98xLZ7WZnnI). O link abre por fora da conta: o oEmbed do YouTube devolveu o título "Atividade Somativa 2: Cloud Computing PUCPR".
- Sessão 4: revisado o [documento_justificativas.md](atividade_somativa_2/documento_justificativas.md) contra o [enunciado](atividade_somativa_2/Orientação.pdf). Os 5 tópicos, o escopo 10 vezes maior e o link do vídeo estão lá. Correções:
  - o usuário tinha escrito o custo como R$ 5,00/mês, que é o limite do orçamento. A API do Cost Management (custo real do mês, por grupo) devolveu R$ 0,00 nos dois grupos em 23/11/2026, e esse é o valor da seção 7;
  - nas Fontes, saiu "lista de serviços gratuitos conferida no portal", que nunca foi conferida, e entrou a Análise de custo;
  - na linha da galeria, "custa centavos, conferidos" virou "pode custar centavos, acompanhados".
- Sessão 4: gerado o [documento_justificativas.docx](atividade_somativa_2/documento_justificativas.docx) com o [gerar_docx.py](atividade_somativa_2/gerar_docx.py) (python-docx). O arquivo tem 7 páginas A4, índice clicável, tabelas com cabeçalho repetido, a figura da arquitetura, link do vídeo e número de página. Ele passou no validador da skill docx e foi conferido página a página num PDF exportado pelo Word.
- Sessão 4, em 24/11/2026: a pedido do usuário, o Claude **excluiu o protótipo** pelo Azure CLI. Primeiro foi o `rg-matricula-pucpr` (cerca de 3 min) e, depois que ele terminou, o `rg-matricula-backup` (cerca de 5 min).
  - Antes da exclusão, o Claude conferiu que o custo do mês era R$ 0,00, que o banco não tinha backups LTR e que não havia cofre de backup.
  - Na assinatura, sobraram só o `NetworkWatcherRG`, que foi criado pelo Azure e é gratuito, e o orçamento `orcamento-matricula`, mantido como alarme.

## 3. Em andamento 🔧
- Somativa 2: documento e vídeo prontos. Falta o usuário entregar o `.docx` no AVA.

## 4. Próximos passos (planejado) 📋
- Somativa 2: se o usuário enviar o documento da semana 3, juntar o conteúdo nele e gerar o `.docx` de novo.
- Somativa 2, em dezembro de 2026:
  1. conferir na Análise de custo se o custo ficou em R$ 0,00;
  2. se ficou, excluir o orçamento com `az consumption budget delete --budget-name orcamento-matricula`.

  O `NetworkWatcherRG` é gratuito e pode ficar.
- Aguardar a revisão do usuário sobre o [resumo.md](resumo.md), a solução da [atividade 1](atividade%20forrmativa/atividade_1.md) e o gabarito do questionário.
- Se o usuário quiser o gabarito dentro do [questionario.docx](questionario.docx), de 10 questões, marcar as alternativas e inserir as justificativas no próprio arquivo.
- Se o usuário trocar mais PDFs por versões completas, reler as imagens e atualizar o resumo.
- Possíveis extensões, só se o usuário pedir: um simulado com mais questões e um roteiro de prática no Azure.

## 5. Decisões e raciocínio 🧠
- O resumo segue a ordem do material e usa os exemplos do professor.
- Complementos que não estão nos PDFs (CaaS, BYOL, health probes, tags, comandos ssh/ping/telnet) ficam marcados como **Nota do resumo**.
- Nuvem híbrida: o cartão do glossário define como "nuvens públicas e privadas integradas"; o texto da unidade inclui também os servidores locais. O resumo registra as duas formas.
- O PDF antigo da Unidade 3 continua com o infográfico cortado na p. 20; a fonte das 15 perguntas é o PDF 3.1.
- Revisão da sessão 4: o negrito dos termos-chave foi mantido de propósito, porque ajuda a revisar; só foi cortado onde havia três ou mais por item. Os avisos do markdownlint que sobraram (`<details>`, títulos "Para fixar" repetidos, negrito como rótulo, estilo de tabela) são escolhas do resumo, não erros.
- Atividade 1: "em limite no orçamento" foi lido como **sem** limite, porque o enunciado continua com "o que tiver que ser contratado, será!". O provedor escolhido foi a Microsoft (Azure + Microsoft 365), pela identidade única, pela região no Brasil (LGPD e latência) e por ser o provedor usado no curso.
- Questionário de 10 questões (sessão 5):
  - Q1 D: o plano de ação tem ordem de prioridade pela criticidade, e o primeiro passo é ativar o plano de contingência (Unidade 5, p. 15).
  - Q2 D e Q6 B: pela "dica de ouro", reduzir o sizing do fornecedor sem a aprovação dele pode fazê-lo negar suporte (Unidade 3, p. 26).
  - Q3 B: a segurança preserva o dinheiro e a imagem da empresa (Unidade 6, pp. 4 e 16–17).
  - Q4 D: a TIC provê todos os recursos necessários, na nuvem, no local ou em nuvem privada (Unidade 2, p. 8). O "proativa" não está no texto do PDF.
  - Q5 C: o Aplicativo Web serve para "uma aplicação simples", com o banco vinculado "numa única tacada" (Unidade 4, p. 45).
  - Q7 D: o WAF é a camada na frente da aplicação pública (Unidade 6). Os termos "defesa em profundidade" e "assuma a violação" não estão nos PDFs.
  - Q8 D: o IaaS é o servidor "cru", totalmente configurável (Unidade 1, p. 6).
  - Q9 C: o volume anormal vindo de muitos IPs indica ataque ou bots, e não havia WAF (Unidades 4, p. 21, e 6, p. 6). "DDoS" não aparece nos PDFs.
  - Q10 D: começar com recursos mínimos e escalar, porque o tamanho ideal só aparece com o uso real (Unidade 3, pp. 22 e 28). Superdimensionar (p. 27) vale para um lançamento externo que expõe a imagem da empresa.

## 6. Estado do projeto / ambiente
- Pasta `25-Cloud Computing` dentro do repositório `PUC` (branch `main`). Contém 9 PDFs (8 unidades e o 3.1), o [questionario.docx](questionario.docx), a pasta [atividade forrmativa/](atividade%20forrmativa/), [CLAUDE.md](CLAUDE.md), [resumo.md](resumo.md) e este arquivo.
- O `git` não está no PATH; o usuário commita pelo GitHub Desktop.

## 7. Bloqueios e pendências ⚠️
- Somativa 2: a oferta gratuita do SQL foi confirmada pelo próprio Azure (`useFreeLimit: true`). As cotas de VM e disco (750 h de B2ats_v2, 2 discos P6) vêm do conhecimento do Claude, sem conferência na web, mas o custo real do mês deu R$ 0,00 nos dois grupos em 23/11/2026.
- Somativa 2: a atividade pede para revisar "o documento elaborado na semana 3", que não está no repositório; o documento de justificativas foi escrito do zero. Perguntar ao usuário se ele tem esse arquivo para juntar os dois.
- Somativa 2: o documento não tem o nome nem o RA do aluno. Perguntar se o AVA exige.
- Nenhum bloqueio nos links do [abrir_abas.ps1](atividade_somativa_2/abrir_abas.ps1). O usuário conectou o Claude in Chrome, e os nomes das telas foram conferidos no portal, lendo os links do menu lateral de cada recurso. Os nomes certos são `runcommands`, `queryEditor`, `subnets`, `inboundSecurityRules`, `networking`, `customrules`, `scaling`, `instances` e `longTermRetentionV2` (Backups do servidor SQL). O custo da assinatura fica em `costByResource`, e as regras de alerta ficam em `#view/Microsoft_Azure_Monitoring_Alerts/AlertRulesBlade/subscriptions~/["<assinatura>"]`. Um nome de tela errado faz o portal abrir a Visão geral.

## 8. Comandos úteis
- Extrair o texto de um PDF: veja o comando `pypdf` em [CLAUDE.md](CLAUDE.md#como-ler-os-pdfs).
- Infográfico com letra miúda: extrair a imagem embutida com `pypdf` (`page.images`), recortar e ampliar com o PIL (detalhes em [CLAUDE.md](CLAUDE.md#como-ler-os-pdfs)).
- Azure CLI no PowerShell: veja o bloco em [CLAUDE.md](CLAUDE.md#conta-azure-do-usuário-azure-for-students). Conferir o site na instância: `az vm run-command invoke -g rg-matricula-pucpr -n vmss-matricula-web_6e0097fb --command-id RunShellScript --scripts "hostname -I; systemctl is-active matricula.service"`.

- Gerar o `.docx` depois de editar o `.md`: `python atividade_somativa_2/gerar_docx.py atividade_somativa_2/documento_justificativas.md atividade_somativa_2/documento_justificativas.docx`. Para conferir as páginas, exporte em PDF pelo Word via COM (`Documents.Open` + `ExportAsFixedFormat(pdf, 17)`) e gere imagens com `pdftoppm -png -r 70`.
- O protótipo foi excluído em 24/11/2026. Se precisar dele de novo, recrie-o com o [criar_prototipo.sh](atividade_somativa_2/criar_prototipo.sh) no Cloud Shell. O comando de conferir o site e o [abrir_abas.ps1](atividade_somativa_2/abrir_abas.ps1) só funcionam com o protótipo criado.
- Custo real do mês por grupo (somente leitura): `az rest --method post` em `/subscriptions/<id>/providers/Microsoft.CostManagement/query?api-version=2023-03-01`, com corpo `type=ActualCost`, `timeframe=MonthToDate` e agrupamento por `ResourceGroupName`.

## 9. Como retomar
Leia este arquivo e o [CLAUDE.md](CLAUDE.md). Depois, pergunte ao usuário o que achou do [resumo.md](resumo.md), da [atividade 1](atividade%20forrmativa/atividade_1.md) e do gabarito do questionário, e siga a seção 4. Se o assunto for a Atividade Somativa 2, leia antes os arquivos da pasta [atividade_somativa_2/](atividade_somativa_2/).
