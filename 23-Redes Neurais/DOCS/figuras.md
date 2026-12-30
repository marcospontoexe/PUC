# As figuras do Resumo

Detalhe do tópico indexado em [../CONTEXTO.md](../CONTEXTO.md).

## ⚠️ Scripts das oito figuras antigas: perdidos

Eles viviam no scratchpad de outra sessão, que é volátil. Em 2026-12-24 foram procurados pelo nome na pasta temporária,
no repositório e em `C:\RN`, e não apareceram. As imagens continuam na raiz do projeto. Este ficheiro guarda os
parâmetros e as decisões de cada uma, para que o script possa ser reescrito se for preciso alterá-las. O
`valida_paleta.py`, citado adiante, também se perdeu.

**Trocar só um rótulo:** [scripts-figuras/rotulos_antigos.py](scripts-figuras/rotulos_antigos.py) apaga a faixa do texto e
escreve outro com a mesma fonte. Foi usado em 2026-12-27 em `arquitetura_rnt.png`, `voronoi_rnc.png` e `celula_lstm.png`. Ele
parte dos originais, que estão no commit `86b8050`.

## As 24 figuras das unidades 1 e 2 (sessão 7, 2026-12-24)

Ficam em [../figuras/](../figuras/). Os scripts estão em [scripts-figuras/](scripts-figuras/): cada função gera um PNG,
e o nome da função pode ser passado como argumento (`python passo.py neuronio`). A saída vai para `figuras/`, ou para a
pasta da variável `DESTINO_FIGURAS`.

| Script | Função → arquivo (seção do Resumo) |
|---|---|
| `esquemas.py` | `rede_exemplo` → `rede_mlp_exemplo` (1.1); `ciclo` → `ciclo_treinamento` (1.2); `espacial` → `estrutura_espacial` (1.5); `ida_volta` → `mlp_ida_e_volta` (2.2); `ligacoes` → `totalmente_conectada` (2.3); `epocas` → `epocas_e_lotes` (2.9) |
| `graficos.py` | `ativacao` → `funcoes_ativacao` (2.5); `perdas` → `funcoes_perda` (2.6); `vale` → `vale_da_perda`, `primeiro_passo` → `primeiro_passo_sgd`, `otimizadores`, `formatos` → `formatos_da_perda`, `tres_pesos` → `perda_tres_pesos` (2.7); `derivada` → `derivada_ativacao`, `taxa` → `taxa_aprendizado`, `adam` → `adam_rmsprop` (2.10); `regularizacao` → `regularizacao_l1_l2` (2.11) |
| `passo.py` | `neuronio`, `cadeia` → `cadeia_gradiente`, `perda` → `perda_amostra`, `por_peso` → `gradiente_por_peso`, `ciclo_completo` (2.10); `cruzada` → `validacao_cruzada`, `walk` → `walk_forward` (2.11) |

- `numeros.py` calcula todos os valores e grava `numeros.json`; `espacial.py` treina MLP e CNN no MNIST normal e no
  embaralhado, testa cada rede nos dois tipos de imagem e grava `espacial.json` (uns 80 s). As figuras leem os JSON, então dá para mexer no desenho sem treinar de novo.
- `estilo.py` tem as cores e os elementos comuns: azul = dados indo; laranja = erro e gradiente; verde = pesos ajustados
  ou resultado.
- Os 9 gradientes foram conferidos no TensorFlow (diferença de 5,6e-17) e os passos dos otimizadores, no Keras (até
  0,001).
- O texto do Resumo cita os mesmos números das figuras. Se um JSON mudar, o texto precisa mudar junto.
- As cinco figuras da 2.7 usam a mesma perda, (peso 1² + 15 × peso 2²) ÷ 2, e as mesmas curvas (1,5; 4; 8; 14; 22), com
  duas exceções: `perda_tres_pesos` soma 5 × peso 3², e `formatos_da_perda` usa o MSE de duas redes reais em x = −2 a 2:
  `w·x + b` com alvo 2x + 1, e `w2·tanh(w1·x)` com alvo 2·tanh(x). Os caminhos do SGD nela saem de (−0,7; 1,4) e
  (−1,4; 0,7), com taxa 0,05 e 400 passos; outros inícios podem cair no mesmo fundo e desmentir a legenda.
- `validacao_cruzada` (refeita em 2026-12-29) tem três blocos: A, uma rodada por dentro; B, as cinco rodadas; C, o modelo
  final. Os quatro passos do bloco A têm os mesmos números da lista da 2.11. O tamanho das partes de teste (114 e 113) está
  fixo no `passo.py`, e um `assert` para o script se as notas do JSON não baterem com ele.
- Em `otimizadores`, as taxas foram escolhidas à mão para o caminho ficar visível. O texto avisa que não é um ranking.

## As oito figuras

