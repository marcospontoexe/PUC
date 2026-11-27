#!/usr/bin/env bash
# Cria o protótipo gratuito da Atividade Somativa 2 (sistema de matrícula PUCPR) no Azure.
# Rode no Azure Cloud Shell (Bash), que já tem o Azure CLI e já está logado na sua conta:
#   bash criar_prototipo.sh
# Regiões padrão: as que funcionaram na assinatura Azure for Students em 23/11/2026
# (a assinatura só permite chilecentral, italynorth, canadacentral, spaincentral e francecentral).
# Pode rodar de novo quantas vezes precisar: o que já existe é pulado.
set -Eeuo pipefail

# ---------- Configuração (os mesmos nomes do guia, do desenho e do roteiro) ----------
REGIAO="${REGIAO:-chilecentral}"          # VMs, rede, imagem, WAF: a região permitida mais perto do Brasil
SQL_REGIAO="${SQL_REGIAO:-canadacentral}" # a oferta gratuita do banco não existe em chilecentral
TAMANHO="Standard_B2ats_v2"               # gratuito; a Standard_B1s não existe em chilecentral
RG="rg-matricula-pucpr"
RG_BACKUP="rg-matricula-backup"
VNET="vnet-matricula"
SUBNET="snet-web"
NSG="nsg-web"
VM_BASE="vm-matricula-base"
GALERIA="galmatricula"
IMAGEM="img-matricula-web"
VERSAO="1.0.0"
VMSS="vmss-matricula-web"
AUTOESCALA="autoescala-matricula"
WAF="wafpol-matricula"
GRUPO_ACOES="ag-matricula-plantao"
ALERTA="alerta-vmss-desalocado"
SQL_BANCO="sqldb-matricula"
ORCAMENTO="orcamento-matricula"

# Mostra em que etapa o script está
passo() { echo; echo "=== $* ==="; }
# Se qualquer comando falhar, avisa onde parou
trap 'echo; echo "ERRO na linha $LINENO. Copie as mensagens acima e mande para o Claude. Depois de corrigir, rode o script de novo: ele continua de onde parou."' ERR

# ---------- 0. Conferências de segurança ----------
passo "0/13 Conferindo a assinatura e a região"
ASSINATURA="$(az account show --query name -o tsv)"
SUB_ID="$(az account show --query id -o tsv)"
EMAIL="$(az account show --query user.name -o tsv)"
echo "Assinatura em uso: $ASSINATURA"
# Só continua na Azure for Students, que não tem cartão: assim nada pode ser cobrado de você
if [[ "$ASSINATURA" != *Students* && "${ASSINATURA_OK:-0}" != "1" ]]; then
  echo "Esta não parece ser a assinatura Azure for Students. Para trocar, rode:"
  echo "  az account set --subscription \"Azure for Students\""
  echo "e depois rode este script de novo."
  exit 1
fi
# O nome do servidor SQL precisa ser único no mundo: usa 6 caracteres do ID da assinatura
SQL_SERVIDOR="sql-matricula-$(echo "$SUB_ID" | tr -d '-' | cut -c1-6)"
# Confere se o tamanho gratuito existe e está liberado nesta região
SKU_JSON="$(az vm list-skus --location "$REGIAO" --resource-type virtualMachines --query "[?name=='$TAMANHO']" -o json)"
EXISTE="$(echo "$SKU_JSON" | jq 'length')"                        # 0 = o tamanho não existe na região
RESTRICOES="$(echo "$SKU_JSON" | jq '[.[].restrictions[]] | length')" # maior que 0 = bloqueado para a assinatura
if [[ "$EXISTE" == "0" || "$RESTRICOES" != "0" ]]; then
  echo "O tamanho $TAMANHO não está disponível em $REGIAO."
  echo "Rode de novo com outra região permitida, por exemplo: REGIAO=canadacentral bash criar_prototipo.sh"
  exit 1
fi
echo "Região: $REGIAO. E-mail dos avisos: $EMAIL"

# ---------- 1. Grupos de recursos ----------
passo "1/13 Criando os grupos de recursos"
# Dois grupos: excluir o grupo do sistema não pode apagar a imagem, que é o backup do servidor (Unidade 3)
az group create -n "$RG" -l "$REGIAO" -o none
az group create -n "$RG_BACKUP" -l "$REGIAO" -o none

