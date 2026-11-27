# Guia: montando o protótipo gratuito no Azure

Este guia ensina a montar, pelo portal do Azure, o protótipo do sistema de matrícula da Atividade Somativa 2, usando só recursos gratuitos da conta Azure for Students. Ele foi escrito para quem está começando: cada passo diz o que fazer, por que fazer e o que você deve ver no final. Ao terminar, você terá na sua conta tudo o que o vídeo precisa mostrar, e o [roteiro do vídeo](roteiro_video.md) diz em que ordem mostrar. Há dois caminhos: o [caminho rápido](#caminho-rápido-o-script-no-cloud-shell), em que um script cria tudo sozinho, ou os passos de 1 a 13, clique a clique. Os dois criam exatamente os mesmos recursos.

> **Situação da sua conta, conferida em 23/11/2026.** O protótipo já foi criado na sua assinatura pelo Azure CLI, seguindo este guia. A conta impôs três diferenças:
> - ela só permite as regiões Chile Central, Itália Norte, Canadá Central, Espanha Central e França Central, e por isso tudo foi criado em Chile Central;
> - a Standard_B1s não existe em Chile Central, então foi usada a Standard_B2ats_v2;
> - a oferta gratuita do banco não existe em Chile Central, então o banco ficou em Canadá Central e sem a regra de rede virtual, que o Azure só aceita na mesma região.
>
> Use este guia para entender cada passo e para refazer o protótipo, se precisar.

## Índice

- [Caminho rápido: o script no Cloud Shell](#caminho-rápido-o-script-no-cloud-shell)
- [Antes de começar](#antes-de-começar)
- [Visão geral das etapas](#visão-geral-das-etapas)
- [Passo 0: conferir os serviços gratuitos e a região](#passo-0-conferir-os-serviços-gratuitos-e-a-região)
- [Passo 1: criar os grupos de recursos](#passo-1-criar-os-grupos-de-recursos)
- [Passo 2: criar a rede virtual](#passo-2-criar-a-rede-virtual)
- [Passo 3: criar o grupo de segurança e as regras de firewall](#passo-3-criar-o-grupo-de-segurança-e-as-regras-de-firewall)
- [Passo 4: criar a VM base e instalar o site](#passo-4-criar-a-vm-base-e-instalar-o-site)
- [Passo 5: transformar a VM numa imagem (versão 1.0.0)](#passo-5-transformar-a-vm-numa-imagem-versão-100)
- [Passo 6: criar o conjunto de dimensionamento a partir da imagem](#passo-6-criar-o-conjunto-de-dimensionamento-a-partir-da-imagem)
- [Passo 7: excluir a VM base](#passo-7-excluir-a-vm-base)
- [Passo 8: configurar a autoescala](#passo-8-configurar-a-autoescala)
- [Passo 9: criar o banco de dados gratuito](#passo-9-criar-o-banco-de-dados-gratuito)
- [Passo 10: ligar o banco à rede e criar a tabela](#passo-10-ligar-o-banco-à-rede-e-criar-a-tabela)
- [Passo 11: criar a política WAF com regra personalizada](#passo-11-criar-a-política-waf-com-regra-personalizada)
- [Passo 12: criar os alertas](#passo-12-criar-os-alertas)
- [Passo 13: configurar o controle de custos](#passo-13-configurar-o-controle-de-custos)
- [Passo 14: gravar o vídeo](#passo-14-gravar-o-vídeo)
- [Depois da gravação](#depois-da-gravação)
- [Como verificar se deu certo](#como-verificar-se-deu-certo)
- [Erros comuns](#erros-comuns)
- [Glossário rápido](#glossário-rápido)

## Caminho rápido: o script no Cloud Shell

O **Cloud Shell** é um terminal que roda dentro do portal do Azure. Ele já tem o Azure CLI, a ferramenta que cria recursos por comando, e já está logado na sua conta. O script [criar_prototipo.sh](criar_prototipo.sh) faz sozinho os passos 1 a 13 deste guia. A única exceção é a tabela do banco (passo 10, item 3), que você cria no portal.

Antes de rodar, o script confere três coisas:
- se a assinatura é a Azure for Students, e para se não for;
- se a região aceita a VM gratuita;
- se o banco ficou mesmo na oferta gratuita. Se não ficou, apaga o banco na hora.

Ele não cria IP público, balanceador nem gateway.

1. Leia antes a seção [Antes de começar](#antes-de-começar) e faça o [passo 0](#passo-0-conferir-os-serviços-gratuitos-e-a-região).
2. No portal, clique no ícone **>_** (Cloud Shell), na barra do topo, e escolha **Bash**.
3. Se ele perguntar sobre armazenamento, escolha **Nenhuma conta de armazenamento necessária** (No storage account required) e a assinatura **Azure for Students**, e clique em **Aplicar**. Não crie conta de armazenamento, porque ela é paga.
4. Na barra do Cloud Shell, clique em **Gerenciar arquivos** (Manage files), depois em **Carregar** (Upload), e escolha o arquivo `criar_prototipo.sh` desta pasta.
5. Digite o comando abaixo e aperte Enter. Ele usa Chile Central para as VMs e Canadá Central para o banco, as regiões que funcionaram na sua conta:

```bash
# Roda o script (VMs em Chile Central e banco em Canadá Central)
bash criar_prototipo.sh
```

6. Espere de 20 a 40 minutos. Cada etapa aparece como `=== N/13 ... ===`, e a captura da imagem mostra "ainda criando a imagem (N min)".
7. Se o Cloud Shell desconectar, o que acontece depois de um tempo sem você mexer, abra-o de novo, carregue o arquivo de novo e rode o mesmo comando. O script pula o que já existe e continua de onde parou.
8. Se aparecer `ERRO na linha ...`, copie a tela e me mande.
9. No fim, crie a tabela do banco no portal, seguindo o [passo 10](#passo-10-ligar-o-banco-à-rede-e-criar-a-tabela), item 3.

**Resultado esperado:** o resumo final lista os recursos dos dois grupos e mostra "IPs públicos, balanceadores e gateways na assinatura: 0".

**Diferenças em relação aos passos manuais:**
- O servidor do banco se chama `sql-matricula-` seguido de 6 caracteres do ID da sua assinatura, para ser único no mundo.
- A autoescala se chama `autoescala-matricula`.
- Os avisos vão para o e-mail da sua conta do Azure.
- O alerta de CPU (passo 12.4) não é criado, porque custa centavos.

## Antes de começar

**Por que você não vai receber cobrança.** A conta Azure for Students não tem cartão de crédito. O que você usa sai de duas fontes:
- das cotas gratuitas, como as horas de VM grátis por mês;
- do crédito de US$ 100 da conta.

Quando o crédito acaba, os recursos param, mas nada é cobrado de você. Mesmo assim, este guia tenta não gastar nem o crédito: cada passo diz o custo, com uma destas três marcas.

| Marca | Significado |
|---|---|
| **[grátis]** | Não consome crédito, desde que você siga a configuração do passo |
| **[centavos]** | Consome alguns centavos de dólar do crédito. O passo diz como evitar, se você quiser custo zero |
| **[não criar]** | Recurso pago. Ele aparece só no desenho, como proposta para produção |

O que é gratuito na sua conta:

| Recurso | Cota gratuita | Marca |
|---|---|---|
| VM Linux Standard_B1s ou Standard_B2ats_v2 | 750 horas por mês de cada tamanho. Uma VM ligada o mês inteiro usa de 720 a 744 horas (30 ou 31 dias × 24 h), então uma segunda VM só deve ficar ligada durante os testes e a gravação | [grátis] |
| Disco SSD Premium P6 (64 GB) | 2 discos | [grátis] |
| Rede virtual, sub-rede, grupo de segurança (NSG), grupos de recursos e tags | Sem limite prático | [grátis] |
| Galeria de Computação | A galeria é grátis; a versão de imagem ocupa armazenamento | [centavos] |
| Banco de Dados SQL, oferta gratuita | 100.000 segundos de vCore, 32 GB de dados e 32 GB de backup por mês | [grátis] |
| Política WAF sem gateway, alerta do log de atividades, notificação da autoescala e orçamento | Sem custo próprio | [grátis] |
| E-mails do grupo de ações | 1.000 por mês | [grátis] |
| Alerta de métrica (CPU) | Cerca de US$ 0,10 por mês | [centavos] |
| Gateway de Aplicativo, balanceador de carga, IP público, Azure Backup, Bastion, Firewall e proteção DDoS | Não são gratuitos | [não criar] |

Fonte: lista de serviços gratuitos e tabela de preços do Azure, segundo o que eu conhecia até 2026, e as Unidades 3, 4 e 6 da disciplina. Não consegui conferir na internet no dia em que escrevi este guia, por isso o passo 0 manda conferir na sua própria conta.

**Tempo:** reserve umas 3 horas. A captura da imagem e a criação do conjunto de VMs demoram alguns minutos cada.

**Nomes:** use exatamente os nomes deste guia. Eles aparecem no desenho, no documento e no roteiro do vídeo. O portal pode estar em português ou em inglês: quando o nome do botão for muito diferente, o nome em inglês vem entre parênteses.

## Visão geral das etapas

```mermaid
flowchart TD
    A[Passo 0: conferir gratuitos e região] --> B[Passos 1 a 3: grupos, rede e NSG]
    B --> C[Passo 4: VM base com o site]
    C --> D[Passo 5: capturar a imagem 1.0.0]
    D --> E[Passo 6: VMSS com 1 instância]
    E --> F{O site responde?}
    F -- Não --> G[Ver Erros comuns]
    G --> E
    F -- Sim --> H[Passos 7 e 8: excluir a VM base e ligar a autoescala]
    H --> I[Passos 9 e 10: banco SQL e conexão]
    I --> J[Passos 11 a 13: WAF, alertas e custos]
    J --> K[Passo 14: gravar o vídeo]
    K --> L[Depois: escalar para 0 instâncias]
```

Leia de cima para baixo. O ponto de decisão é o passo 6: só siga em frente quando a instância do conjunto de VMs responder com a página do site. A VM base só é excluída depois disso, porque até ali ela é a única cópia do site.

## Passo 0: conferir os serviços gratuitos e a região

**Por que:** a lista de serviços gratuitos muda com o tempo, e a assinatura de estudante só deixa criar recursos em algumas regiões.

1. No portal do Azure, digite **Serviços gratuitos** (Free services) na barra de pesquisa do topo e abra a página.
2. Confira se aparecem as **VMs Linux B1s ou B2ats v2** e os **discos gerenciados P6**. Se algum recurso deste guia não estiver na lista, pare e confira antes de criá-lo.
3. Escolha a região. A ideal seria **Brazil South**, por causa da LGPD, mas a sua assinatura só permite Chile Central, Itália Norte, Canadá Central, Espanha Central e França Central. A lista está em **Política**, **Atribuições**, "Allowed resource deployment regions". Use **Chile Central**, a mais perto do Brasil.
4. Anote a região escolhida. **Todos os recursos vão nela**, porque recursos em regiões diferentes conversam mais devagar (Unidade 3).

**Resultado esperado:** você sabe quais recursos são gratuitos e qual região vai usar.

## Passo 1: criar os grupos de recursos

**O que é:** um grupo de recursos é uma pasta que junta recursos de um projeto. **[grátis]**

**Por que dois grupos:** a Unidade 3 avisa que excluir um grupo apaga tudo o que está dentro. A imagem do servidor funciona como backup, então ela fica num grupo separado do sistema.

1. Pesquise **Grupos de recursos** e clique em **+ Criar**.
2. Assinatura: **Azure for Students**. Grupo de recursos: `rg-matricula-pucpr`. Região: a do passo 0.
3. Na aba **Marcas** (Tags), crie duas: `projeto` = `matricula` e `ambiente` = `prototipo`.
4. Clique em **Revisar + criar** e depois em **Criar**.
5. Repita tudo para o grupo `rg-matricula-backup`.

**Resultado esperado:** os dois grupos aparecem na lista de grupos de recursos.

> Nos próximos passos, preencha a aba **Marcas** de cada recurso com as mesmas duas tags. Elas permitem filtrar os custos por projeto e ambiente (Unidade 8).

## Passo 2: criar a rede virtual

**O que é:** a rede virtual (VNet) é a rede privada onde as VMs conversam entre si, sem passar pela internet. Ela é dividida em sub-redes. **[grátis]**

1. Pesquise **Redes virtuais** e clique em **+ Criar**.
2. Grupo de recursos: `rg-matricula-pucpr`. Nome: `vnet-matricula`. Região: a do passo 0.
3. Na aba **Segurança**, deixe **desmarcados** o Azure Bastion, o Firewall do Azure e a Proteção contra DDoS. Os três são pagos e caros.
4. Na aba **Endereços IP**, confira o espaço `10.0.0.0/16`. Edite a sub-rede que aparece (`default`): nome `snet-web`, intervalo `10.0.1.0/24`. Salve.
5. Preencha as marcas, clique em **Revisar + criar** e depois em **Criar**.

**Resultado esperado:** a rede `vnet-matricula` aparece com a sub-rede `snet-web`.

## Passo 3: criar o grupo de segurança e as regras de firewall

**O que é:** o grupo de segurança de rede (NSG) é um firewall com uma lista de regras: quem pode entrar, em qual porta. **[grátis]**

**Por que:** o site só deve receber acesso de dentro da rede. Em produção, esse acesso vem do gateway com WAF. O SSH, que dá acesso ao terminal da VM, fica fechado para a internet. Você vai administrar as VMs pelo portal, com o "Executar comando".

1. Pesquise **Grupos de segurança de rede** e clique em **+ Criar**. Grupo de recursos: `rg-matricula-pucpr`. Nome: `nsg-web`. Mesma região. Marcas. **Revisar + criar** e depois **Criar**.
2. Abra o `nsg-web`. Em **Configurações**, clique em **Regras de segurança de entrada** e depois em **+ Adicionar**. Crie a primeira regra personalizada:
   - Origem: **Marca de serviço**, `VirtualNetwork`.
   - Intervalos de portas de destino: `80`. Protocolo: **TCP**. Ação: **Permitir**.
   - Prioridade: `100`. Nome: `Permitir-HTTP-da-VNet`.
3. Crie a segunda regra personalizada:
   - Origem: **Marca de serviço**, `Internet`.
   - Portas de destino: `22`. Protocolo: **TCP**. Ação: **Negar**.
   - Prioridade: `110`. Nome: `Negar-SSH-Internet`.
4. Ainda no `nsg-web`, abra **Sub-redes**, clique em **+ Associar** e escolha `vnet-matricula` e `snet-web`.

**Por que a prioridade importa:** o Azure testa as regras do menor número para o maior e para na primeira que combina. Mesmo que alguém crie depois uma regra liberando SSH com número maior, a regra 110 vale antes. A internet já é bloqueada por uma regra padrão, mas a regra explícita deixa a intenção clara para quem ler.

**Resultado esperado:** o `nsg-web` mostra as duas regras e a associação com a `snet-web`. Toda VM criada nessa sub-rede passa a obedecer a essas regras.

## Passo 4: criar a VM base e instalar o site

**O que é:** uma VM comum onde você instala o site uma vez. No passo 5 ela vira a "forma" de todas as outras. **[grátis]**

1. Pesquise **Máquinas virtuais**, clique em **+ Criar** e depois em **Máquina virtual do Azure**.
2. Aba **Básico**:
   - Grupo de recursos: `rg-matricula-pucpr`. Nome: `vm-matricula-base`. Região: a do passo 0.
   - Opções de disponibilidade: **Nenhuma redundância de infraestrutura necessária**.
   - Tipo de segurança: deixe **Inicialização confiável** (Trusted launch), que é o padrão. Guarde essa escolha, porque ela volta no passo 6.
   - Imagem: **Ubuntu Server 24.04 LTS - x64 Gen2**, com a etiqueta de serviços gratuitos qualificados.
   - Tamanho: **Standard_B2ats_v2**, porque a B1s não existe em Chile Central. Se não aparecer, clique em **Ver todos os tamanhos** e procure a série B v2.
   - Autenticação: **Chave pública SSH**, usuário `azureuser`.
   - Portas de entrada públicas: **Nenhuma**.
3. Aba **Discos**:
   - Tamanho do disco do SO: **64 GiB (P6)**, porque é o tamanho que entra na cota gratuita de discos.
   - Tipo: **SSD Premium**.
   - Marque **Excluir com a VM**.
4. Aba **Rede**:
   - Rede virtual `vnet-matricula`, sub-rede `snet-web`.
   - IP público: **Nenhum**, porque o IP público é pago e o site não precisa dele.
   - Grupo de segurança da NIC: **Nenhum**, porque a sub-rede já tem o `nsg-web`.
   - Marque **Excluir NIC quando a VM for excluída**.
5. Aba **Gerenciamento**: deixe **Habilitar backup** desmarcado. O backup de VM é pago, e esta VM não vai guardar dados: o backup dela será a imagem do passo 5.
6. Aba **Monitoramento**:
   - Desmarque **Habilitar regras de alerta recomendadas**, porque essas regras são pagas.
   - Em diagnóstico de inicialização, escolha **Desabilitar**.
7. Aba **Marcas**: as duas tags. Clique em **Revisar + criar**.
8. A tela mostra um preço por hora da VM. É o preço de tabela: as horas gratuitas são descontadas depois. Clique em **Criar** e, na janela da chave, em **Baixar chave privada e criar recurso**. Guarde o arquivo `.pem` e não o compartilhe. Neste guia você não vai precisar dele.
9. Quando aparecer "Sua implantação foi concluída", abra a VM. Em **Operações**, clique em **Executar comando** e depois em **RunShellScript**. Cole o script abaixo e clique em **Executar**:

```bash
#!/bin/bash
# Cria a pasta do site e a página inicial do sistema de matrícula
mkdir -p /var/www/matricula
cat > /var/www/matricula/index.html <<'EOF'
<!doctype html>
<html lang="pt-BR">
<head><meta charset="utf-8"><title>Matrícula PUCPR</title></head>
<body style="font-family:sans-serif;max-width:640px;margin:40px auto">
<h1>Sistema de Matrícula PUCPR</h1>
<p>Protótipo da Atividade Somativa 2 (Cloud Computing).</p>
<p>Página servida por uma instância do conjunto de dimensionamento <b>vmss-matricula-web</b>.</p>
</body>
</html>
EOF
# Cria um serviço que serve a página na porta 80 com o Python que já vem no Ubuntu
# (assim não é preciso baixar nada da internet: a VM não tem IP público)
cat > /etc/systemd/system/matricula.service <<'EOF'
[Unit]
Description=Site do sistema de matricula
After=network.target

[Service]
ExecStart=/usr/bin/python3 -m http.server 80 --directory /var/www/matricula
Restart=always

[Install]
WantedBy=multi-user.target
EOF
# Liga o serviço agora e em toda reinicialização: é isso que faz as cópias da imagem já nascerem com o site
systemctl daemon-reload
systemctl enable --now matricula.service
# Espera 2 segundos para o servidor terminar de subir antes de testar
sleep 2
# Mostra o resultado: o serviço ativo e o título da página respondendo
systemctl is-active matricula.service
curl -s http://localhost | grep "<h1>"
```

**Resultado esperado:** depois de um ou dois minutos, a saída mostra `active` e a linha `<h1>Sistema de Matrícula PUCPR</h1>`. O site está rodando na VM. Na criação real, o `curl` rodou antes de o servidor subir e não mostrou o título, e é por isso que o script agora tem o `sleep 2`.

> Testei a parte do servidor de páginas (`python3 -m http.server`) no Windows, e ela responde com essa página. Os comandos `systemctl` só existem no Linux da VM e não puderam ser testados aqui.

## Passo 5: transformar a VM numa imagem (versão 1.0.0)

**O que é:** a imagem é uma cópia do disco da VM, com o site já instalado. A **Galeria de Computação** guarda essa cópia em versões numeradas (1.0.0, 1.0.1...). **[centavos]**, porque a versão ocupa armazenamento.

**Por que:** a Unidade 7 mostra a "pegadinha" do conjunto de dimensionamento. Sem imagem personalizada, as cópias nascem vazias, sem o site. Com a imagem, toda nova instância já nasce pronta.

1. Na VM `vm-matricula-base`, abra a **Visão geral** e clique em **Capturar** e depois em **Imagem**.
2. Grupo de recursos: `rg-matricula-backup`.
3. Compartilhar na Galeria de Computação do Azure: **Sim**. Galeria de destino: **Criar novo**, nome `galmatricula`. O nome da galeria não aceita hífen.
4. Estado do sistema operacional: **Especializado** (Specialized). A imagem especializada é uma cópia exata, que não exige preparar a VM antes.
5. Definição de imagem de destino: **Criar novo**. Nome `img-matricula-web`, Editor `pucpr`, Oferta `matricula`, SKU `web`.
6. Número da versão: `1.0.0`.
7. Replicação:
   - Contagem de réplicas: `1`.
   - Regiões de destino: só a sua.
   - Tipo de conta de armazenamento: **LRS Standard** (Standard_LRS), a opção mais barata.
8. Marcas, **Revisar + criar** e depois **Criar**. A captura leva de 5 a 20 minutos.

**Resultado esperado:** no grupo `rg-matricula-backup`, abra a galeria `galmatricula`, depois a definição `img-matricula-web` e depois **Versões**. A versão `1.0.0` aparece com o estado **Êxito** (Succeeded).

## Passo 6: criar o conjunto de dimensionamento a partir da imagem

**O que é:** o conjunto de dimensionamento de máquinas virtuais (VMSS) é um grupo de VMs idênticas que o Azure aumenta ou diminui sozinho. **[grátis]** com até 2 instâncias, porque cada uma usa um disco P6 e horas de VM da cota. A segunda instância só deve ficar ligada durante os testes e a gravação, senão as duas juntas passam das 750 horas do mês.

1. Pesquise **Conjuntos de dimensionamento de máquinas virtuais** e clique em **+ Criar**.
2. Aba **Básico**:
   - Grupo de recursos: `rg-matricula-pucpr`. Nome: `vmss-matricula-web`. Região: a do passo 0. Zona de disponibilidade: nenhuma.
   - Modo de orquestração: deixe o padrão, **Flexível**.
   - Tipo de segurança: **Inicialização confiável**, igual à VM base.
   - Imagem: clique em **Ver todas as imagens**. Abra a aba **Minhas imagens** ou **Imagens compartilhadas** e escolha `img-matricula-web`. Ela traz a versão mais recente, a 1.0.0.
   - Tamanho: **Standard_B2ats_v2**, o mesmo da VM base.
   - Dimensionamento: **Manual**, com **1** instância. A autoescala entra no passo 8, depois que a VM base for excluída.
   - A conta de administrador não aparece, porque a imagem especializada já traz o usuário da VM base. Se aparecer, use `azureuser` e chave SSH.
3. Aba **Discos**: **SSD Premium**. O tamanho vem da imagem: 64 GiB.
4. Aba **Rede**:
   - Rede virtual `vnet-matricula`. Edite a interface de rede: sub-rede `snet-web`, grupo de segurança da NIC **Nenhum**, IP público **Desabilitado**.
   - Balanceamento de carga: **Nenhum**, porque o balanceador é pago.
5. Aba **Gerenciamento**: política de atualização **Manual**. Diagnóstico de inicialização: **Desabilitar**.
6. Marcas, **Revisar + criar** e depois **Criar**.
7. Quando terminar, abra o `vmss-matricula-web`, clique em **Instâncias** e espere a instância ficar **Em execução**. Clique no nome dela, abra **Executar comando** e depois **RunShellScript**, e rode:

```bash
# Mostra o IP privado da instância (cada cópia tem um IP diferente, na faixa 10.0.1.x)
hostname -I
# Confirma que o serviço do site, que veio pronto na imagem, está ativo
systemctl is-active matricula.service
# Busca a página no próprio servidor e mostra só o título
curl -s http://localhost | grep "<h1>"
```

**Resultado esperado:** a saída mostra um IP `10.0.1.x`, a palavra `active` e o título da página. Essa instância nasceu da versão 1.0.0 com o site funcionando, sem você instalar nada nela.

## Passo 7: excluir a VM base

**Por que:** a cota gratuita tem 2 discos P6. Com a VM base e duas instâncias seriam 3 discos, e o terceiro seria cobrado. A VM base já cumpriu o papel dela: o site agora está guardado na imagem 1.0.0. **[grátis]**

1. Abra a `vm-matricula-base` e clique em **Excluir**.
2. Marque a exclusão do **disco do SO** e da **interface de rede**. Confirme.

**Resultado esperado:** a VM some da lista. A galeria e o VMSS continuam lá.

## Passo 8: configurar a autoescala

**O que é:** regras que aumentam ou diminuem o número de instâncias conforme o uso da CPU. **[grátis]**

**Por que:** é a escalabilidade horizontal da Unidade 7, com a regra de exemplo da Unidade 3: mais uma instância acima de 70% de CPU, uma a menos abaixo de 30%. O máximo fica em 2 para não passar da cota gratuita de discos. Em produção, o máximo seria bem maior.

1. No `vmss-matricula-web`, abra **Dimensionamento** (Scaling) e escolha **Dimensionamento automático personalizado** (Custom autoscale).
2. Modo: **Dimensionar com base em uma métrica**. Limites de instâncias: mínimo `1`, máximo `2`, padrão `1`.
3. Clique em **Adicionar uma regra**:
   - Métrica: **Porcentagem de CPU** (Percentage CPU). Operador: **Maior que**. Limite: `70`. Duração: `10` minutos.
   - Operação: **Aumentar contagem em** `1`. Resfriamento: `5` minutos.
   - Clique em **Adicionar**.
4. Adicione a segunda regra: **Menor que** `30`, operação **Diminuir contagem em** `1`.
5. Abra a aba **Notificar** e coloque o seu e-mail, para receber um aviso a cada ação da autoescala.
6. Clique em **Salvar**.

**Resultado esperado:** a tela de dimensionamento mostra as duas regras e os limites de 1 a 2 instâncias.

**Para o vídeo mostrar 2 instâncias**, escolha uma opção:
- **Opção A, teste real.** Em **Executar comando** da instância, rode o script abaixo. Em uns 15 minutos, a autoescala cria a segunda instância e você recebe o e-mail.
- **Opção B, mais rápida.** Antes de gravar, mude o mínimo para `2` e salve. Depois da gravação, volte para `1`.

```bash
# Ocupa a CPU por 15 minutos para a autoescala perceber a carga; para sozinho no fim
nohup timeout 900 sh -c 'while :; do :; done' > /dev/null 2>&1 &
echo "Teste de carga iniciado por 15 minutos"
```

> Este script não foi testado aqui. As VMs da série B trabalham com "créditos" de CPU: se a instância estiver ligada há pouco tempo e os créditos acabarem, a CPU fica limitada e a regra pode não disparar. Nesse caso, use a opção B.

## Passo 9: criar o banco de dados gratuito

**O que é:** o Banco de Dados SQL do Azure é um banco gerenciado (PaaS): o Azure cuida do servidor, das atualizações e dos backups. **[grátis]** com a oferta gratuita.

1. Pesquise **Bancos de dados SQL** e clique em **+ Criar**.
2. Se aparecer a faixa "Quer experimentar o Banco de Dados SQL do Azure gratuitamente?", clique em **Aplicar oferta**. Se ela não aparecer, pare aqui: sem a oferta, o banco é cobrado.
3. Grupo de recursos: `rg-matricula-pucpr`. Nome do banco: `sqldb-matricula`.
4. Servidor: **Criar novo**.
   - Nome: `sql-matricula-` seguido do seu nome, em minúsculas, porque o nome precisa ser único no mundo. Exemplo: `sql-matricula-marcos`.
   - Local: **Canadá Central**, porque a oferta gratuita do banco não existe em Chile Central. Se a faixa da oferta gratuita sumir depois de trocar a região, é porque a região não tem a oferta.
   - Autenticação: **Usar somente a autenticação do Microsoft Entra**. Em **Definir administrador**, escolha a sua própria conta. Assim o banco aceita só o login do Azure, e não existe senha de banco para guardar ou vazar.
5. Em **Comportamento quando o limite gratuito for atingido**, escolha **Pausar automaticamente o banco de dados até o próximo mês**. É isso que garante que o banco nunca gere cobrança.
6. Aba **Rede**:
   - Ponto de extremidade público.
   - **Permitir que serviços e recursos do Azure acessem este servidor**: **Não**.
   - **Adicionar endereço IP do cliente atual**: **Sim**, para você usar o editor de consultas no passo 10.
7. Aba **Segurança**: Microsoft Defender para SQL **Não agora** (Not now). Ele é pago depois do período de avaliação.
8. Marcas, **Revisar + criar** (confira que aparece a oferta gratuita) e depois **Criar**.

**Resultado esperado:** a visão geral do banco mostra que a oferta gratuita está aplicada.

## Passo 10: ligar o banco à rede e criar a tabela

**Por que:** o banco não deve aceitar conexões de qualquer lugar. A regra de rede virtual deixa só a sub-rede do site conectar, sem passar pela internet. **[grátis]**

> **Atenção:** o Azure só aceita a regra de rede virtual quando o banco e a rede estão na mesma região. Na sua conta, a rede ficou no Chile e o banco no Canadá, então os itens 1 e 2 dão erro ("Only resources in chilecentral can be ACL-ed to virtual networks in chilecentral"). Pule para o item 3. O banco fica acessível só pelo IP liberado no firewall, com login da sua conta.

1. Abra o servidor `sql-matricula-...`. Em **Segurança**, clique em **Rede** (Networking).
2. Em **Redes virtuais**, clique em **+ Adicionar uma regra de rede virtual**.
   - Nome: `regra-snet-web`. Rede `vnet-matricula`, sub-rede `snet-web`.
   - Se o portal avisar que vai habilitar o ponto de extremidade de serviço, aceite.
   - Clique em **OK** e depois em **Salvar**.
3. Abra o banco `sqldb-matricula`, depois **Editor de consultas**, e entre com a sua conta, pelo botão **Continuar como** seguido do seu usuário. Se aparecer um aviso de que o seu IP não tem acesso, clique no link que libera o IP. Cole o script e clique em **Executar**:

```sql
-- Cria a tabela que guarda as inscrições de matrícula
CREATE TABLE dbo.matriculas (
    id INT IDENTITY(1,1) PRIMARY KEY,                     -- número da inscrição, gerado automaticamente
    nome_estudante NVARCHAR(100) NOT NULL,                -- nome de quem se inscreveu
    curso NVARCHAR(100) NOT NULL,                         -- curso escolhido
    pagamento_ok BIT NOT NULL DEFAULT 0,                  -- 1 quando o pagamento foi validado
    documentos_ok BIT NOT NULL DEFAULT 0,                 -- 1 quando os documentos foram validados
    criado_em DATETIME2 NOT NULL DEFAULT SYSUTCDATETIME() -- data e hora da inscrição (UTC)
);

-- Insere duas inscrições de exemplo, em etapas diferentes do fluxo
INSERT INTO dbo.matriculas (nome_estudante, curso, pagamento_ok, documentos_ok)
VALUES (N'Ana Souza', N'Ciência de Dados', 1, 1),
       (N'Bruno Lima', N'Engenharia de Software', 1, 0);

-- Lista as inscrições e mostra quais já podem gerar contrato
SELECT id, nome_estudante, curso,
       CASE WHEN pagamento_ok = 1 AND documentos_ok = 1
            THEN N'Gerar contrato'
            ELSE N'Aguardando validação' END AS situacao
FROM dbo.matriculas;
```

**Resultado esperado:** o resultado mostra 2 linhas. A Ana aparece com "Gerar contrato" e o Bruno com "Aguardando validação", porque os documentos dele ainda não foram validados.

> **Na sua conta, este script já foi executado** em 23/11/2026, pelo PowerShell, com o login da sua conta, e deu exatamente o resultado acima. Como a tabela já existe, o script inteiro agora daria erro no `CREATE TABLE` ("There is already an object named 'matriculas'"). Para mostrar a tabela no vídeo, cole no Editor de consultas só o `SELECT`, as 5 últimas linhas do script, e clique em **Executar**.

## Passo 11: criar a política WAF com regra personalizada

**O que é:** o WAF é o firewall de aplicação web. Ele analisa cada requisição antes que ela chegue ao site (Unidade 6). **[grátis]** enquanto a política não estiver ligada a um Gateway de Aplicativo, porque o custo do WAF vem do gateway, e ele não será criado.

1. Pesquise **Políticas do Firewall do Aplicativo Web** (Web Application Firewall policies) e clique em **+ Criar**.
2. Política para: **WAF regional (Gateway de Aplicativo)**. Grupo de recursos `rg-matricula-pucpr`, nome `wafpol-matricula`, mesma região.
3. Estado da política: **Habilitado**. Modo da política: **Detecção**. A Unidade 6 recomenda começar assim por cerca de um mês, só registrando, para não bloquear estudantes por engano.
4. Abas **Regras gerenciadas** e **Configurações da política**: deixe o padrão.
5. Aba **Regras personalizadas**: clique em **+ Adicionar regra personalizada**.
   - Nome: `BloquearIpSuspeito`, sem hífen nem espaço. Status: **Habilitado**. Tipo: **Correspondência**. Prioridade: `10`.
   - Condição: tipo **Endereço IP**, variável **RemoteAddr**, operação **É**, operador **Corresponde ao IP**, valor `203.0.113.0/24`.
   - Então: **Negar tráfego**. Clique em **Adicionar**.
6. Aba **Associação**: pule. Associar a política exigiria um gateway, que é pago.
7. Marcas, **Revisar + criar** e depois **Criar**.

A faixa `203.0.113.0/24` é reservada para exemplos e documentação. Ela não pertence a ninguém de verdade, por isso serve para demonstrar a regra.

**Resultado esperado:** a política `wafpol-matricula` aparece em modo **Detecção**, com a regra `BloquearIpSuspeito` na lista de regras personalizadas.

## Passo 12: criar os alertas

**Por que:** a Unidade 5 diz que o monitoramento precisa avisar a equipe para ela agir antes do problema crescer. O **grupo de ações** define quem é avisado e como. Os **alertas** definem quando.

**12.1 Grupo de ações [grátis]**

1. Pesquise **Monitor**. Abra **Alertas**, depois **Grupos de ações** (Action groups), e clique em **+ Criar**.
2. Grupo de recursos `rg-matricula-pucpr`. Região: **Global**. Nome: `ag-matricula-plantao`. Nome de exibição: `plantao` (até 12 letras).
3. Aba **Notificações**: tipo **Email/Mensagem SMS/Push/Voz**, nome `email-equipe`. Marque **Email** e coloque o seu.
4. **Revisar + criar** e depois **Criar**.

**Resultado esperado:** você recebe um e-mail avisando que foi incluído no grupo de ações.

**12.2 Alerta do log de atividades [grátis]**

1. Em **Monitor**, abra **Alertas** e clique em **+ Criar** e depois em **Regra de alerta**.
2. Escopo: escolha o `vmss-matricula-web`.
3. Condição: clique em **Ver todos os sinais**. Filtre pelo tipo **Log de atividades** e escolha o sinal de **desalocar** o conjunto de dimensionamento (Deallocate).
4. Ações: escolha o grupo `ag-matricula-plantao`.
5. Detalhes: grupo `rg-matricula-pucpr`, nome `alerta-vmss-desalocado`. **Revisar + criar** e depois **Criar**.

**Resultado esperado:** se alguém parar o conjunto de VMs, a equipe recebe um e-mail.

**12.3 Notificação da autoescala [grátis]:** você já configurou no passo 8, na aba **Notificar**.

**12.4 Alerta de CPU acima de 80% [centavos, opcional]**

1. Crie uma regra de alerta com escopo `vmss-matricula-web`, sinal **Porcentagem de CPU**, operador **Maior que**, limite `80`, agregação **Média**, período de 5 minutos.
2. Antes de criar, olhe o **custo mensal estimado** que a tela mostra.
   - Se você quer custo zero, não crie. No vídeo, mostre esta tela e explique que ela entra em produção.
   - Se aceitar os centavos, escolha o grupo `ag-matricula-plantao` e crie com o nome `alerta-cpu-alta`.

## Passo 13: configurar o controle de custos

**Por que:** a disciplina repete que tudo na nuvem custa. O vídeo precisa mostrar quanto o protótipo está gastando. **[grátis]**

1. Pesquise **Gerenciamento de Custos** (Cost Management) e abra **Orçamentos** (Budgets). Clique em **+ Adicionar**.
   - Escopo: a assinatura **Azure for Students**. Nome: `orcamento-matricula`. Período: **Mensal**. Valor: `5`. O valor fica na moeda de cobrança da conta, que na sua é o real, então o limite é de R$ 5 por mês.
   - Crie alertas de **Real** em `50`% e `100`% para o seu e-mail.
   - Clique em **Criar**. Se a opção de orçamento não estiver disponível na sua assinatura, pule para o item 2.
2. Abra a assinatura **Azure for Students** e, em **Gerenciamento de Custos**, clique em **Análise de custo** (Cost analysis). Escolha o período do mês atual e, em **Agrupar por**, escolha **Resource group name**.
3. Para ver o saldo do crédito, pesquise **Educação** (Education) e abra a visão geral.

**Resultado esperado:** a análise de custo mostra os grupos `rg-matricula-pucpr` e `rg-matricula-backup`, com valor perto de zero (na sua conta, os valores aparecem em reais). **Os custos aparecem com até 24 horas de atraso**: confira no dia seguinte, antes de gravar, e anote o valor no documento (seção 7).

## Passo 14: gravar o vídeo

Siga o [roteiro do vídeo](roteiro_video.md). Ele lista as abas que você deve deixar abertas e o texto de cada trecho, para caber nos 3 minutos que o enunciado permite.

## Depois da gravação

1. **Pare de gastar horas de VM.** No `vmss-matricula-web`, abra **Dimensionamento**, escolha **Dimensionamento manual**, coloque **0** instâncias e salve. A imagem continua na galeria, e para voltar basta colocar 1 de novo. Se o mínimo estava em 2 por causa da opção B, isso também resolve. Se o portal não aceitar 0, abra **Instâncias**, selecione todas e clique em **Parar**: VM parada pelo portal não gasta horas.
2. **Guarde o protótipo até a nota sair**, caso o professor peça para ver algo.
3. **Depois da nota, apague tudo:**
   - exclua os grupos `rg-matricula-pucpr` e `rg-matricula-backup`;
   - exclua o orçamento `orcamento-matricula`, que fica na assinatura e não dentro dos grupos.

## Como verificar se deu certo

- [ ] A instância do VMSS responde com o título da página no **Executar comando** (passo 6).
- [ ] A galeria `galmatricula` mostra a versão `1.0.0` com **Êxito** (passo 5).
- [ ] O VMSS está na sub-rede `snet-web`, sem IP público e com a autoescala de 1 a 2 (passos 6 e 8).
- [ ] O `nsg-web` tem as duas regras personalizadas e está associado à `snet-web` (passo 3).
- [ ] O banco mostra a oferta gratuita, a tabela com 2 inscrições e a regra de rede: `regra-snet-web` quando o banco está na mesma região da rede, ou só a regra de firewall do seu IP quando está em outra, como na sua conta (passos 9 e 10).
- [ ] A política `wafpol-matricula` está em **Detecção**, com a regra `BloquearIpSuspeito` (passo 11).
- [ ] Você recebeu o e-mail avisando que foi incluído no grupo de ações (passo 12). Não é preciso clicar em nada nele. Se o e-mail não chegou, use o botão de teste do grupo de ações.
- [ ] No dia seguinte, a análise de custo mostra os dois grupos com valor perto de zero (passo 13).

## Erros comuns

| O que você vê | Causa | Solução |
|---|---|---|
| Erro `RequestDisallowedByAzure` ou "disallowed by policy" ao criar | A assinatura de estudante não permite essa região | Escolha outra região e use a mesma em todos os passos |
| O tamanho de VM não aparece ou dá erro de capacidade | O tamanho não está disponível naquela região (a B1s não existe em Chile Central) | Use a Standard_B2ats_v2, que também é gratuita, ou teste outra região antes de criar o resto |
| Erro `MissingSubscriptionRegistration` citando `Microsoft.Sql` | O serviço de SQL ainda não foi ativado na assinatura | Em **Assinaturas**, **Provedores de recursos**, registre o `Microsoft.Sql`. Registrar é grátis |
| Erro "Provisioning of free limit database is not supported..." | A região não tem a oferta gratuita do banco | Crie o servidor do banco em outra região permitida, como Canadá Central |
| Erro "...security data that cannot be used in image with 'TrustedLaunchSupported'..." | A definição da imagem tem um tipo de segurança diferente do da VM | Crie a definição com o tipo **TrustedLaunch**, igual à VM base |
| Erro "...cannot be ACL-ed to virtual network..." na regra de rede do banco | O banco e a rede estão em regiões diferentes | Pule a regra de rede virtual e use só a regra de firewall com o seu IP |
| O **Executar comando** fica carregando ou dá erro de agente | A VM acabou de ligar e o agente ainda não está pronto | Espere 2 a 3 minutos e rode de novo |
| O VMSS reclama do tipo de segurança da imagem | O tipo do VMSS é diferente do da VM base | Escolha **Inicialização confiável** nos dois |
| O editor de consultas diz que o seu IP não tem acesso | Falta a regra de firewall com o seu IP | Clique no link que libera o seu IP, ou adicione o IP em **Rede** no servidor |
| A primeira consulta ao banco demora | O banco gratuito pausa quando fica parado e leva até 1 minuto para voltar | Espere e execute de novo |
| A tela de revisão da VM mostra preço por hora | É o preço de tabela; as horas gratuitas são descontadas depois | Confira em **Serviços gratuitos** e na análise de custo no dia seguinte |

## Glossário rápido

| Termo | O que é |
|---|---|
| Grupo de recursos | Pasta que junta os recursos de um projeto |
| Rede virtual (VNet) e sub-rede | Rede privada na nuvem, dividida em partes menores |
| NSG | Firewall de rede com regras de entrada e saída |
| VMSS | Grupo de VMs idênticas que cresce e diminui sozinho |
| Imagem especializada | Cópia exata do disco de uma VM, com tudo o que estava instalado |
| Versão de imagem | Uma das cópias guardadas na galeria (1.0.0, 1.0.1...) |
| Autoescala | Regras que criam ou removem instâncias conforme o uso |
| Grupo de ações | Lista de quem recebe os avisos dos alertas, e por qual canal |
| WAF | Firewall de aplicação web, que analisa cada requisição antes do site |
| Regra de rede virtual | Permissão para uma sub-rede acessar o banco sem passar pela internet |

O [resumo da disciplina](../resumo.md#glossário) tem um glossário mais completo.