| Arquivo | Seção do Resumo | Script gerador | Variável de ambiente |
|---|---|---|---|
| `cnn_canal_filtro_kernel.png` | 3.2 | `cnn_vocabulario.py` | `DESTINO_CNN` |
| `arquitetura_rnc.png` | 5.3 | `arquitetura_rnc.py` | `DESTINO_RNC` |
| `similaridade_cosseno_euclidiana.png` | 5.2.1 | `similaridade.py` | `DESTINO_SIM` |
| `vizinhanca_h_sigma.png` | 5.4.2 | `vizinhanca.py` | `DESTINO_VIZ` |
| `voronoi_rnc.png` | 5.2.2 | `voronoi.py` | `DESTINO_VOR` |
| `arquitetura_rnt.png` | 6.3 | `arquitetura_rnt.py` | `DESTINO_RNT` |
| `treinamento_rnt.png` | 6.5 | `treinamento_rnt.py` | `DESTINO_TREINO` |
| `celula_lstm.png` | 6.6.1 | `celula_lstm.py` | `DESTINO_LSTM` |

Há ainda `atividade_1/arquitetura_mlp.png`, feita **por engano** (o utilizador queria a da RNC).
Nunca foi inserida em lugar nenhum e continua existindo.

## Dois procedimentos que sempre se repetem

### 1. Arquivo bloqueado ao regravar

Se o PNG estiver aberto no editor, o `savefig` falha com `OSError: [Errno 22] Invalid argument`. Por
isso **todo script lê o caminho de saída de uma variável de ambiente**. O contorno:

```powershell
$tmp = "...\scratchpad\tmp.png"; $env:DESTINO_XXX = $tmp
& "C:\Users\marcos\anaconda3\python.exe" -u "...\script.py"
if ($?) { Copy-Item -Force $tmp "...\figura.png" }
```

### 2. Sempre olhar o PNG renderizado

**Em todas as sete figuras apareceram colisões de layout que só a inspeção visual pega.** Nenhuma
saiu pronta na primeira tentativa. Os defeitos recorrentes:

- título e subtítulo de painel impressos um sobre o outro (`set_title` mais um texto em `transAxes`);
- legenda colidindo com o rótulo do eixo;
- caixas estourando a borda do painel;
- rótulo de uma série colando na série vizinha — o pior de todos, porque **troca a identidade**;
- texto de duas linhas descendo e cruzando uma linha do desenho.

**Lição de projeto, não de posição:** na figura do Voronoi, o rótulo da região colidia com o do
neurônio porque o neurônio fica perto do centroide da própria região, que é onde o rótulo
naturalmente cai. A solução foi **juntar os dois numa caixa só**, eliminando a colisão por
construção em vez de empurrar coordenadas.

## Paleta e a skill `dataviz`

A skill exige rodar `scripts/validate_palette.js` em vez de julgar cor a olho. **O Node não está
instalado nesta máquina**, então as checagens foram portadas para Python em `valida_paleta.py`
(scratchpad): OKLab, simulação de daltonismo por Viénot/Brettel/Mollon (1999) e contraste WCAG,
medindo contra a superfície real destes painéis (`#f6f8fb`), não contra a `#fcfcfb` padrão da skill.

### O resultado que mudou um desenho

Para `vizinhanca_h_sigma.png` eu queria 4 curvas. A rampa azul **ordinal** da skill só pode ir do
passo 250 ao 700 em fundo claro, e **4 passos nesse intervalo dão ΔE ≈ 14,5**, abaixo do piso 15 de
visão normal — que a skill trata como falha dura que nem codificação secundária desculpa. Como
re-espaçar não resolve (o intervalo está esgotado), apliquei o remédio prescrito: **cortar séries**,
de 4 curvas para 3.

Escolhidos `#86b6ef` (σ = 2,0), `#256abf` (σ = 1,0) e `#0d366b` (σ = 0,5): ΔE 24,2 e 19,5 na visão
normal, nunca abaixo de 19,5 sob daltonismo.

O passo mais claro fica em 1,98:1 de contraste, abaixo de 3:1. Mitigado como a skill manda (relief
rule): cada curva tem rótulo direto e a seção traz a tabela numérica completa.

**Mapeamento invertido de propósito:** σ maior recebeu o tom **mais claro**, contrariando o "maior =
mais escuro" intuitivo, porque a curva de σ pequeno é um pico estreito colado no eixo e precisa da
tinta mais forte para ser legível. O mapeamento continua monotônico em σ, que é o que a regra exige.

### Regras de cor seguidas nas outras figuras

- **Áreas grandes nunca em cor saturada** (anti-padrão). No Voronoi, as regiões usam a versão bem
  clara de cada tom e a cor cheia fica só no ponto do neurônio.
- **Identidade nunca depende só da cor**: toda região e toda curva tem rótulo direto.
- Para dispersão, só as **três primeiras fatias categóricas** da skill são validadas para "todos os
  pares", que é o caso quando qualquer par de grupos pode aparecer lado a lado.

