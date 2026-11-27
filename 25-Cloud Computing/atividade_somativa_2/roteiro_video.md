# Roteiro do vídeo: overview da arquitetura

Roteiro para gravar o vídeo de overview da Atividade Somativa 2, que o enunciado limita a **3 minutos**. Ele cobre os 15 pontos que você quer mostrar, com o tempo de cada trecho, a tela que deve estar aberta e o texto para falar. Antes de gravar, monte o protótipo seguindo o [guia passo a passo](guia_passo_a_passo.md).

## Índice

- [Como os 15 pontos cabem em 3 minutos](#como-os-15-pontos-cabem-em-3-minutos)
- [Preparação: abas abertas na ordem](#preparação-abas-abertas-na-ordem)
- [Roteiro com o texto para falar](#roteiro-com-o-texto-para-falar)
- [Como gravar](#como-gravar)
- [Como publicar no YouTube](#como-publicar-no-youtube)

## Como os 15 pontos cabem em 3 minutos

Em ritmo de apresentação, a fala costuma ficar perto de 150 palavras por minuto. É uma estimativa comum, não uma medida da sua voz. Em 3 minutos isso dá umas 450 palavras (150 × 3), e o texto abaixo tem 443, contadas com um script. Não sobra espaço para improvisar. Por isso alguns pontos próximos foram juntados num trecho só:

| Trecho | Tempo | Pontos da sua lista |
|---|---|---|
| 1. Abertura | 0:00 a 0:10 | 15 (contexto) |
| 2. Arquitetura e estratégia | 0:10 a 0:42 | 1, 2, 12, 15 |
| 3. Aplicações | 0:42 a 0:53 | 3 |
| 4. Hardware | 0:53 a 1:02 | 4 |
| 5. Conexões e firewall | 1:02 a 1:24 | 7, 8 |
| 6. Regras personalizadas | 1:24 a 1:35 | 9 |
| 7. Escalabilidade e imagem | 1:35 a 1:59 | 10, 11 |
| 8. Gerenciamento das máquinas | 1:59 a 2:08 | 14 |
| 9. Alertas e planos de ação | 2:08 a 2:28 | 5 |
| 10. Backups | 2:28 a 2:42 | 6 |
| 11. Custos | 2:42 a 2:52 | 13 |
| 12. Fontes e fechamento | 2:52 a 2:57 | 15 |

## Preparação: abas abertas na ordem

No vídeo não dá tempo de navegar pelo portal. Antes de gravar, abra uma aba do Chrome para cada tela, nesta ordem, da esquerda para a direita. Durante a gravação, passe para a próxima aba com **Ctrl + Tab**.

Para abrir todas de uma vez, cole este comando no PowerShell. Ele roda o script [abrir_abas.ps1](abrir_abas.ps1):

```powershell
# Abre as 15 abas numa janela nova do Chrome, na ordem do roteiro
powershell -ExecutionPolicy Bypass -File "C:\Users\marcos\Documents\GitHub\PUC\25-Cloud Computing\atividade_somativa_2\abrir_abas.ps1"
```

O script lê no Azure o nome atual da instância do VMSS e mostra no PowerShell o que conferir em cada aba. Os endereços das telas foram conferidos no portal em 23/11/2026. Se a Microsoft mudar o portal e alguma aba abrir na Visão geral do recurso, a lista diz onde clicar.

1. O arquivo [arquitetura.html](arquitetura.html). Arraste o arquivo para o Chrome e aperte **F11** para tela cheia.
2. `vmss-matricula-web`, **Instâncias**, a instância `vmss-matricula-web_6e0097fb`, **Executar comando**, com o resultado do script de conferência do passo 6 do guia já na tela. Rode o script uns minutos antes de gravar.
3. `sqldb-matricula`, **Editor de consultas**, com as 2 linhas da tabela na tela. A tabela já está criada, então cole e execute só o `SELECT` do passo 10 do guia (as 5 últimas linhas do script). O script inteiro daria erro, porque tentaria criar a tabela de novo.
4. `vmss-matricula-web`, **Visão geral**, onde aparecem o tamanho Standard_B2ats_v2 e a imagem de origem.
5. `vnet-matricula`, **Sub-redes**.
6. `nsg-web`, **Regras de segurança de entrada**.
7. Servidor `sql-matricula-f46844`, **Rede**, mostrando a regra de firewall `ip-administrador` e a região Canadá Central.
8. `wafpol-matricula`, **Regras personalizadas**.
9. `vmss-matricula-web`, **Dimensionamento**, com as duas regras de CPU.
10. A versão `1.0.0` da imagem `img-matricula-web`, na galeria `galmatricula` (**Visão geral**).
11. `vmss-matricula-web`, **Instâncias**. Se você usou a opção A ou B do passo 8, devem ser 2.
12. **Monitor**, **Alertas**, **Regras de alerta**, com a lista das regras.
13. Servidor `sql-matricula-f46844`, **Backups**, mostrando as restaurações disponíveis. A retenção configurada é de 7 dias, conferida no Azure em 23/11/2026.
14. **Análise de custo** da assinatura Azure for Students, com **Agrupar por** em **Resource group name**. Os valores aparecem em reais, e a linha tracejada é o orçamento de R$ 5.
15. O arquivo [arquitetura.html](arquitetura.html) de novo, para fechar.

Antes de gravar, confira o custo na análise de custo e troque o **[valor]** do trecho 11 pelo número que aparece.

## Roteiro com o texto para falar

### 1. Abertura (0:00 a 0:10)

**Tela:** aba 1, o desenho.

> Olá! Este é o overview da arquitetura do novo sistema de matrícula da PUCPR no Azure, montado na conta Azure for Students só com recursos gratuitos.

### 2. Arquitetura e estratégia (0:10 a 0:42)

**Tela:** aba 1. Aponte com o mouse cada parte do desenho enquanto fala dela.

> O enunciado fala em 10 mil matrículas, com pico de 20 mil, e num público 10 vezes maior, num sistema crítico. Com as perguntas de levantamento da Unidade 3, separei o sistema em partes: o estudante entra por um gateway com WAF, o site roda num conjunto de VMs que cresce sozinho, os dados ficam no banco SQL e a validação roda em segundo plano. Em azul está o que eu criei; o tracejado é pago e fica para produção.

### 3. Aplicações (0:42 a 0:53)

**Tela:** aba 2, depois aba 3.

> Esta é a aplicação: o site da matrícula respondendo dentro da instância. E aqui está a tabela de matrículas no banco, com as inscrições de teste.

### 4. Hardware (0:53 a 1:02)

**Tela:** aba 4.

> Cada instância é uma Standard_B2ats_v2, com 2 vCPUs amd, 1 GB de memória e disco SSD de 64 GB, segunda geração da série, que entram nos serviços gratuitos.

### 5. Conexões e firewall (1:02 a 1:24)

**Tela:** abas 5, 6 e 7.

> Tudo fica na rede vnet-matricula, sem IP público, e o grupo de segurança só libera HTTP da própria rede e nega SSH da internet. A conta de estudante só permite cinco regiões: usei Chile Central, a mais perto do Brasil. O banco gratuito não existe lá, então ficou no Canadá e só aceita o meu IP.

### 6. Regras personalizadas (1:24 a 1:35)

**Tela:** aba 8.

> Na política do WAF criei uma regra personalizada que bloqueia uma faixa de IP suspeita. Ela está em modo detecção, como a Unidade 6 recomenda no início.

### 7. Escalabilidade e imagem (1:35 a 1:59)

**Tela:** aba 9, depois aba 10.

> A escalabilidade é horizontal: se a CPU passar de 70%, entra mais uma instância; abaixo de 30%, sai uma. Toda instância nasce da versão 1.0.0 desta galeria, que é uma cópia da VM onde instalei o site. Assim todas as cópias são iguais, e uma versão nova pode ser aplicada aos poucos, que é a lição do caso CrowdStrike.

### 8. Gerenciamento das máquinas (1:59 a 2:08)

**Tela:** aba 11. Passe o mouse pelos botões Iniciar, Parar e Reiniciar.

> Aqui eu gerencio as máquinas: vejo o estado de cada instância, inicio, paro, reinicio ou atualizo para a versão mais nova da imagem.

### 9. Alertas e planos de ação (2:08 a 2:28)

**Tela:** aba 12.

> Os alertas avisam a equipe por e-mail quando o conjunto é parado e a cada ação da autoescala; em produção, também quando a CPU passar de 80%. Cada alerta tem um plano de ação com prioridade e tempo estimado, e o primeiro passo é ativar o plano de contingência.

### 10. Backups (2:28 a 2:42)

**Tela:** aba 13.

> Os dados ficam no banco, que faz backup automático e restaura qualquer momento dos últimos 7 dias. Os servidores não guardam dados: o backup deles é a imagem, que fica num grupo de recursos separado.

### 11. Custos (2:42 a 2:52)

**Tela:** aba 14.

> No Gerenciamento de Custos acompanho o gasto por grupo de recursos, com um orçamento que avisa por e-mail. Até agora, o custo é de [valor].

### 12. Fontes e fechamento (2:52 a 2:57)

**Tela:** aba 15.

> As decisões vêm do enunciado e das Unidades 3 a 8 da disciplina. Obrigado!

## Como gravar

1. **Ensaie duas vezes com cronômetro.** Se passar de 3 minutos, encurte os trechos 2 e 7, que são os mais longos.
2. **Grave com a Xbox Game Bar**, que já vem no Windows. Com o Chrome na frente, aperte **Windows + Alt + R** para começar e de novo para parar. **Windows + Alt + M** liga e desliga o microfone. O vídeo vai para a pasta **Vídeos\Capturas**. Ela grava só a janela do Chrome, e é por isso que tudo está em abas.
3. **Confira o áudio** nos primeiros segundos de um teste antes da gravação final.

## Como publicar no YouTube

1. Entre em youtube.com com a sua conta, clique em **Criar** e depois em **Enviar vídeo**, e escolha o arquivo.
2. Dê um título, como "Atividade Somativa 2: Cloud Computing PUCPR", e marque que **não é conteúdo para crianças**.
3. Em **Visibilidade**, escolha **Não listado**. Só quem tiver o link consegue assistir.
4. Copie o link e cole na seção 8 do [documento de justificativas](documento_justificativas.md).
