# abrir_abas.ps1
# Abre no Chrome, numa janela nova, as 15 abas do roteiro do vídeo (roteiro_video.md), na ordem.
# Os nomes que podem mudar (a instância do VMSS e o servidor SQL) são lidos do Azure na hora.
# Assim o script continua certo mesmo depois de escalar o VMSS para 0 e voltar para 1.
# Os nomes das telas no fim dos links foram conferidos no portal em 23/11/2026, lendo os links
# do menu lateral de cada recurso. Se a Microsoft mudar o portal, a aba abre na Visão geral.
#
# Como rodar, no PowerShell, dentro da pasta atividade_somativa_2:
#   powershell -ExecutionPolicy Bypass -File .\abrir_abas.ps1
# Para só listar os endereços, sem abrir o Chrome:
#   powershell -ExecutionPolicy Bypass -File .\abrir_abas.ps1 -SoListar
param([switch]$SoListar)

# --- Azure CLI ---------------------------------------------------------------
# Chama o Azure CLI pelo Python que vem com ele, como no resto do projeto
$env:AZ_INSTALLER = "MSI"
$py = "C:\Program Files\Microsoft SDKs\Azure\CLI2\python.exe"
if (-not (Test-Path -LiteralPath $py)) {
    Write-Host "Azure CLI não encontrado em $py." -ForegroundColor Red
    exit 1
}
function az { & $py -IBm azure.cli @args }

# Nomes fixos do protótipo
$rg       = "rg-matricula-pucpr"   # grupo principal
$rgBackup = "rg-matricula-backup"  # grupo da galeria de imagens
$vmss     = "vmss-matricula-web"   # conjunto de VMs

Write-Host "Lendo os nomes atuais no Azure..."

# Diretório (tenant) e assinatura da conta logada. Vazio quer dizer sem login.
$conta = az account show --query "{t:tenantId, s:id}" -o json | ConvertFrom-Json
if (-not $conta) {
    Write-Host "Sem login no Azure CLI. Rode: az login --use-device-code" -ForegroundColor Red
    exit 1
}

# Instância atual do VMSS: no modo Flexible, cada instância é uma VM chamada "vmss-matricula-web_xxxxxxxx"
$instancia = az vm list -g $rg --query "[?starts_with(name, '$($vmss)_')].name | [0]" -o tsv
# Servidor SQL: o nome termina com 6 caracteres do ID da assinatura
$sql = az sql server list -g $rg --query "[?starts_with(name, 'sql-matricula-')].name | [0]" -o tsv
if (-not $sql) {
    Write-Host "Servidor SQL sql-matricula-... não encontrado em $rg." -ForegroundColor Red
    exit 1
}

# --- Endereços -----------------------------------------------------------------
# Início de todo link de recurso: portal + diretório + assinatura + grupos de recursos
$base     = "https://portal.azure.com/#@$($conta.t)/resource/subscriptions/$($conta.s)/resourceGroups"
$linkVmss = "$base/$rg/providers/Microsoft.Compute/virtualMachineScaleSets/$vmss"
$linkSql  = "$base/$rg/providers/Microsoft.Sql/servers/$sql"
$linkRede = "$base/$rg/providers/Microsoft.Network"
$linkImg  = "$base/$rgBackup/providers/Microsoft.Compute/galleries/galmatricula/images/img-matricula-web/versions/1.0.0"

# O desenho é um arquivo local, aberto pelo endereço file:/// (os espaços viram %20)
$desenho = ([Uri](Join-Path $PSScriptRoot "arquitetura.html")).AbsoluteUri

# Aba 2: a tela Executar comando da instância. Sem instância (VMSS com 0), abre a lista de instâncias.
if ($instancia) {
    $aba2 = @{ Url = "$base/$rg/providers/Microsoft.Compute/virtualMachines/$instancia/runcommands"
               Tela = "Executar comando da instância $instancia. Escolha RunShellScript, cole o script de conferência do passo 6 do guia e clique em Executar."
               SeErrar = "No menu da esquerda, em Operações, clique em Executar comando." }
} else {
    Write-Host "Atenção: o VMSS está com 0 instâncias. Volte para 1 em Dimensionamento, espere uns 3 minutos e rode de novo." -ForegroundColor Yellow
    $aba2 = @{ Url = "$linkVmss/instances"
               Tela = "Instâncias do VMSS (está vazio: volte para 1 instância antes de gravar)."
               SeErrar = "No menu da esquerda, clique em Instâncias." }
}