# ---------- 2. Rede virtual ----------
passo "2/13 Criando a rede virtual e a sub-rede"
if ! az network vnet show -g "$RG" -n "$VNET" -o none 2>/dev/null; then
  az network vnet create -g "$RG" -n "$VNET" -l "$REGIAO" \
    --address-prefixes 10.0.0.0/16 --subnet-name "$SUBNET" --subnet-prefixes 10.0.1.0/24 -o none
fi

# ---------- 3. Grupo de segurança (firewall de rede) ----------
passo "3/13 Criando o NSG e as regras personalizadas"
az network nsg create -g "$RG" -n "$NSG" -l "$REGIAO" -o none
# Regra 100: o site (porta 80) só recebe acesso de dentro da rede virtual
az network nsg rule create -g "$RG" --nsg-name "$NSG" -n Permitir-HTTP-da-VNet --priority 100 \
  --direction Inbound --access Allow --protocol Tcp --source-address-prefixes VirtualNetwork \
  --source-port-ranges '*' --destination-address-prefixes '*' --destination-port-ranges 80 -o none
# Regra 110: SSH vindo da internet é negado; a administração é feita pelo "Executar comando" do portal
az network nsg rule create -g "$RG" --nsg-name "$NSG" -n Negar-SSH-Internet --priority 110 \
  --direction Inbound --access Deny --protocol Tcp --source-address-prefixes Internet \
  --source-port-ranges '*' --destination-address-prefixes '*' --destination-port-ranges 22 -o none
# Liga o NSG à sub-rede e habilita o ponto de extremidade de serviço do SQL (usado pela regra do banco)
az network vnet subnet update -g "$RG" --vnet-name "$VNET" -n "$SUBNET" \
  --network-security-group "$NSG" --service-endpoints Microsoft.Sql -o none

# ---------- 4 a 6. VM base, site e imagem (pulados se a imagem 1.0.0 já existir) ----------
if ! az sig image-version show -g "$RG_BACKUP" -r "$GALERIA" -i "$IMAGEM" -e "$VERSAO" -o none 2>/dev/null; then

  passo "4/13 Criando a VM base (Ubuntu 24.04, $TAMANHO, disco P6 de 64 GB, sem IP público)"
  if ! az vm show -g "$RG" -n "$VM_BASE" -o none 2>/dev/null; then
    az vm create -g "$RG" -n "$VM_BASE" -l "$REGIAO" \
      --image Ubuntu2404 --size "$TAMANHO" --security-type TrustedLaunch \
      --vnet-name "$VNET" --subnet "$SUBNET" --public-ip-address "" --nsg "" \
      --admin-username azureuser --generate-ssh-keys \
      --os-disk-size-gb 64 --storage-sku Premium_LRS \
      --os-disk-delete-option Delete --nic-delete-option Delete -o none
  fi

  passo "5/13 Instalando o site na VM base (Executar comando)"
  # Mesmo script do passo 4 do guia: página do sistema servida pelo Python que já vem no Ubuntu
  cat > /tmp/instalar_site.sh <<'SCRIPT'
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
# Cria um serviço que serve a página na porta 80 (não precisa baixar nada: a VM não tem IP público)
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
# Liga o serviço agora e em toda reinicialização: assim as cópias da imagem já nascem com o site
systemctl daemon-reload
systemctl enable --now matricula.service
# Espera 2 segundos para o servidor terminar de subir antes de testar
sleep 2
# Mostra o resultado: o serviço ativo e o título da página respondendo
systemctl is-active matricula.service
curl -s http://localhost | grep "<h1>"
SCRIPT
  SAIDA="$(az vm run-command invoke -g "$RG" -n "$VM_BASE" --command-id RunShellScript \
    --scripts @/tmp/instalar_site.sh --query "value[0].message" -o tsv)"
  echo "$SAIDA"
  if [[ "$SAIDA" != *"Sistema de Matr"* ]]; then
    echo "O site não respondeu na VM base. Mande a saída acima para o Claude."
    exit 1
  fi

  passo "6/13 Capturando a VM como imagem $VERSAO na Galeria de Computação"
  az sig create -g "$RG_BACKUP" -r "$GALERIA" -l "$REGIAO" -o none
  if ! az sig image-definition show -g "$RG_BACKUP" -r "$GALERIA" -i "$IMAGEM" -o none 2>/dev/null; then
    # Imagem especializada: cópia exata da VM, sem precisar prepará-la antes.
    # O tipo de segurança precisa ser TrustedLaunch, igual ao da VM (com TrustedLaunchSupported o Azure recusa a cópia)
    az sig image-definition create -g "$RG_BACKUP" -r "$GALERIA" -i "$IMAGEM" -l "$REGIAO" \
      --publisher pucpr --offer matricula --sku web --os-type Linux --os-state Specialized \
      --hyper-v-generation V2 --features SecurityType=TrustedLaunch -o none
  fi
  VM_ID="$(az vm show -g "$RG" -n "$VM_BASE" --query id -o tsv)"
  # Uma réplica em armazenamento padrão LRS: a opção mais barata (custa centavos por mês)
  az sig image-version create -g "$RG_BACKUP" -r "$GALERIA" -i "$IMAGEM" -e "$VERSAO" -l "$REGIAO" \
    --virtual-machine "$VM_ID" --replica-count 1 --storage-account-type Standard_LRS --no-wait -o none