## Conteúdo e números de cada figura

### `cnn_canal_filtro_kernel.png`
Feita para resolver a confusão entre os quatro termos da unidade 03. **Os painéis 1 e 2 foram
refeitos a pedido do utilizador**, usando `foto.png` (um retrato dele) convoluída **de verdade**: os
mapas mostrados são saídas reais de convolução, não desenhos esquemáticos. O script carrega a foto
em escala de cinza, reduz para 150×200 e aplica os kernels com uma convolução 2D escrita à mão.

- **Painel 1 — camada 1:** entrada de **1 canal** e **3 filtros**. A foto aparece dividida em
  regiões, com uma janela 3×3 destacada e ampliada mostrando os 9 valores de pixel. Os 3 kernels
  são Sobel vertical, Sobel horizontal e laplaciano, e os 3 mapas resultantes mostram
  respectivamente bordas verticais, horizontais e contornos. O ponto pedagógico: **com 1 canal, cada
  filtro tem 1 kernel só, e aí filtro e kernel são a mesma coisa.**
- **Painel 2 — camada 2:** os 3 mapas anteriores viram **3 canais de entrada**, e a camada tem
  **6 filtros**. Um filtro é aberto para mostrar seus 3 kernels, um por canal, convergindo para
  `Σ + b`. O ponto pedagógico: **é aqui que filtro e kernel deixam de ser a mesma coisa.** Fecha com
  a conta: 6 × 3 = 18 kernels, e (3×3×3 + 1) × 6 = 168 parâmetros.
- **Painel 3:** o pipeline do MNIST camada a camada, com os shapes e os parâmetros reais (320,
  18.496, 206.218). Mantido como estava, a pedido do utilizador.

> A escolha de 1 canal na camada 1 e 3 canais na camada 2 foi do utilizador, e é melhor que a versão
> anterior: mostra a progressão em que a distinção entre filtro e kernel **aparece**, em vez de
> apresentá-la já pronta.

### `arquitetura_rnc.png`
Grade 4×4 em perspectiva, vencedor e vizinhos coloridos por distância na grade, e o nó de bias
**riscado** — porque a RNC clássica não tem bias, o que foi depois confirmado pelo código do
professor. O `−b` tracejado mostra onde ele entraria na variante com consciência (DeSieno, 1988).
Exemplo numérico: x = (0,8; 0,3), distâncias A = 0,85, B = 0,28 (vence), C = 0,36; com η = 0,5, B
vai para (0,7; 0,4) e o vizinho C, com metade da força, para (0,575; 0,15).

### `similaridade_cosseno_euclidiana.png`
O exemplo foi escolhido para as duas medidas **discordarem**: x = (0,2; 0,4), w_B = (0,4; 0,8),
w_C = (0,5; 0,1). d(x,w_B) = 0,447 com cosseno 1,000; d(x,w_C) = 0,424 com cosseno 0,614. A
euclidiana escolhe C, o cosseno escolhe B. Normalizando, x̂ = ŵ_B e d(x̂,ŵ_C) = 0,879 = √(2(1−cos)).
As linhas de cota são deslocadas perpendicularmente de propósito, porque x e w_B são colineares.

### `vizinhanca_h_sigma.png`
Curvas de h por distância na grade para três σ, e a mesma grade 5×5 colorida por h com σ = 2,0 e
σ = 0,5.

### `voronoi_rnc.png`
Dois painéis: o espaço como ele é (mediatrizes inteiras tracejadas, fronteiras reais em cor,
segmentos entre neurônios com ponto médio) e o mesmo espaço com o atributo 1 medido numa unidade 3×
maior, com a área que trocou de dono hachurada.

**Lição de medição:** a primeira versão imprimia A 24,2% e B 44,9% porque calculava as áreas na
mesma malha do desenho (700 pontos), divergindo da tabela da seção. Passou a medir numa malha de
6001×6001 percorrida em blocos: **A 24,12%, B 45,00%, C 30,87%**, troca de dono 30,47%. Isso
**confirmou** os valores já escritos no texto. Se a figura for refeita, manter a malha fina.

### `arquitetura_rnt.png`
Quatro painéis: rede enrolada, rede desenrolada nos 5 instantes (com `W` e `U` idênticos em todas as
cópias), caminho completo do dado com a contagem de parâmetros do Keras, e o gráfico do eco de um
pulso único (0,4621 → 0,1367).

### `treinamento_rnt.png`
BPTT, TBPTT e RTRL sobre a **mesma** cadeia de oito instantes, de propósito: o que muda é só o
caminho do gradiente. Mais tabela comparativa.

### `celula_lstm.png`
Os quatro portões, a esteira do cell state, por que resolve o vanishing, e a tabela neurônio simples
× LSTM × denso (100 / 2.600 / 10.400 parâmetros — a LSTM é exatamente 4× o recorrente simples).