# As 15 abas, na ordem do roteiro. "SeErrar" diz o que clicar se o portal abrir outra tela do recurso.
$abas = @(
    @{ Url = $desenho
       Tela = "Desenho da arquitetura. Aperte F11 para tela cheia."
       SeErrar = "" },
    $aba2,
    @{ Url = "$linkSql/databases/sqldb-matricula/queryEditor"
       Tela = "Editor de consultas do sqldb-matricula. Entre com a sua conta e execute só o SELECT do passo 10 do guia."
       SeErrar = "No menu da esquerda, clique em Editor de consultas." },
    @{ Url = "$linkVmss/overview"
       Tela = "Visão geral do $vmss (tamanho Standard_B2ats_v2 e imagem de origem)."
       SeErrar = "" },
    @{ Url = "$linkRede/virtualNetworks/vnet-matricula/subnets"
       Tela = "Sub-redes da vnet-matricula."
       SeErrar = "Em Configurações, clique em Sub-redes." },
    @{ Url = "$linkRede/networkSecurityGroups/nsg-web/inboundSecurityRules"
       Tela = "Regras de segurança de entrada do nsg-web."
       SeErrar = "Em Configurações, clique em Regras de segurança de entrada." },
    @{ Url = "$linkSql/networking"
       Tela = "Rede do servidor $sql (regra ip-administrador; região Canadá Central na Visão geral)."
       SeErrar = "Em Segurança, clique em Rede." },
    @{ Url = "$linkRede/ApplicationGatewayWebApplicationFirewallPolicies/wafpol-matricula/customrules"
       Tela = "Regras personalizadas da wafpol-matricula (BloquearIpSuspeito)."
       SeErrar = "Em Configurações, clique em Regras personalizadas." },
    @{ Url = "$linkVmss/scaling"
       Tela = "Dimensionamento do $vmss (as duas regras de CPU)."
       SeErrar = "No menu da esquerda, clique em Dimensionamento." },
    @{ Url = "$linkImg/overview"
       Tela = "Versão 1.0.0 da imagem img-matricula-web, na galeria galmatricula."
       SeErrar = "" },
    @{ Url = "$linkVmss/instances"
       Tela = "Instâncias do $vmss (botões Iniciar, Parar e Reiniciar)."
       SeErrar = "No menu da esquerda, clique em Instâncias." },
    # A lista de regras de alerta do Monitor recebe a assinatura no formato ["id"], codificado na URL
    @{ Url = "https://portal.azure.com/#view/Microsoft_Azure_Monitoring_Alerts/AlertRulesBlade/subscriptions~/%5B%22$($conta.s)%22%5D"
       Tela = "Regras de alerta do Monitor (alerta-vmss-desalocado, Habilitado)."
       SeErrar = "Pesquise Monitor, clique em Alertas e depois em Regras de alerta, no topo." },
    # No menu do servidor SQL, a tela Backups se chama longTermRetentionV2
    @{ Url = "$linkSql/longTermRetentionV2"
       Tela = "Backups do servidor $sql (restaurações disponíveis; retenção de 7 dias)."
       SeErrar = "Em Gerenciamento de dados, clique em Backups." },
    # Análise de custo da assinatura (no menu da assinatura, a tela se chama costByResource)
    @{ Url = "https://portal.azure.com/#@$($conta.t)/resource/subscriptions/$($conta.s)/costByResource"
       Tela = "Análise de custo da assinatura. Em Agrupar por, escolha Resource group name."
       SeErrar = "Abra a assinatura Azure for Students e, em Gerenciamento de Custos, clique em Análise de custo." },
    @{ Url = $desenho
       Tela = "Desenho da arquitetura de novo, para fechar."
       SeErrar = "" }
)

# --- Lista do que conferir em cada aba ---------------------------------------------
Write-Host ""
for ($i = 0; $i -lt $abas.Count; $i++) {
    Write-Host ("Aba {0}: {1}" -f ($i + 1), $abas[$i].Tela)
    if ($abas[$i].SeErrar) { Write-Host ("        Se abrir em outra tela: {0}" -f $abas[$i].SeErrar) -ForegroundColor DarkGray }
    if ($SoListar) { Write-Host ("        {0}" -f $abas[$i].Url) }
}
Write-Host ""

if ($SoListar) { exit 0 }

# --- Abre o Chrome ---------------------------------------------------------------
# Procura o chrome.exe no registro do Windows e, se não achar, nas pastas de instalação comuns
$chrome = $null
foreach ($chave in "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe",
                   "HKCU:\SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe") {
    if (-not $chrome -and (Test-Path $chave)) { $chrome = (Get-ItemProperty $chave).'(default)' }
}
foreach ($caminho in "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
                     "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe",
                     "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe") {
    if (-not $chrome -and (Test-Path -LiteralPath $caminho)) { $chrome = $caminho }
}
if (-not $chrome) {
    Write-Host "Chrome não encontrado. Rode de novo com -SoListar e abra os endereços à mão." -ForegroundColor Red
    exit 1
}

# --new-window abre tudo numa janela só, com as abas na ordem da lista.
# Ela usa o mesmo perfil do Chrome, então o login do portal já vale.
$argumentos = @("--new-window") + ($abas | ForEach-Object { $_.Url })
Start-Process -FilePath $chrome -ArgumentList $argumentos
Write-Host "Pronto: 15 abas abertas numa janela nova do Chrome. Confira cada uma antes de gravar." -ForegroundColor Green