fi

# Espera a versão da imagem ficar pronta (leva de 5 a 20 minutos), mostrando o progresso
INICIO=$SECONDS
while true; do
  ESTADO="$(az sig image-version show -g "$RG_BACKUP" -r "$GALERIA" -i "$IMAGEM" -e "$VERSAO" \
    --query provisioningState -o tsv 2>/dev/null || echo Criando)"
  if [[ "$ESTADO" == "Succeeded" ]]; then echo "Imagem $VERSAO pronta."; break; fi
  if [[ "$ESTADO" == "Failed" ]]; then echo "A criação da imagem falhou. Mande esta tela para o Claude."; exit 1; fi
  echo "  ainda criando a imagem ($(( (SECONDS - INICIO) / 60 )) min)..."
  sleep 30
done
IMAGEM_ID="$(az sig image-version show -g "$RG_BACKUP" -r "$GALERIA" -i "$IMAGEM" -e "$VERSAO" --query id -o tsv)"

# ---------- 7. Conjunto de dimensionamento a partir da imagem ----------
passo "7/13 Criando o VMSS com 1 instância a partir da imagem $VERSAO"
if ! az vmss show -g "$RG" -n "$VMSS" -o none 2>/dev/null; then
  # Sem balanceador (--lb "") e sem IP público: os dois são pagos
  az vmss create -g "$RG" -n "$VMSS" -l "$REGIAO" --orchestration-mode Flexible \
    --image "$IMAGEM_ID" --specialized --security-type TrustedLaunch \
    --vm-sku "$TAMANHO" --instance-count 1 --platform-fault-domain-count 1 \
    --vnet-name "$VNET" --subnet "$SUBNET" --lb "" --nsg "$NSG" --storage-sku Premium_LRS -o none
fi
VMSS_ID="$(az vmss show -g "$RG" -n "$VMSS" --query id -o tsv)"

passo "8/13 Conferindo se a instância nasceu com o site funcionando"
INSTANCIA="$(az vmss list-instances -g "$RG" -n "$VMSS" --query "[0].name" -o tsv)"
cat > /tmp/conferir_site.sh <<'SCRIPT'
#!/bin/bash
# Mostra o IP privado da instância, o estado do serviço e o título da página
hostname -I
systemctl is-active matricula.service
curl -s http://localhost | grep "<h1>"
SCRIPT
SAIDA="$(az vm run-command invoke -g "$RG" -n "$INSTANCIA" --command-id RunShellScript \
  --scripts @/tmp/conferir_site.sh --query "value[0].message" -o tsv)"
echo "$SAIDA"
if [[ "$SAIDA" != *"Sistema de Matr"* ]]; then
  echo "A instância não respondeu com o site. A VM base NÃO foi excluída. Mande a saída acima para o Claude."
  exit 1
fi

# ---------- 9. Exclui a VM base (a imagem já guarda o site) ----------
passo "9/13 Excluindo a VM base para ficar dentro da cota de 2 discos gratuitos"
if az vm show -g "$RG" -n "$VM_BASE" -o none 2>/dev/null; then
  az vm delete -g "$RG" -n "$VM_BASE" --yes -o none
fi

# ---------- 10. Autoescala ----------
passo "10/13 Configurando a autoescala (1 a 2 instâncias, CPU > 70% e < 30%)"
if ! az monitor autoscale show -g "$RG" -n "$AUTOESCALA" -o none 2>/dev/null; then
  az monitor autoscale create -g "$RG" -n "$AUTOESCALA" --resource "$VMSS_ID" \
    --min-count 1 --max-count 2 --count 1 -o none
  # Regras da Unidade 3: mais uma instância acima de 70% de CPU, uma a menos abaixo de 30%
  az monitor autoscale rule create -g "$RG" --autoscale-name "$AUTOESCALA" \
    --condition "Percentage CPU > 70 avg 10m" --scale out 1 --cooldown 5 -o none
  az monitor autoscale rule create -g "$RG" --autoscale-name "$AUTOESCALA" \
    --condition "Percentage CPU < 30 avg 10m" --scale in 1 --cooldown 5 -o none
  # E-mail a cada ação da autoescala (grátis)
  az monitor autoscale update -g "$RG" -n "$AUTOESCALA" --add-action email "$EMAIL" -o none
fi

# ---------- 11. Política WAF com regra personalizada ----------
passo "11/13 Criando a política WAF em modo detecção, com a regra BloquearIpSuspeito"
# A política sozinha não tem custo; o custo do WAF viria do Gateway de Aplicativo, que não é criado
cat > /tmp/waf.json <<EOF
{
  "location": "$REGIAO",
  "properties": {
    "policySettings": { "state": "Enabled", "mode": "Detection", "requestBodyCheck": true },
    "managedRules": { "managedRuleSets": [ { "ruleSetType": "Microsoft_DefaultRuleSet", "ruleSetVersion": "2.1" } ] },
    "customRules": [ {
      "name": "BloquearIpSuspeito", "priority": 10, "ruleType": "MatchRule", "action": "Block", "state": "Enabled",
      "matchConditions": [ {
        "matchVariables": [ { "variableName": "RemoteAddr" } ],
        "operator": "IPMatch",
        "matchValues": [ "203.0.113.0/24" ]
      } ]
    } ]
  }
}
EOF
az rest --method put \
  --url "https://management.azure.com/subscriptions/$SUB_ID/resourceGroups/$RG/providers/Microsoft.Network/ApplicationGatewayWebApplicationFirewallPolicies/$WAF?api-version=2023-09-01" \
  --body @/tmp/waf.json -o none

# ---------- 12. Grupo de ações, alerta e orçamento ----------
passo "12/13 Criando o grupo de ações, o alerta do log de atividades e o orçamento"
az monitor action-group create -g "$RG" -n "$GRUPO_ACOES" --short-name plantao \
  --action email email-equipe "$EMAIL" -o none
AG_ID="$(az monitor action-group show -g "$RG" -n "$GRUPO_ACOES" --query id -o tsv)"
# Alerta do log de atividades (grátis): avisa quando alguém para (desaloca) o conjunto de VMs
if ! az monitor activity-log alert show -g "$RG" -n "$ALERTA" -o none 2>/dev/null; then
  az monitor activity-log alert create -g "$RG" -n "$ALERTA" --scope "$VMSS_ID" \
    --condition "category=Administrative and operationName=Microsoft.Compute/virtualMachineScaleSets/deallocate/action" \
    --action-group "$AG_ID" --description "Avisa a equipe quando o conjunto de VMs do site e parado" -o none
fi
# Orçamento mensal de 5, na moeda de cobrança da conta (na conta do autor, R$ 5),
# com e-mail a 50% e 100% (algumas assinaturas de estudante não aceitam)
cat > /tmp/orcamento.json <<EOF
{
  "properties": {
    "category": "Cost", "amount": 5, "timeGrain": "Monthly",
    "timePeriod": { "startDate": "$(date -u +%Y-%m-01)T00:00:00Z" },
    "notifications": {
      "Real50":  { "enabled": true, "operator": "GreaterThanOrEqualTo", "threshold": 50,  "thresholdType": "Actual", "contactEmails": [ "$EMAIL" ] },
      "Real100": { "enabled": true, "operator": "GreaterThanOrEqualTo", "threshold": 100, "thresholdType": "Actual", "contactEmails": [ "$EMAIL" ] }
    }
  }
}
EOF
if ! az rest --method put \
  --url "https://management.azure.com/subscriptions/$SUB_ID/providers/Microsoft.Consumption/budgets/$ORCAMENTO?api-version=2023-05-01" \
  --body @/tmp/orcamento.json -o none; then
  echo "Aviso: esta assinatura não aceitou o orçamento. No vídeo, mostre só a Análise de custo."
fi

# ---------- 13. Banco de dados gratuito ----------
passo "13/13 Criando o Banco de Dados SQL na oferta gratuita (região $SQL_REGIAO)"
# Ativa o serviço de SQL na assinatura (grátis); sem isso o Azure recusa a criação
az provider register --namespace Microsoft.Sql --wait -o none
# Login só pelo Microsoft Entra ID (a sua conta do Azure): não existe senha de banco para guardar
OID="$(az ad signed-in-user show --query id -o tsv)"
LOGIN="$(az ad signed-in-user show --query userPrincipalName -o tsv)"
if ! az sql server show -g "$RG" -n "$SQL_SERVIDOR" -o none 2>/dev/null; then
  az sql server create -g "$RG" -n "$SQL_SERVIDOR" -l "$SQL_REGIAO" --enable-ad-only-auth \
    --external-admin-principal-type User --external-admin-name "$LOGIN" --external-admin-sid "$OID" -o none
fi
if ! az sql db show -g "$RG" -s "$SQL_SERVIDOR" -n "$SQL_BANCO" -o none 2>/dev/null; then
  # Oferta gratuita: pausa sozinho até o mês seguinte se o limite grátis acabar (nunca cobra)
  az sql db create -g "$RG" -s "$SQL_SERVIDOR" -n "$SQL_BANCO" \
    --edition GeneralPurpose --compute-model Serverless --family Gen5 --capacity 2 \
    --use-free-limit --free-limit-exhaustion-behavior AutoPause --backup-storage-redundancy Local -o none
fi
# Trava de segurança: se por algum motivo o banco não ficou na oferta gratuita, apaga na hora
GRATIS="$(az sql db show -g "$RG" -s "$SQL_SERVIDOR" -n "$SQL_BANCO" --query useFreeLimit -o tsv)"
if [[ "${GRATIS,,}" != "true" ]]; then
  az sql db delete -g "$RG" -s "$SQL_SERVIDOR" -n "$SQL_BANCO" --yes
  echo "O banco não ficou na oferta gratuita e foi apagado para não gerar custo. Mande esta tela para o Claude."
  exit 1
fi
# A regra de rede virtual (só a sub-rede do site acessa o banco) só funciona com o banco e a rede na mesma região
if [[ "$SQL_REGIAO" == "$REGIAO" ]]; then
  az sql server vnet-rule create -g "$RG" -s "$SQL_SERVIDOR" -n regra-snet-web \
    --vnet-name "$VNET" --subnet "$SUBNET" -o none
else
  echo "Banco em $SQL_REGIAO e rede em $REGIAO: a regra de rede virtual não é possível."
  echo "O banco fica fechado; no Editor de consultas, clique no link que libera o seu IP."
fi

# ---------- Tags em todos os recursos ----------
passo "Marcando todos os recursos com projeto=matricula e ambiente=prototipo"
for GRUPO in "$RG" "$RG_BACKUP"; do
  az group update -n "$GRUPO" --tags projeto=matricula ambiente=prototipo -o none
  for ID in $(az resource list -g "$GRUPO" --query "[].id" -o tsv); do
    az resource tag --ids "$ID" --tags projeto=matricula ambiente=prototipo -i -o none \
      || echo "Aviso: não consegui marcar $ID"
  done
done

# ---------- Resumo ----------
passo "Pronto! Recursos criados"
az resource list -g "$RG" --query "[].{Nome:name, Tipo:type}" -o table
az resource list -g "$RG_BACKUP" --query "[].{Nome:name, Tipo:type}" -o table
# Confere que nenhum recurso pago de rede foi criado por engano
PAGOS="$(az resource list --query "length([?type=='Microsoft.Network/publicIPAddresses' || type=='Microsoft.Network/loadBalancers' || type=='Microsoft.Network/applicationGateways'])" -o tsv)"
echo
echo "IPs públicos, balanceadores e gateways na assinatura: $PAGOS (o esperado é 0)"
echo "Servidor SQL: $SQL_SERVIDOR"
echo
echo "Falta só uma coisa: abra o banco $SQL_BANCO no portal, entre no Editor de consultas"
echo "com a sua conta e rode o script SQL do passo 10 do guia."
