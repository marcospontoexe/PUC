# Redes Neurais: resumo de estudo

Este resumo reúne as 8 unidades da disciplina Redes Neurais, da PUCPR. Ele explica como funcionam
quatro tipos de rede (MLP, CNN, competitiva e temporal), como cada uma aprende e em que problema usar
cada uma. Foi escrito para quem está começando no assunto e tem noções de Python e de derivadas. No
final há tabelas comparativas, um glossário e perguntas para testar o que ficou.

Os conceitos, as listas de parâmetros e as frases atribuídas ao "material" vêm dos PDFs das 8 unidades.
Os exemplos numéricos foram criados para este resumo, e cada um mostra a conta ou diz de onde o valor
saiu. Nos pontos em que o material é impreciso, o texto avisa e explica a diferença.

## Índice

- [Mapa da disciplina](#mapa-da-disciplina)
- [Unidade 1: Introdução às Redes Neurais](#unidade-1-introdução-às-redes-neurais)
  - [1.1 O que é uma rede neural artificial (RNA)](#11-o-que-é-uma-rede-neural-artificial-rna)
  - [1.2 Como acontece o treinamento](#12-como-acontece-o-treinamento)
  - [1.3 Os quatro tipos de problema](#13-os-quatro-tipos-de-problema)
  - [1.4 Por que usar RNAs em vez de fazer manualmente](#14-por-que-usar-rnas-em-vez-de-fazer-manualmente)
  - [1.5 As quatro redes da disciplina](#15-as-quatro-redes-da-disciplina)
- [Unidade 2: Rede Neural MLP (Multi-Layer Perceptron)](#unidade-2-rede-neural-mlp-multi-layer-perceptron)
  - [2.1 Ambiente de desenvolvimento](#21-ambiente-de-desenvolvimento)
  - [2.2 Conceito](#22-conceito)
  - [2.3 Arquitetura: *fully connected*](#23-arquitetura-fully-connected)
  - [2.4 Como dimensionar as camadas](#24-como-dimensionar-as-camadas)
  - [2.5 Funções de ativação](#25-funções-de-ativação)
  - [2.6 Funções de perda (função custo)](#26-funções-de-perda-função-custo)
  - [2.7 Otimizadores](#27-otimizadores)
  - [2.8 Métricas de desempenho](#28-métricas-de-desempenho)
  - [2.9 Épocas e lotes](#29-épocas-e-lotes)
  - [2.10 Como funciona a atualização de pesos, em detalhe](#210-como-funciona-a-atualização-de-pesos-em-detalhe)
  - [2.11 Técnicas contra overfitting e de validação](#211-técnicas-contra-overfitting-e-de-validação)
  - [2.12 Conclusão da unidade](#212-conclusão-da-unidade)
- [Unidade 3: Rede Neural Convolucional (CNN)](#unidade-3-rede-neural-convolucional-cnn)
  - [3.1 Conceito e por que não usar uma MLP para imagens](#31-conceito-e-por-que-não-usar-uma-mlp-para-imagens)
  - [3.2 O vocabulário da CNN: canal, kernel, filtro e mapa de características](#32-o-vocabulário-da-cnn-canal-kernel-filtro-e-mapa-de-características)
  - [3.3 A operação de convolução, passo a passo](#33-a-operação-de-convolução-passo-a-passo)
  - [3.4 Como o mapa de características é gerado, do início ao fim](#34-como-o-mapa-de-características-é-gerado-do-início-ao-fim)
  - [3.5 Padding, stride e o cálculo das dimensões](#35-padding-stride-e-o-cálculo-das-dimensões)
  - [3.6 Pooling na prática](#36-pooling-na-prática)
  - [3.7 Flatten e camadas densas](#37-flatten-e-camadas-densas)
  - [3.8 As camadas de uma CNN, juntas](#38-as-camadas-de-uma-cnn-juntas)
  - [3.9 Como os pesos do filtro são ajustados](#39-como-os-pesos-do-filtro-são-ajustados)
  - [3.10 Arquitetura completa comentada: MNIST do início ao fim](#310-arquitetura-completa-comentada-mnist-do-início-ao-fim)
  - [3.11 A segunda convolução por dentro: 64 filtros sobre 32 mapas](#311-a-segunda-convolução-por-dentro-64-filtros-sobre-32-mapas)
  - [3.12 Hierarquia de características: o que cada camada aprende](#312-hierarquia-de-características-o-que-cada-camada-aprende)
  - [3.13 Quantidade de neurônios e filtros](#313-quantidade-de-neurônios-e-filtros)
  - [3.14 Funções de ativação](#314-funções-de-ativação)
  - [3.15 Funções de perda (lista ampliada da CNN)](#315-funções-de-perda-lista-ampliada-da-cnn)
  - [3.16 Otimizadores (lista ampliada da CNN)](#316-otimizadores-lista-ampliada-da-cnn)
  - [3.17 Métricas de desempenho](#317-métricas-de-desempenho)
  - [3.18 Épocas e tamanho do lote (*batch size*)](#318-épocas-e-tamanho-do-lote-batch-size)
- [Unidade 4: Comparativo de desempenho entre MLP e CNN](#unidade-4-comparativo-de-desempenho-entre-mlp-e-cnn)
  - [4.1 O experimento](#41-o-experimento)
  - [4.2 Recapitulação das arquiteturas](#42-recapitulação-das-arquiteturas)
  - [4.3 Pré-processamento (MNIST)](#43-pré-processamento-mnist)
  - [4.4 Checklists de configuração](#44-checklists-de-configuração)
  - [4.5 Conclusões da unidade](#45-conclusões-da-unidade)
- [Unidade 5: Rede Neural Competitiva (RNC)](#unidade-5-rede-neural-competitiva-rnc)
  - [5.1 Definição](#51-definição)
  - [5.2 Princípios básicos](#52-princípios-básicos)
  - [5.2.1 Mapeamento de entradas para neurônios, em detalhe](#521-mapeamento-de-entradas-para-neurônios-em-detalhe)
  - [5.2.2 O espaço de dados: onde os dados e os neurônios moram](#522-o-espaço-de-dados-onde-os-dados-e-os-neurônios-moram)
  - [5.3 Arquitetura](#53-arquitetura)
  - [5.4 Algoritmo de Kohonen: os 6 passos](#54-algoritmo-de-kohonen-os-6-passos)
  - [5.4.1 Como os pesos sinápticos são alterados, passo a passo](#541-como-os-pesos-sinápticos-são-alterados-passo-a-passo)
  - [5.4.2 A vizinhança em detalhe: o que são h e σ](#542-a-vizinhança-em-detalhe-o-que-são-h-e-σ)
  - [5.5 Pré-processamento dos dados](#55-pré-processamento-dos-dados)
  - [5.6 Avaliação do desempenho](#56-avaliação-do-desempenho)
- [Unidade 6: Rede Neural Temporal (RNT)](#unidade-6-rede-neural-temporal-rnt)
  - [6.1 Conceito](#61-conceito)
  - [6.1.1 A conexão recorrente, em detalhe](#611-a-conexão-recorrente-em-detalhe)
  - [6.2 Aplicações práticas](#62-aplicações-práticas)
  - [6.3 Arquitetura](#63-arquitetura)
  - [6.3.1 Neurônios temporais e o potencial de memória](#631-neurônios-temporais-e-o-potencial-de-memória)
  - [6.3.2 Sinapses temporais, em detalhe](#632-sinapses-temporais-em-detalhe)
  - [6.3.3 A camada de saída: classificação, regressão e geração de texto](#633-a-camada-de-saída-classificação-regressão-e-geração-de-texto)
  - [6.4 Fluxo de informação](#64-fluxo-de-informação)
  - [6.4.1 Retroalimentação temporal, em detalhe](#641-retroalimentação-temporal-em-detalhe)
  - [6.5 Algoritmos de aprendizado](#65-algoritmos-de-aprendizado)
  - [6.5.1 Como os pesos sinápticos são atualizados](#651-como-os-pesos-sinápticos-são-atualizados)
  - [6.6 Problemas comuns no treinamento](#66-problemas-comuns-no-treinamento)
  - [6.6.1 Vanishing e exploding gradient, em detalhe](#661-vanishing-e-exploding-gradient-em-detalhe)
  - [6.6.2 Hidden state, cell state e os portões, em detalhe](#662-hidden-state-cell-state-e-os-portões-em-detalhe)
  - [6.6.3 As arquiteturas que abandonaram a recorrência](#663-as-arquiteturas-que-abandonaram-a-recorrência)
  - [6.7 Parâmetros ajustáveis do modelo (código da disciplina)](#67-parâmetros-ajustáveis-do-modelo-código-da-disciplina)
  - [6.7.1 `neuronios_LSTM` e `neuronios_dense`: qual a diferença](#671-neuronios_lstm-e-neuronios_dense-qual-a-diferença)
  - [6.8 Como avaliar o modelo (console do Spyder)](#68-como-avaliar-o-modelo-console-do-spyder)
- [Unidade 7: RNC e RNT, duplo treinamento](#unidade-7-rnc-e-rnt-duplo-treinamento)
  - [7.1 O que muda em relação às unidades 5 e 6](#71-o-que-muda-em-relação-às-unidades-5-e-6)
  - [7.2 RNC: treinamento duplo](#72-rnc-treinamento-duplo)
  - [7.3 RNT: nova base](#73-rnt-nova-base)
- [Unidade 8: RNC e RNT, continuação (múltiplas variáveis)](#unidade-8-rnc-e-rnt-continuação-múltiplas-variáveis)
  - [8.1 RNC: treinamento triplo](#81-rnc-treinamento-triplo)
  - [8.2 RNT: treinar, salvar e reutilizar](#82-rnt-treinar-salvar-e-reutilizar)
  - [8.3 Conclusão da disciplina](#83-conclusão-da-disciplina)
- [Tabelas de síntese](#tabelas-de-síntese)
  - [Qual rede escolher](#qual-rede-escolher)
  - [Função de perda por tipo de problema](#função-de-perda-por-tipo-de-problema)
  - [Função de ativação por posição](#função-de-ativação-por-posição)
  - [Métrica por tipo de problema](#métrica-por-tipo-de-problema)
- [Glossário](#glossário)
- [Autoavaliação](#autoavaliação)
- [Referências](#referências)

---

## Mapa da disciplina

| Unidade | Tema | O que você deve saber fazer ao final |
|---|---|---|
| 1 | Introdução às redes neurais | Identificar o tipo de problema e escolher a rede adequada |
| 2 | MLP (*Multi-Layer Perceptron*) | Montar e parametrizar uma MLP; instalar o ambiente |
| 3 | CNN (*Convolutional Neural Network*) | Entender convolução, pooling, flatten e camadas densas |
| 4 | Comparativo entre MLP e CNN | Treinar as duas no MNIST (base de dígitos manuscritos) e comparar o desempenho |
| 5 | RNC (Rede Neural Competitiva, ou SOM) | Agrupar dados sem rótulo com o algoritmo de Kohonen |
| 6 | RNT (Rede Neural Temporal, RNN ou LSTM) | Prever séries temporais com memória de longo prazo |
| 7 | RNC e RNT: duplo treinamento | Treinar 2 modelos no mesmo código; trocar a base da RNT |
| 8 | RNC e RNT: continuação | Fazer o treinamento triplo; salvar e reutilizar o modelo treinado |

A ideia que guia a disciplina aparece já na unidade 1: "particularidade específica requer ferramenta
específica". Nenhuma rede é boa para tudo, então o primeiro passo é reconhecer o problema. O material
avisa que essa nem é a parte mais difícil: o maior desafio está em configurar os parâmetros da rede
escolhida.

---

## Unidade 1: Introdução às Redes Neurais

### 1.1 O que é uma rede neural artificial (RNA)

Uma RNA é uma estrutura de cálculo que procura imitar o funcionamento do cérebro humano. Ela nasceu da
necessidade de resolver problemas complexos demais para tratar à mão. Os elementos básicos são estes:

| Elemento | Papel |
|---|---|
| **Camada de entrada** | Recebe os dados brutos do elemento |
| **Camadas ocultas** | Processam e transformam a informação |
| **Camada de saída** | Produz o resultado (classe, valor previsto...) |
| **Pesos (sinapses)** | Conexões entre neurônios. São os números que a rede ajusta quando aprende |

A figura mostra esses elementos numa rede MLP (a rede multicamadas, assunto da unidade 2) com uma camada
oculta. Três medidas de uma fruta entram pela esquerda, quatro neurônios ocultos fazem as contas, e cada
neurônio da saída responde por uma classe: maçã ou laranja.

![Rede MLP com uma camada oculta](figuras/rede_mlp_exemplo.png)

Cada linha é um peso. São 3 × 4 = 12 entre a entrada e a camada oculta e 4 × 2 = 8 entre ela e a saída, o que
dá 20 pesos. Uma rede com mais camadas ocultas segue o mesmo desenho, com mais colunas no meio.

### 1.2 Como acontece o treinamento

1. Os dados entram pela camada de entrada.
2. Os cálculos "disparam" valores de camada em camada usando os pesos.
3. A camada de saída produz uma previsão.
4. A função de perda mede o erro entre previsão e valor real.
5. Os pesos são ajustados para reduzir esse erro.
6. Repete-se até o erro ser minimizado.

Na figura, os números são os passos dessa lista. As setas azuis levam os dados até a previsão. As laranja
levam o erro até os pesos, que são corrigidos antes da próxima volta.

![O ciclo de treinamento e a queda do erro](figuras/ciclo_treinamento.png)

O gráfico da direita vem de um treino feito para este resumo: uma rede pequena, com 9 números para ajustar, e
200 frutas simuladas. Cada época é uma passagem por todas as frutas. O erro começa em 0,68, cai depressa até
0,29 na época 20 e quase não muda dali até o fim, em 0,28.

> Nem sempre dá para chegar ao erro mínimo. O treino segue até obter um modelo satisfatório para o
> problema, mesmo que ele ainda erre de vez em quando.

### 1.3 Os quatro tipos de problema

| Problema | Definição | Exemplo do material |
|---|---|---|
| **Classificação** | Separar elementos em subconjuntos por características previamente definidas | Separar bolas vermelhas e azuis; reconhecer dígitos 0–9 |
| **Regressão** | Prever um valor numérico a partir de outros atributos do mesmo elemento | Prever autonomia (km) a partir da potência do motor (cv) |
| **Previsão de série temporal** | Prever um valor usando o histórico do próprio atributo | Projetar o próximo ponto de uma série |
| **Criação e desenvolvimento** | Tarefa criativa baseada em experiência acumulada | Projetar uma casa com base em conhecimento de engenharia |

#### Regressão ou série temporal: como distinguir

- Na regressão, relacionam-se atributos diferentes: a potência do motor ajuda a prever a autonomia.
- Na série temporal, o valor previsto depende dos valores passados do mesmo atributo: as cotações
  anteriores ajudam a prever a próxima.

### 1.4 Por que usar RNAs em vez de fazer manualmente

1. **Complexidade**: os cálculos e os processos iterativos são inviáveis à mão.
2. **Interpretação**: mesmo com boas ferramentas, as pessoas muitas vezes leem mal os resultados.
3. **Volume**: reconhecer um dígito é trivial para uma pessoa. Reconhecer milhões deles não é, e a
   dificuldade aí está na quantidade.

### 1.5 As quatro redes da disciplina

| Rede | Sigla | Aprendizado | Considera a estrutura espacial? | Uso típico |
|---|---|---|---|---|
| Rede multicamadas | **MLP** | Supervisionado | Não | Classificação, regressão, caracteres manuscritos |
| Rede convolucional | **CNN** | Supervisionado | Sim, por convolução e pooling | Imagens, detecção de objetos |
| Rede competitiva | **RNC** ou SOM | Não supervisionado | Não se aplica: organiza os dados numa grade própria | Agrupamento (clusterização) |
| Rede temporal | **RNT** ou RNN | Supervisionado ou não | Não se aplica: o foco é a ordem no tempo | Séries temporais, texto, sinais |

No aprendizado supervisionado, cada dado de treino vem com a resposta certa (o rótulo). No não
supervisionado não há rótulo, e a rede organiza os dados pelas semelhanças entre eles.

A coluna "Considera a estrutura espacial?" diz se a rede usa a posição dos dados, ou seja, se ela sabe quais
deles são vizinhos. Isso importa em imagens: um pixel escuro sozinho não diz nada, mas vários em sequência
formam o traço de um número.

- **MLP: não.** A imagem entra como uma lista de números, e a rede não sabe quais deles eram vizinhos.
- **CNN: sim.** Ela examina blocos de pixels vizinhos, com a convolução e o pooling (unidade 3).
- **RNC e RNT: não se aplica.** A grade da RNC organiza os neurônios, e não as posições dentro do dado. Na RNT,
  o que conta é a ordem no tempo: qual valor veio antes de qual.

Um teste mostra a diferença. No MNIST, uma base pública de dígitos manuscritos, todos os pixels foram trocados
de lugar, com a mesma troca em todas as imagens. Os valores continuam lá; só a vizinhança se perde. O acerto foi
medido em três situações. Elas mudam as imagens do treino, com que a rede aprende, e as do teste, que ela nunca
viu:

![Acerto da MLP e da CNN com pixels originais e embaralhados](figuras/estrutura_espacial.png)

1. **Treino e teste com a imagem original.** É o ponto de partida: a MLP acerta 92,9%, e a CNN, 96,7%.
2. **Treino e teste com a imagem embaralhada.** Aqui a rede é outra: começa com pesos sorteados e aprende do
   zero, já vendo as imagens embaralhadas. A MLP acerta 92,5%, quase o mesmo da situação 1, porque nunca usou a
   vizinhança. A CNN cai para 88,3%: os blocos que ela examina passaram a juntar pixels sem relação entre si.
3. **Treino com a original, teste com a embaralhada.** São as redes treinadas da situação 1, sem novo treino. As duas
   deixam de reconhecer os dígitos: a MLP acerta 7,7%, e a CNN, 10,4%. É o nível de quem chuta um dos 10
   dígitos (1 ÷ 10 = 10%).

A MLP da situação 3 falha porque cada peso que sai da entrada está preso a uma posição da lista de pixels. No
treino, ele se ajusta ao que costuma aparecer naquela posição. Se os pixels trocam de lugar depois, chega ali o
valor de outro ponto da imagem, e o peso aprendido não serve mais. Na situação 2 isso não acontece: como a troca
é sempre a mesma, cada posição recebe o mesmo ponto da imagem no treino e no teste.

Portanto, não considerar a estrutura espacial quer dizer que a MLP não aproveita a vizinhança para aprender. Não
quer dizer que, depois de treinada, ela continue acertando se os pixels mudarem de lugar.

Fonte: treinos feitos para este resumo. Cada valor é a média de 3 treinos com 10.000 imagens e 4 épocas, medida
nas 10.000 imagens de teste. A MLP tem uma camada oculta de 64 neurônios; a CNN, duas convoluções (16 e 32
filtros).

A LSTM (*Long Short-Term Memory*) é uma variante da RNT que mantém uma memória interna para aprender
dependências de longo prazo. É ela que aparece nos exercícios da disciplina.

> **Sobre as siglas:** o material também chama a rede competitiva de SNN (*Self-organizing Neural
> Network*). Fora dele, SNN costuma significar *Spiking Neural Network*, que é outro tipo de rede.

---

## Unidade 2: Rede Neural MLP (Multi-Layer Perceptron)

### 2.1 Ambiente de desenvolvimento

A disciplina usa o Anaconda, o Spyder 5 e o Python 3. As redes são montadas com o Keras, a parte do
TensorFlow que serve para criar e treinar modelos com poucas linhas de código. Estes são os passos do PDF
da unidade 2, de 2023:

1. Baixar o Anaconda em `www.anaconda.com/products/individual`.
2. Instalar com a opção "Instalar apenas para mim".
3. Abrir o Anaconda Navigator → aba Environments → Create (novo ambiente com Python atual).
4. Ainda em *Environments*, buscar por `tensorflow` e instalar os pacotes:
   - `keras`
   - `tensorboard`
   - `tensorflow`
   - `tensorflow-estimator`
   - `tensorflow-intel`
   - `tensorflow-io-gcs-filesystem`
   - `transformers`
5. Voltar à aba Home → instalar o Spyder → Launch.
6. No Spyder: View → Window layouts → Horizontal split.

Para conferir se deu certo, rode no console do Spyder:

```python
import tensorflow as tf
print(tf.__version__)
```

Deve aparecer o número da versão instalada, sem mensagem de erro de importação. Nas próximas vezes,
abra o Anaconda Navigator e clique em Launch, no Spyder da aba Home.

> **Atenção às versões:** o PDF pede "Python 3.1 (ou superior)", mas o TensorFlow atual exige uma versão
> bem mais nova. Escolha, ao criar o ambiente, uma versão do Python que o TensorFlow suporte. Alguns
> pacotes da lista, como o `tensorflow-estimator`, deixaram de acompanhar as versões recentes; se não
> aparecerem na busca, siga sem eles.

### 2.2 Conceito

A MLP é formada por camadas de neurônios ligadas em sequência. Cada neurônio multiplica as entradas
pelos pesos, soma tudo e passa o resultado por uma função de ativação, que gera a saída dele. No fim, a
rede compara a previsão com a resposta certa e ajusta os pesos pela retropropagação do erro
(*backpropagation*), detalhada na seção 2.10.

A figura traz uma rede pequena que responde se uma fruta é maçã (1) ou não (0). Ela volta na seção 2.10, com
todas as contas. Dentro dos círculos, Σ é a soma ponderada e f é a função de ativação.

![Os dados vão até a previsão e o erro volta até os pesos](figuras/mlp_ida_e_volta.png)

Na ida, a massa e a cor da fruta, já convertidas para a faixa de 0 a 1, atravessam a rede e viram a previsão
0,59, ou seja, 59% de chance de ser maçã. O certo era 1. Na volta, essa diferença percorre o caminho contrário
e diz quanto corrigir em cada peso.

> **Diferença em relação ao material:** o PDF chama de perceptron cada neurônio da camada de entrada e
> diz que ele aplica uma função de ativação. No uso comum, o perceptron é o neurônio que faz a soma
> ponderada e a ativação, ou seja, o das camadas ocultas e de saída. A camada de entrada só repassa os
> valores.

### 2.3 Arquitetura: *fully connected*

Cada neurônio de uma camada está ligado a todos os neurônios das camadas vizinhas, a anterior e a
seguinte. Os cálculos passam de camada em camada até chegar à saída.

![Ligação com todos os neurônios e ligação local](figuras/totalmente_conectada.png)

À esquerda, o neurônio azul recebe um valor de cada um dos 4 da entrada e envia o dele para os 3 da saída. Os
outros neurônios fazem o mesmo, por isso a quantidade de pesos cresce depressa: 4 × 5 + 5 × 3 = 35 pesos nesta
rede pequena, mais 8 vieses (o viés é um número próprio de cada neurônio, somado à conta dele). À direita, para
comparar, está a ligação local da CNN, em que cada neurônio recebe só um trecho da camada anterior.

### 2.4 Como dimensionar as camadas

A tabela traz a regra prática da unidade, aplicada à classificação de dígitos de 0 a 9 em imagens de 28×28
pixels. É o formato do MNIST, a base do teste da seção 1.5, que volta a aparecer nas unidades 3 e 4.

| Camada | Regra | Cálculo do exemplo |
|---|---|---|
| **Entrada** | = quantidade de dados de um único elemento | 28 × 28 = 784 neurônios |
| **Saída** | = quantidade de classes do problema | dígitos 0–9 = 10 neurônios |
| **Oculta** | ponto de partida: (entrada + saída) ÷ 2 | (784 + 10) ÷ 2 = 397 neurônios |

> **Atenção:** a regra da camada oculta é só um ponto de partida. Acertar o número de neurônios e de
> camadas ocultas é uma das maiores dificuldades de qualquer rede neural, e exige treinar várias vezes e
> comparar os resultados.

Na classificação, cada neurônio da saída dá a probabilidade da sua classe (com a softmax, seção 2.5), e a
resposta da rede é o neurônio de maior valor. O alvo do treino é 1 no neurônio certo e 0 nos demais. Na
prática, os valores ficam entre esses extremos e somam 1.

> **Cuidado com a contagem:** o material diz que a imagem do dígito 4 ativa "o quarto neurônio". Como as
> classes vão de 0 a 9, o dígito 4 corresponde ao quinto neurônio, que em Python tem índice 4, porque a
> contagem começa em 0.

### 2.5 Funções de ativação

São as funções que transformam a soma ponderada de cada neurônio na saída dele.

| Função | Comportamento | Onde usar |
|---|---|---|
| **ReLU** (*Rectified Linear Unit*) | Retorna 0 se a entrada for negativa; senão retorna a própria entrada | Camadas ocultas (padrão) |
| **Sigmoid** (logística) | `1 / (1 + e^(-x))`: leva qualquer valor para entre 0 e 1, o que permite ler a saída como probabilidade | Saída binária |
| **Tangente hiperbólica** (tanh) | `(e^x - e^(-x)) / (e^x + e^(-x))`: leva qualquer valor para entre -1 e 1 | Entradas simétricas em torno de zero |
| **Softmax** | Transforma os valores da camada em probabilidades, uma por neurônio, que somam 1 | Camada de saída em classificação multiclasse |

Nos gráficos, o eixo horizontal é a soma ponderada `z` que o neurônio calculou, e a altura da curva é a saída
dele.

![ReLU, sigmoid, tangente hiperbólica e softmax](figuras/funcoes_ativacao.png)

A sigmoid e a tanh ficam quase planas nas pontas: a partir de certo valor, aumentar `z` já não muda a saída.
Isso pesa no treino, como mostra a seção 2.10. A softmax não tem uma curva só, porque a saída de cada neurônio
depende dos outros da camada. No exemplo, os valores 2,0, 1,0 e 0,1 viram 65,9%, 24,2% e 9,9%. A conta do
primeiro é:

```
e^2,0 ÷ (e^2,0 + e^1,0 + e^0,1) = 7,389 ÷ (7,389 + 2,718 + 1,105) = 0,659
```

É por dar uma probabilidade a cada classe que a softmax fica na saída. Nas camadas ocultas ela atrapalharia: como a
soma é sempre 1, um neurônio só sobe se os outros descem, e ali cada um precisa reagir por conta própria.

### 2.6 Funções de perda (função custo)

Medem a diferença entre as previsões e os dados reais, e assim mostram se a rede está aprendendo.

| Função de perda | Tipo de problema |
|---|---|
| **Erro quadrático médio (MSE)** | Regressão |
| **Entropia cruzada** | Classificação |
| **Entropia cruzada binária** | Classificação com apenas 2 classes |
| **Erro absoluto médio (MAE)** | Regressão (média das diferenças absolutas) |

Todas dão uma nota ao erro, e quanto maior a nota, pior a previsão. O que muda é o peso que cada uma dá aos
erros grandes. Na figura, `ln` é o logaritmo natural e `ŷ` é a previsão da rede.

![Quanto cada função de perda castiga o erro](figuras/funcoes_perda.png)

- **MSE e MAE:** um erro de 3 custa 3 no MAE e 3² = 9 no MSE. Por elevar ao quadrado, o MSE castiga muito mais
  os erros grandes.
- **Entropia cruzada binária:** a resposta certa só pode ser 1 ou 0 (é maçã ou não é), e `ŷ` é a chance que a rede
  dá ao 1. Cada linha da figura vale para uma das duas respostas:
  - **Linha azul:** a resposta certa é 1. A perda é −ln(ŷ) e cai conforme `ŷ` se aproxima de 1.
  - **Linha laranja:** a resposta certa é 0. A perda é −ln(1 − ŷ) e cai conforme `ŷ` se aproxima de 0.

  Com `ŷ` = 0,9, a rede aposta alto no 1. Se a resposta certa é 1, a perda é −ln(0,9) = 0,11. Se é 0, a mesma
  aposta custa −ln(1 − 0,9) = 2,30. As linhas se cruzam em `ŷ` = 0,5, quando a rede está em dúvida, e ali a perda é
  0,69 nos dois casos.
- **Entropia cruzada:** só conta a probabilidade dada à classe certa. Os valores da figura são os da softmax da seção
  2.5: 0,659 (65,9%) para a classe A, 0,242 (24,2%) para a B e 0,099 (9,9%) para a C. Se a certa é a A, a perda é
  −ln(0,659) = 0,42. Se fosse a C, seria −ln(0,099) = 2,31.

### 2.7 Otimizadores

Ajustam os pesos dos neurônios durante o treinamento. Todos partem do gradiente, a medida de quanto a
perda muda quando um peso muda, e usam uma taxa de aprendizado, o número que regula o tamanho de cada ajuste.
Os dois aparecem com números mais abaixo, e a seção 2.10 mostra de onde o gradiente sai numa rede.

| Otimizador | Característica |
|---|---|
| **SGD** (*Stochastic Gradient Descent*) | Move os pesos na direção contrária à do gradiente da função de perda |
| **Adam** (*Adaptive Moment Estimation*) | Trabalha com médias móveis do gradiente; eficaz com dados diversos |
| **RMSprop** | Modula a taxa de aprendizado, evita oscilações, acelera a convergência |
| **Adagrad** | Adapta a taxa de aprendizado para cada parâmetro individualmente; bom quando os pesos têm escalas muito diferentes |

> A convergência é o ponto em que o treino deixa de trazer melhora significativa.

Para comparar o caminho de cada um, imagine uma rede com só dois pesos. Cada combinação de valores dos dois dá uma
perda, assim como cada ponto de um terreno tem uma altitude. Treinar é andar por esse terreno até o ponto mais
baixo. No exemplo, o terreno é um vale, e a altura dele sai desta fórmula:

```
perda = (peso 1² + 15 × peso 2²) ÷ 2
```

**De onde vem essa fórmula.** Ela não está no material nem saiu de uma rede treinada. Foi montada para este resumo, com
dois pesos para caber num desenho, e cada parte tem uma função:

* **Os quadrados** fazem a perda crescer sempre que um peso se afasta de zero, para qualquer lado. É o que forma o vale.
* **O 15** faz a perda reagir 15 vezes mais ao peso 2 que ao peso 1. É o que cria uma direção íngreme e outra quase
  plana. Outro número bem maior que 1 também serviria.
* **O ÷ 2** só simplifica o gradiente. A derivada de peso² é 2 × peso, e a divisão por 2 cancela esse 2.

Numa rede de verdade, ninguém escolhe a fórmula do terreno. Ela é a função de perda (seção 2.6) aplicada às previsões da
rede e aos dados de treino, então cada rede e cada base têm o seu.

Um vale parecido aparece, por exemplo, num neurônio com duas entradas e MSE, quando os valores de uma são 4 vezes maiores
que os da outra. O MSE eleva tudo ao quadrado, então uma direção fica 16 vezes mais íngreme (4²). É um dos motivos para
normalizar os dados antes do treino (seção 4.3).

![O vale da perda em três dimensões, visto de cima e em corte](figuras/vale_da_perda.png)

**O que são as curvas do mapa.** São como as curvas de nível de um mapa de relevo: todos os pontos de uma curva têm a
mesma perda. O número escrito sobre cada linha é essa perda: 1,5; 4; 8; 14 e 22. Os pontos P e Q servem de prova:

| Ponto | Peso 1 | Peso 2 | Perda |
|---|---|---|---|
| P | −4 | 0 | ((−4)² + 15 × 0²) ÷ 2 = 16 ÷ 2 = 8 |
| Q | −1 | 1 | ((−1)² + 15 × 1²) ÷ 2 = 16 ÷ 2 = 8 |

Os pesos são bem diferentes, mas a perda é igual, então P e Q estão na mesma curva, a escura. Andar em cima de uma
curva não melhora a rede. Para a perda cair, é preciso passar para uma curva mais de dentro, até chegar à estrela.

As cinco curvas do mapa são só uma amostra: entre uma e outra há infinitas outras, uma para cada valor de perda. Entre a
de 1,5 e a de 4, por exemplo, passa a da perda 2, onde está o ponto (2; 0): (2² + 15 × 0²) ÷ 2 = 2. As demais não foram
desenhadas só para não poluir o gráfico.

Compare um passo de tamanho 1 em cada direção, saindo do fundo, onde a perda é 0:

| Direção no mapa | O que muda | Perda depois do passo |
|---|---|---|
| Horizontal (seta azul) | peso 1, de 0 para 1 | 1² ÷ 2 = 0,5 |
| Vertical (seta laranja) | peso 2, de 0 para 1 | 15 × 1² ÷ 2 = 7,5 |

O passo é igual, mas na vertical a perda sobe 15 vezes mais (7,5 ÷ 0,5).

Uma direção é ladeira forte, e a outra direção é um chão quase plano.

No mapa, o sinal disso é o espaço entre as curvas:
* onde estão apertadas, a perda muda depressa.
* onde estão afastadas, muda devagar.

**Onde entra o gradiente:** O gráfico anterior é da perda. O gradiente é a inclinação (que tem um sinal positivo ou negativo) desse terreno no ponto em que a rede está,
com um valor para cada peso. O tamanho diz quão íngreme é aquela direção.

O sinal diz o que acontece ao aumentar o peso:
* positivo, a perda sobe.
* negativo, ela cai.

Neste vale, a derivada da fórmula dá um gradiente igual ao próprio peso 1 na horizontal e a
15 × peso 2 na vertical.

**O primeiro passo do SGD, conta por conta.** O treino começa com peso 1 = −4, peso 2 = 1,5 e taxa 0,12. O fundo está
em (0; 0), então os dois pesos precisam chegar a zero. Cada um é ajustado sozinho, com as mesmas três contas:

1. **Gradiente:** a inclinação no ponto em que o peso está.
2. **Passo:** taxa × gradiente. É quanto o peso vai andar.
3. **Peso novo:** peso atual − passo. O sinal de menos faz o peso andar para o lado em que a perda desce.

![O primeiro passo do SGD no peso 1 e no peso 2](figuras/primeiro_passo_sgd.png)

Peso 1, o da curva suave (horizontal no mapa):

```
gradiente = peso 1 = −4
passo     = 0,12 × (−4) = −0,48
peso novo = −4 − (−0,48) = −4 + 0,48 = −3,52
```

* O gradiente é negativo, ou seja, aumentar o peso faz a perda cair. Por isso ele aumenta, de −4 para −3,52.
* Faltavam 4 para chegar ao fundo, e ele andou só 0,48.

Peso 2, o da curva íngreme (vertical no mapa):

```
gradiente = 15 × peso 2 = 15 × 1,5 = 22,5
passo     = 0,12 × 22,5 = 2,7
peso novo = 1,5 − 2,7 = −1,2
```

* O gradiente é positivo, ou seja, aumentar o peso faz a perda subir. Por isso ele diminui, de 1,5 para −1,2.
* Faltava só 1,5 para chegar ao fundo, mas o passo foi de 2,7. O peso 2 passou do zero e parou do outro lado do vale.

A taxa foi a mesma para os dois. A diferença no tamanho do passo veio do gradiente.

No segundo passo, o gradiente do peso 2 fica negativo (15 × (−1,2) = −18) e o leva de volta:
−1,2 − 0,12 × (−18) = 0,96. É o vaivém que aparece no painel do SGD.

Na próxima figura, o ponto laranja é o início, cada ponto azul é um passo, e a estrela é o fundo do mesmo vale:

![Caminho do SGD, Adagrad, RMSprop e Adam até a menor perda](figuras/otimizadores.png)

- **SGD:** o gradiente é muito maior na direção íngreme, então ele vai e volta na vertical e avança pouco na
  horizontal.
- **Adagrad:** divide o passo pelo acumulado dos gradientes desde o início, e os passos vão encolhendo.
- **RMSprop:** faz uma divisão parecida, mas só com os gradientes recentes. Os passos ficam de tamanho parecido
  nas duas direções.
- **Adam:** junta a isso uma espécie de embalo. Por isso passa do fundo do vale e depois volta.

Fonte: simulação feita para este resumo, com a fórmula de perda acima, início em (−4; 1,5) e 30 passos. As taxas,
escritas nos painéis, foram escolhidas à mão para o caminho ficar visível.

A figura não é um ranking: com outras taxas, a ordem de chegada muda.

#### Dúvidas comuns sobre o gráfico da perda

**Por que a estrela fica em (0; 0)?** Por causa da fórmula escolhida para o exemplo, e não por regra. Nela, `peso 1²` e
`15 × peso 2²` nunca são negativos. A menor soma possível é 0, e ela só acontece com os dois pesos em zero. A escolha
serve para deixar as contas curtas.

Numa rede de verdade, a estrela fica nos valores que fazem a rede errar menos. O exemplo da esquerda, na figura abaixo,
é um neurônio que aprende 5 pontos da reta y = 2x + 1:

| x | −2 | −1 | 0 | 1 | 2 |
|---|---|---|---|---|---|
| y (resposta certa) | −3 | −1 | 1 | 3 | 5 |

A previsão dele é `w × x + b`, em que `w` é o peso e `b` é o viés. A perda só chega a zero com w = 2 e b = 1, então a
estrela fica em (2; 1).

![A perda de um neurônio e a de uma rede com camada oculta](figuras/formatos_da_perda.png)

**Todo gráfico da perda tem forma de tigela?** Não. A tigela aparece em casos simples, como o do neurônio da esquerda com
o MSE. Com camada oculta, os pesos passam pela função de ativação e multiplicam uns aos outros, e o terreno ganha outras
formas. No exemplo da direita há duas:

* **Mais de um vale.** Os pesos (1; 2) e (−1; −2) fazem a mesma previsão, porque os dois sinais trocados se cancelam. São
  dois fundos, os dois com perda 0.
* **Sela.** É o ponto (0; 0), marcado com um X. Dali a perda desce para dois lados e sobe para os outros dois, como numa
  sela de cavalo. O gradiente ali é zero, e o treino ficaria parado com uma perda de 2,41.

Redes maiores podem ter ainda mínimos locais, que são vales menos fundos que o melhor, e planaltos, regiões quase
planas em que o treino mal avança.

Por isso, o ponto de partida importa. Os dois caminhos azuis usam o mesmo SGD e chegam a fundos diferentes. É também um
dos motivos para os pesos começarem com valores sorteados, e não todos em zero.

A tigela continua boa para estudar, porque perto de um fundo o terreno costuma ter essa forma.

**E se fossem três pesos?** O terreno não caberia mais no desenho. Com dois pesos, cada um ocupa um eixo, e a perda ocupa
o terceiro, que é a altura. Com três pesos, os três eixos já estão ocupados, e não sobra um para a perda.

| Quantidade de pesos | O que dá para desenhar | Pontos com a mesma perda formam |
|---|---|---|
| 1 | uma curva, como a da taxa de aprendizado na seção 2.10 | pontos soltos |
| 2 | um terreno, ou o mapa dele | curvas |
| 3 | só o mapa, agora em três dimensões | cascas, uma dentro da outra |
| 4 ou mais | só fatias, com dois pesos de cada vez | algo que não dá para ver por inteiro |

A figura acrescenta ao exemplo um terceiro peso, com a parcela 5 × peso 3², e mostra dois jeitos de
olhar para o resultado:

![Cascas de mesma perda e fatias com o peso 3 parado](figuras/perda_tres_pesos.png)

* **Cascas:** cada casca é a versão em três dimensões de uma curva do mapa. O fundo está no centro, como o caroço de uma
  fruta.
* **Fatias:** o peso 3 fica parado num valor, e desenha-se o mapa dos outros dois. Com peso 3 = 1, a menor perda da fatia
  é 5 × 1² ÷ 2 = 2,5. Com peso 3 = 2, é 5 × 2² ÷ 2 = 10.

No treino, quase nada muda. O gradiente passa a ter três números, um por peso, e cada peso segue com as mesmas três
contas. No ponto (−4; 1,5; 1), por exemplo, o gradiente é (−4; 15 × 1,5; 5 × 1) = (−4; 22,5; 5).

A MLP da seção 1.5 tem 784 × 64 + 64 + 64 × 10 + 10 = 50.890 números para ajustar, entre pesos e vieses. Ninguém consegue
desenhar esse terreno, e nem é preciso: para treinar, basta o gradiente de cada um.

Fonte: contas feitas para este resumo. Na rede com camada oculta, as respostas certas são 2 × tanh(x), para os mesmos 5
valores de x. Os caminhos do SGD têm taxa 0,05 e 400 passos, com os 5 pontos num lote só.

### 2.8 Métricas de desempenho

Estas são as métricas de classificação. As de regressão (MSE, MAE e R²) estão nas seções 3.17 e 6.8.

Nas fórmulas, positivo é a classe que se quer encontrar. Se for maçã:

- **VP** (verdadeiros positivos) são as maçãs que a rede chamou de maçã.
- **FP** (falsos positivos) são as outras frutas que ela chamou de maçã.
- **FN** (falsos negativos) são as maçãs que ela deixou passar.

| Métrica | O que mede |
|---|---|
| **Acurácia** | Acertos ÷ total de previsões. É a mais básica e a mais usada |
| **Precisão** | VP ÷ (VP + FP): dos previstos como positivos, quantos eram mesmo |
| **Recall** (sensibilidade) | VP ÷ (VP + FN): dos que eram positivos, quantos a rede encontrou |
| **F1-Score** | 2 · precisão · recall ÷ (precisão + recall), a média harmônica das duas |

### 2.9 Épocas e lotes

- **Época** é uma passagem completa da rede por todo o conjunto de treino.
- **Lote** (*batch*) é o grupo de amostras processado antes de cada atualização dos pesos. O material
  chama o tamanho do lote de "número de amostras", e no Keras ele é o parâmetro `batch_size`.

Este é o exemplo do material, com uma base de 20 elementos:

```
Base total:   20 elementos
Divisão:      70% treino (14 elementos) / 30% teste (6 elementos)
              pode ser aleatória ou sequencial, conforme o algoritmo

Configuração: épocas = 7, lote = 2
Cada época:   14 elementos ÷ 2 por lote = 7 lotes
Treino todo:  7 épocas × 7 lotes = 49 lotes, e cada elemento é visto 7 vezes
```

A figura desenha a mesma conta. Os pesos são ajustados no fim de cada lote, e o lote seguinte já começa com os
pesos novos. Os 6 elementos de teste ficam de fora dos ajustes.

![Divisão da base, lotes de uma época e total de atualizações](figuras/epocas_e_lotes.png)

> **Diferença em relação ao material:** o PDF da unidade 2 lê esse exemplo como 7 rodadas de 2 elementos,
> que somariam os 14, com os pesos atualizados no fim de cada época. O Keras não funciona assim, e o
> próprio PDF da unidade 3 define a época como a passagem completa pelo treino. A conta do material só
> parece fechar porque o número de épocas (7) é igual ao número de lotes por época (7).

### 2.10 Como funciona a atualização de pesos, em detalhe

Aqui está o que acontece dentro de cada lote: a passagem dos dados para frente, o cálculo da perda, a
backpropagation e o trabalho do otimizador da seção 2.7.

#### Época, lote e step

```
Dataset de treino
  └── Época (1 passagem completa pelo dataset)
        └── Lote / Batch (subconjunto de amostras)
              └── Step (1 atualização de pesos)
```

**Os pesos mudam a cada lote, e não no fim da época.** Uma época com vários lotes tem várias
atualizações, uma por lote. A época só garante que a rede viu todos os dados de treino.

#### O que acontece em um step

**a) Forward pass (propagação para frente).** Os dados do lote atravessam a rede, camada por camada, até
gerar uma previsão `ŷ` para cada amostra:

```
z = (pesos · entrada) + viés
a = função_de_ativação(z)
```

O viés (*bias*) é um valor próprio de cada neurônio, somado à conta e ajustado no treino junto com os pesos.

**b) Cálculo da perda.** Compara-se `ŷ` (previsto) com `y` (real) usando a função de perda da seção 2.6, e
tira-se a média das `m` amostras do lote:

```
perda_do_lote = média( L(y_i, ŷ_i) )
```

**c) Backpropagation (retropropagação do erro).** Para cada peso, a rede precisa saber: se eu aumentar
este peso um pouquinho, a perda sobe ou desce, e quanto? A resposta é o gradiente (`∂perda/∂peso`).

A rede é uma cadeia de camadas, então o gradiente de um peso do início depende de tudo o que vem depois
dele. O motivo é que o peso não mexe na perda diretamente. Na rede da fruta (seção 2.2), veja o caminho do peso
`w`, que liga a entrada `x1` ao primeiro neurônio oculto, o `h1`:

```
w muda → a soma z1 do neurônio oculto muda → a saída a1 dele muda
       → a soma z do neurônio de saída muda → a previsão ŷ muda → a perda muda
```

Parece uma fila de dominós. O peso empurra só a primeira peça, e o que chega à última depende de quanto cada
peça empurra a seguinte. Se uma peça do meio quase não se mexe, o peso quase não altera a perda, por maior que
seja o empurrão inicial. Para saber o efeito de `w`, portanto, é preciso conhecer todos os elos depois dele.

A regra da cadeia do cálculo transforma isso em conta: mede quanto cada elo repassa ao seguinte e multiplica
tudo.

![A cadeia que liga um peso do início à perda](figuras/cadeia_gradiente.png)

Cada elo é uma derivada, isto é, quanto um valor muda quando o anterior muda um pouquinho. Os valores são os da
fruta com `x1` = 0,8 e resposta certa 1. As contas de onde eles saem estão logo adiante, em
[Uma amostra atravessando a rede, com números](#uma-amostra-atravessando-a-rede-com-números).

| Elo | O que ele responde | Conta | Valor |
|---|---|---|---|
| de `w` para `z1` | quanto a soma muda com o peso | é a própria entrada `x1` | 0,8 |
| de `z1` para `a1` | quanto a ReLU deixa passar | 1 se `z1` é positivo, 0 se é negativo | 1 |
| de `a1` para `z` | quanto a saída ouve esse neurônio | é o peso que liga os dois | 0,7 |
| de `z` para `ŷ` | quanto a sigmoid deixa passar | ŷ × (1 − ŷ) = 0,5886 × 0,4114 | 0,242 |
| de `ŷ` para a perda | quanto a perda muda com a previsão | a perda é −ln(ŷ), e a derivada dela é −1 ÷ ŷ = −1 ÷ 0,5886 | −1,699 |

```
gradiente de w = −1,699 × 0,242 × 0,7 × 1 × 0,8 = −0,230
```

O sinal negativo diz que aumentar `w` faz a perda cair. Dá para conferir refazendo a conta da rede com `w` = 0,51
em vez de 0,50: a perda vai de 0,5301 para 0,5278. A queda, de 0,0023, é o aumento de 0,01 vezes 0,230.

Os dois últimos elos da tabela aparecem no gradiente de todos os pesos da rede. Por isso a conta vai de trás para
frente: o que foi calculado na saída é aproveitado nas camadas anteriores, sem refazer nada. A ordem é esta:

```
1. Calcula o erro na camada de saída (a derivada da perda, ponderada pela derivada da ativação)
2. Propaga esse erro para a camada anterior, multiplicando pelos pesos que ligam as duas
   e pela derivada da ativação dessa camada
3. Repete até a primeira camada que tem pesos
```

**Por que a derivada da perda é ponderada pela derivada da ativação.** Ponderada, aqui, quer dizer multiplicada.
São os dois últimos elos da cadeia, e cada um responde a uma pergunta:

- A derivada da perda (−1,699) diz quanto a perda muda quando a previsão `ŷ` muda.
- A derivada da ativação (0,242) diz quanto a previsão `ŷ` muda quando a soma `z` muda.

O treino não consegue mexer em `ŷ` diretamente. Ele mexe nos pesos, os pesos mudam `z`, e essa mudança ainda
precisa atravessar a sigmoid para chegar à previsão. O erro foi medido depois da sigmoid, e o ajuste é feito antes
dela. A derivada da ativação faz a conversão entre os dois lados.

![A sensibilidade da sigmoid no meio e na ponta da curva](figuras/derivada_ativacao.png)

À esquerda, `z` sobe 1 em dois lugares da curva. No meio, a previsão sobe 0,21; na ponta, onde a sigmoid já está
quase plana, sobe só 0,01. O gráfico da direita mostra a derivada, que mede essa sensibilidade em cada ponto: 0,242
em `z` = 0,358 e 0,018 em `z` = 4. Sem a multiplicação, a rede trataria os dois casos como se fossem iguais.

No exemplo, −1,699 × 0,242 = −0,411. Esse é o erro da camada de saída, e ele é igual a `ŷ − y` = 0,589 − 1. A conta
fica simples assim porque a sigmoid está junto da entropia cruzada binária: −1/ŷ × ŷ·(1 − ŷ) = ŷ − 1.

Com o erro da saída pronto, os outros passos são multiplicações. O gradiente de um peso é o erro do neurônio em que ele
chega vezes o valor que entrou por ele:

```
peso de h1 para a saída:  −0,411 × 0,44     = −0,181
erro que chega ao h1:     −0,411 × 0,7 × 1  = −0,288
peso w, de x1 para h1:    −0,288 × 0,8      = −0,230   (o mesmo valor da cadeia)
```

Usar a sigmoid com a entropia cruzada tem uma vantagem. Se a rede erra com convicção (`z` = −4 e resposta certa 1), o
erro da camada de saída é −0,982, uma correção forte. Com o MSE no lugar da entropia cruzada, seria −0,035: a sigmoid
está quase plana naquele ponto, e a rede quase não aprenderia com um erro enorme.

No final, cada peso tem o seu gradiente: um número que diz em que direção, e com que força, aquele peso
contribuiu para o erro do lote.

**d) Atualização dos pesos.** Com os gradientes prontos, o otimizador ajusta cada peso. A forma mais
simples é a do SGD puro:

```
peso_novo = peso_antigo − taxa_de_aprendizado × gradiente
```

- Se o gradiente é positivo, aumentar o peso aumentaria o erro, então o peso diminui.
- Se é negativo, o peso aumenta.
- A taxa de aprendizado controla o tamanho do passo. Grande demais, o treino oscila sem convergir;
  pequena demais, fica lento.

Com taxa 0,1 e um lote só com aquela fruta, o peso `w` passaria de 0,5 para 0,5 − 0,1 × (−0,230) = 0,523.

A figura mostra o efeito da taxa, representada pela letra grega η (eta). A curva é a perda para cada valor de um
único peso, e o melhor valor é 2. Os quatro treinos partem do mesmo ponto laranja, com o peso em −2.

![Quatro taxas de aprendizado na mesma curva de perda](figuras/taxa_aprendizado.png)

| Taxa η | Peso depois do 1º passo | Perda depois de 6 passos (começa em 16) | O que acontece |
|---|---|---|---|
| 0,02 | −2 + 0,02 × 8 = −1,84 | 9,80 | anda no sentido certo, mas devagar |
| 0,30 | −2 + 0,30 × 8 = 0,4 | menos de 0,001 | chega ao fundo |
| 0,95 | −2 + 0,95 × 8 = 5,6 | 4,52 | passa do ponto e volta, e demora a se acertar |
| 1,05 | −2 + 1,05 × 8 = 6,4 | 50,2 | cada pulo cai mais longe, e a perda cresce |

Fonte: cálculo próprio, com perda = (w − 2)² e gradiente = 2·(w − 2), que vale −8 no ponto de partida. A taxa boa
depende da curva, então 0,30 não é uma recomendação. No Keras, o padrão é 0,01 no SGD e 0,001 no Adam e no
RMSprop.

Otimizadores como **Adam** e **RMSprop** partem da mesma ideia, mas ajustam o tamanho do passo de cada peso com
base no histórico dos gradientes. Em geral convergem mais rápido e dependem menos de uma taxa de
aprendizado escolhida a dedo.

O problema que eles atacam é usar a mesma taxa para todos os pesos. No SGD, um peso de gradiente grande dá saltos
enormes, e um de gradiente pequeno quase não sai do lugar. Cada um corrige isso à sua maneira:

- **RMSprop:** guarda, para cada peso, uma média recente dos gradientes ao quadrado (`v`) e divide o gradiente pela
  raiz dela. É como medir o gradiente em relação ao tamanho que ele costuma ter.
- **Adam:** faz essa mesma divisão e ainda troca o gradiente do momento pela média dos gradientes recentes (`m`). Se
  eles apontam ora para um lado, ora para o outro, a média quase se anula. Se insistem no mesmo lado, ela se mantém.

```
RMSprop:  v = 0,9 × v + 0,1 × gradiente²
          peso_novo = peso_antigo − taxa × gradiente ÷ √v

Adam:     m = 0,9 × m + 0,1 × gradiente
          v = 0,999 × v + 0,001 × gradiente²
          peso_novo = peso_antigo − taxa × m ÷ √v
```

Os valores 0,9 e 0,999 são os padrões do Keras. No Adam, `m` e `v` ainda passam por uma correção, porque as duas
médias começam em zero e sairiam pequenas demais nos primeiros passos.

![Tamanho do passo de dois pesos com SGD, RMSprop e Adam](figuras/adam_rmsprop.png)

A figura acompanha dois pesos por 20 atualizações. O peso A recebe um gradiente grande que troca de sinal (4, −3,6,
4, −3,6...), e o peso B, um gradiente pequeno e constante (0,04). A altura da barra é o passo dividido pela taxa.

- **SGD:** o passo é o próprio gradiente. O de A é até 100 vezes maior que o de B (4 ÷ 0,04), e a barra de B nem
  aparece.
- **RMSprop:** os dois pesos terminam com passos de tamanho próximo de 1. B passa a andar de verdade, e A
  continua indo e voltando, agora com pulos menores. As primeiras barras são mais altas porque `v` começa em zero e
  ele não tem a correção do Adam.
- **Adam:** as idas e vindas de A quase se cancelam, e B dá um passo de tamanho 1 em todas as atualizações.

Fonte: simulação feita para este resumo com as fórmulas acima. Os passos foram comparados com os dos otimizadores do
Keras, e a diferença não passou de 0,001.

#### Uma amostra atravessando a rede, com números

**1. A amostra vira um vetor.** Antes do treino, cada amostra (uma imagem, uma linha de tabela) é
convertida em números, geralmente normalizados entre 0 e 1. No MNIST, uma imagem de 28×28 vira um vetor
de 784 valores, um por pixel. A camada de entrada não calcula nada: só repassa esses valores.

**2. Cada neurônio faz duas operações.** Na MLP, todo neurônio recebe o vetor inteiro da camada anterior
e tem um peso para cada conexão que chega:

```
z = (x1·w1 + x2·w2 + ... + xn·wn) + viés   ← soma ponderada de tudo o que chega
a = função_de_ativação(z)                  ← decide o quanto o neurônio dispara
```

O valor `a` vira uma das entradas de todos os neurônios da camada seguinte, e o processo se repete até a
saída.

![Os dois neurônios ocultos por dentro](figuras/neuronio.png)

A figura abre os dois neurônios ocultos da rede da fruta. Eles recebem as mesmas entradas, mas cada um tem os
próprios pesos e o próprio viés, então reagem de forma diferente: o `h1` dispara com 0,44 e o `h2` fica em 0. O item
3 refaz essas contas por escrito.

**3. A conta completa.** A rede do exemplo tem 2 entradas, 2 neurônios ocultos e 1 saída, e decide se uma
fruta é maçã (1) ou não (0). Os atributos já normalizados são a massa, `x1 = 0,8`, e a intensidade da cor,
`x2 = 0,3`. Os pesos e os vieses foram escolhidos só para o exemplo:

| Neurônio | Pesos | Viés | Ativação |
|---|---|---|---|
| `h1` (oculto) | 0,5 e −0,2 | 0,1 | ReLU |
| `h2` (oculto) | −0,3 e 0,6 | −0,1 | ReLU |
| saída | 0,7 e 0,9 | 0,05 | Sigmoid |

```
Neurônio h1:
  z = (0,8 × 0,5) + (0,3 × −0,2) + 0,1  = 0,40 − 0,06 + 0,10 =  0,44
  a = ReLU(0,44)  = 0,44        ← positivo, passa direto

Neurônio h2:
  z = (0,8 × −0,3) + (0,3 × 0,6) − 0,1  = −0,24 + 0,18 − 0,10 = −0,16
  a = ReLU(−0,16) = 0           ← negativo, a ReLU zera

Saída:
  z = (0,44 × 0,7) + (0 × 0,9) + 0,05   = 0,308 + 0 + 0,05 = 0,358
  ŷ = Sigmoid(0,358) = 1 / (1 + e^−0,358) ≈ 0,589
```

A rede estima 58,9% de chance de ser maçã. O neurônio `h2` ficou em 0 para esta amostra, e isso é normal:
com outra fruta, ele pode ligar.

É desse liga e desliga que vem a não linearidade da ReLU. Numa conta linear, cada entrada tem sempre o mesmo efeito no
resultado. A ReLU quebra isso porque zera a soma negativa e deixa passar a positiva. Assim, a conta que chega à saída
depende de quais neurônios ligaram:

| Caso | `h1` | `h2` | Conta da saída |
|---|---|---|---|
| Com ReLU, esta fruta | ligado | desligado | z = 0,35·x1 − 0,14·x2 + 0,12 |
| Com ReLU, uma fruta de massa 0,2 e cor 0,9 | ligado | ligado | z = 0,08·x1 + 0,40·x2 + 0,03 |
| Sem ReLU, qualquer fruta | passa direto | passa direto | z = 0,08·x1 + 0,40·x2 + 0,03 |

Cada conta sai de colocar as fórmulas dos neurônios ligados dentro da fórmula da saída. Na primeira linha, só o `h1`
entra: 0,7 × (0,5·x1 − 0,2·x2 + 0,1) + 0,05. As outras duas são iguais porque, com os dois ligados, a ReLU não altera
nada.

Com os mesmos pesos, mais cor (`x2`) diminui a chance de ser maçã na primeira fruta (−0,14) e aumenta na segunda (+0,40).
Sem a ReLU, a conta seria uma só para todas. Um único neurônio, com pesos 0,08 e 0,40, faria o trabalho dos dois
ocultos, e empilhar mais camadas não mudaria nada.

**4. A perda dessa amostra.** A rede respondeu 58,9% de chance de ser maçã. A perda dá uma nota a essa resposta,
comparando-a com o rótulo verdadeiro, `y`. Como só há duas respostas possíveis, maçã (1) ou não (0), a função usada é
a entropia cruzada binária (seção 2.6):

```
L = −[ y·ln(ŷ) + (1−y)·ln(1−ŷ) ]
```

A fórmula tem dois termos, mas só um conta em cada amostra. O rótulo funciona como uma chave que liga um e desliga o
outro:

- Se a fruta é maçã (`y = 1`), o segundo termo é multiplicado por 0 e some. Sobra L = −ln(ŷ).
- Se não é maçã (`y = 0`), quem some é o primeiro. Sobra L = −ln(1 − ŷ).

Esta fruta é maçã. Com a previsão em quatro casas (0,5886), para não perder precisão, a conta fica assim:

```
L = −[ 1 × ln(0,5886) + 0 × ln(0,4114) ] = −[ −0,530 + 0 ] = 0,530
```

![A perda da amostra na curva e na fórmula](figuras/perda_amostra.png)

O logaritmo de um número entre 0 e 1 é negativo, e o sinal de menos na frente deixa a perda positiva. O logaritmo foi
escolhido pelo formato da curva: a perda é zero quando a rede dá 100% de chance à resposta certa e sobe cada vez mais
depressa conforme essa chance se aproxima de zero. Com a resposta certa igual a 1:

| Previsão ŷ | Perda −ln(ŷ) | Como ler |
|---|---|---|
| 0,99 | 0,010 | acertou com convicção |
| 0,90 | 0,105 | acertou com folga |
| 0,589 (a nossa) | 0,530 | acertou, mas com pouca certeza |
| 0,50 | 0,693 | ficou em dúvida |
| 0,10 | 2,303 | errou com convicção |

Quanto mais perto de 1 estivesse `ŷ`, menor seria a perda. Repare que a rede acertou, já que 0,589 passa de 0,5, e
mesmo assim a perda não é zero: ainda há o que melhorar. E a perda não é uma porcentagem, então 0,530 não quer dizer
53% de erro. Ela serve para comparar uma previsão com outra.

**5. O que ainda não aconteceu.** Nenhum peso mudou até aqui, porque o **forward pass** só produz a previsão
e a perda. A **backpropagation** também não roda amostra por amostra: todas as amostras do lote passam pela
rede (em paralelo, com multiplicação de matrizes, que é o que a GPU acelera), no final de um lote tira-se a
média das perdas e só então a backpropagation roda, uma vez. Sai daí um gradiente por peso e uma atualização
por lote.

Para ver isso com números, junte ao lote uma segunda fruta, com `x1` = 0,2 e `x2` = 0,9, que não é maçã (`y = 0`). Os
pesos são os mesmos, e a perda do lote é a média das duas:

```
h1 = ReLU(0,2 × 0,5 + 0,9 × (−0,2) + 0,1)     = 0,02
h2 = ReLU(0,2 × (−0,3) + 0,9 × 0,6 − 0,1)     = 0,38
ŷ  = Sigmoid(0,02 × 0,7 + 0,38 × 0,9 + 0,05)  = Sigmoid(0,406) ≈ 0,600

perda da fruta 2 = −ln(1 − ŷ)                 = 0,9166   (com ŷ sem arredondar)
perda do lote    = (0,530 + 0,9166) ÷ 2      ≈ 0,723
```

"Um gradiente por peso" quer dizer que a backpropagation não devolve um número só para a rede inteira. Esta rede tem 9
parâmetros (6 pesos e 3 vieses), então saem 9 gradientes. Cada um responde por um único peso: se só ele subir um
pouquinho, a perda do lote sobe ou desce, e quanto?

![Os 9 gradientes do lote e a atualização de cada peso](figuras/gradiente_por_peso.png)

Leia uma linha por vez, da esquerda para a direita. Na primeira, que é o peso `w` de `x1` para `h1`:

1. A fruta 1 pede para o peso subir (gradiente −0,230), e a fruta 2 pede para ele descer (0,084).
2. O gradiente do peso é a média das duas: (−0,230 + 0,084) ÷ 2 = −0,073. A fruta 1 pesou mais.
3. O otimizador faz uma única atualização, com taxa 0,1: 0,5 − 0,1 × (−0,073) = 0,507.

Cada uma das outras linhas segue a mesma conta com os próprios números, por isso uns pesos sobem e outros descem. Os
zeros da fruta 1 estão nas linhas ligadas ao `h2`: a ReLU desligou esse neurônio para ela, então mexer um pouco
nesses pesos não mudaria a perda dela.

As duas colunas de frutas estão na figura só para mostrar de onde vem a média. Na prática, a rede não faz uma
backpropagation para cada fruta: a derivada da média das perdas é igual à média das derivadas, e uma passagem única
sobre a perda do lote já entrega a coluna "gradiente do peso".

Com os pesos novos, a perda das mesmas duas frutas cai de 0,723 para 0,704. É pouco, mas o treino repete isso a cada
lote.

Fonte: cálculo próprio com a rede da fruta e SGD; os 9 gradientes foram conferidos no TensorFlow.

#### Época, lote e atualizações no exemplo da seção 2.9

Com 14 elementos de treino, 7 épocas e lote de 2:

```
14 elementos ÷ lote de 2 amostras =  7 lotes por época
1 época  =  7 lotes  =  7 forward pass + 7 backpropagation + 7 atualizações de peso
7 épocas × 7 lotes  =  49 atualizações no treinamento inteiro
```

O contador do otimizador no Keras confirma: um treino com 14 amostras, `batch_size=2` e `epochs=7` termina
em 49 atualizações. O tamanho do lote muda esse número e também o nome da técnica:

| Tamanho do lote | Nome técnico | Atualizações por época (14 ÷ lote) |
|---|---|---|
| 14 (todo o treino de uma vez) | *Batch Gradient Descent* | 1 |
| 2 (o exemplo da seção 2.9) | *Mini-batch Gradient Descent* | 7 |
| 1 | *Stochastic Gradient Descent* (SGD) | 14 |

> No Keras, o otimizador chamado `SGD` normalmente trabalha com mini-lotes. O nome "estocástico" ficou,
> mas quase ninguém mais treina com lote de tamanho 1.

#### O ciclo completo em pseudocódigo

O treino tem dois laços, um dentro do outro. O de fora conta as épocas. O de dentro percorre os lotes, e é nele que os
pesos mudam:

![Os dois laços do treinamento](figuras/ciclo_completo.png)

Em pseudocódigo, com o que cada passo recebe e o que entrega:

```
pesos = valores pequenos sorteados

para cada ÉPOCA (1 a N):
    embaralha os dados de treino (recomendado quando não é uma série temporal)

    para cada LOTE dentro da época:
        1. forward pass      previsões  = rede(amostras do lote, pesos)
        2. perda             perda      = média dos erros entre previsões e valores reais
        3. backpropagation   gradientes = um para CADA peso, da saída para a entrada
        4. otimizador        CADA peso  = peso − taxa × gradiente desse peso

    fim da época: mede a perda e a métrica no conjunto de validação, se houver
                  (aqui os pesos não mudam)
```

O passo 4 está na forma do SGD; o Adam e o RMSprop trocam só essa linha. Em séries temporais, o que não se pode
embaralhar é a ordem dos instantes, como explica a seção 6.4.1. No Keras, o ciclo inteiro cabe numa chamada:
`model.fit(X_train, y_train, epochs=7, batch_size=2)`.

### 2.11 Técnicas contra overfitting e de validação

O material da unidade 2 não trata destas técnicas. Elas estão aqui porque atacam um problema de qualquer
rede: o overfitting (sobreajuste), quando o modelo decora o treino em vez de aprender o padrão e passa a
errar com dados novos.

#### Dropout

Durante o treinamento, a cada lote, a rede desliga ao acaso uma fração dos neurônios de uma camada (20% ou
50%, por exemplo). Eles não participam daquele passo.

- **Por que funciona:** a rede não consegue depender do caminho entre certos neurônios específicos
  (co-adaptação), então cada um precisa aprender algo útil por conta própria.
- **Quando usar:** só no treino. Na previsão real, todos os neurônios voltam a funcionar.

```python
from tensorflow.keras.layers import Dense, Dropout

# supõe que model, um Sequential do Keras, já existe
model.add(Dense(128, activation='relu'))
model.add(Dropout(0.3))  # desliga 30% dos neurônios desta camada a cada passo
```

#### Regularização L1 e L2

Somam à função de perda uma penalidade pelo tamanho dos pesos, o que força a rede a mantê-los pequenos.

| | L1 (Lasso) | L2 (Ridge ou *weight decay*) |
|---|---|---|
| Penalidade | soma dos valores absolutos dos pesos | soma dos quadrados dos pesos |
| Efeito | tende a zerar os pesos pouco relevantes, o que funciona como seleção de atributos | encolhe todos os pesos de forma suave, e raramente zera algum |
| Uso típico | quando se suspeita que só alguns atributos importam | caso geral, mais comum em redes neurais |

- **Por que funciona:** pesos muito grandes fazem a rede reagir de forma extrema a pequenas variações da
  entrada, sinal de que ela está decorando o ruído do treino. Penalizá-los suaviza o modelo.

**O que é o alpha.** É a força da penalidade, um número escolhido antes do treino:

```
perda total = erro da previsão + alpha × penalidade
```

Com alpha 0, não há penalidade. Quanto maior ele for, menores ficam os pesos. Se for grande demais, encolher os pesos
passa a valer mais que acertar, e a rede deixa de aprender. No exemplo da próxima figura, o peso da entrada 1 vale 1,75
sem penalidade. Com a L1, ele cai para 1,45 com alpha 0,3, para 0,75 com alpha 1 e chega a zero com alpha 2.

Não há um valor certo para todos os casos: testam-se alguns e fica o que der o melhor resultado na validação.

A figura mostra de onde vem a diferença entre a L1 e a L2. Em cima está a força com que cada penalidade puxa um peso
para zero, conforme o tamanho dele. Embaixo está o resultado num neurônio com 8 entradas, em que só a 1, a 4 e a 6
influenciam a resposta.

![Como L1 e L2 puxam os pesos para zero](figuras/regularizacao_l1_l2.png)

- **L1:** puxa com a mesma força um peso grande e um pequeno. No exemplo, cada um perde 0,3 de tamanho. O peso da
  entrada 1 cai de 1,75 para 1,45, e os que tinham menos de 0,3 chegam a zero. Das 5 entradas sem influência, 4 saem da
  conta; a 7 resiste, com −0,12.
- **L2:** puxa em proporção ao tamanho, então o puxão quase some quando o peso fica pequeno. No exemplo, todos encolhem
  um terço: o da entrada 1 vai de 1,75 para 1,17, e o da 7, de −0,42 para −0,28. Nenhum zera.

Fonte: simulação feita para este resumo, com 40 amostras e entradas sem correlação entre si, nos modelos
`LinearRegression` (sem penalidade), `Lasso` (L1, alpha = 0,3) e `Ridge` (L2, alpha = 20) do scikit-learn. Os dois
alphas não se comparam, porque o `Lasso` usa a média dos erros das amostras, e o `Ridge`, a soma. Numa rede treinada no
Keras com SGD ou Adam, os pesos com L1 ficam muito perto de zero, mas raramente em zero exato.

```python
from tensorflow.keras.layers import Dense
from tensorflow.keras.regularizers import l2

# 0.01 é o alpha, a força da penalidade: quanto maior, menores ficam os pesos
model.add(Dense(128, activation='relu', kernel_regularizer=l2(0.01)))
```

#### Early Stopping

Acompanha uma métrica no conjunto de validação a cada época e interrompe o treinamento quando ela para de
melhorar por N épocas seguidas (o parâmetro *patience*).

- **Por que funciona:** o erro de validação costuma descer, chegar a um mínimo e voltar a subir enquanto o
  erro de treino continua caindo. Essa virada é o overfitting começando. Com `restore_best_weights=True`, o
  modelo termina com os pesos da melhor época, e não com os da última.

```python
from tensorflow.keras.callbacks import EarlyStopping

# supõe que model já foi compilado e que X_train e y_train já existem; 20% do treino vira validação
es = EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True)
model.fit(X_train, y_train, validation_split=0.2, epochs=200, callbacks=[es])
```

#### Validação cruzada (*cross-validation*)

Em vez de uma única divisão entre treino e teste, como a de 70/30 da seção 2.9, os dados são divididos em
k partes (*folds*). O modelo é treinado k vezes, cada vez com k−1 partes no treino e a parte restante no
teste, e o desempenho final é a média das k rodadas (*k-fold cross-validation*).

- **Por que funciona:** numa divisão única, a parte de teste pode ter saído fácil ou difícil por sorte. Com
  k rodadas em partes diferentes, a estimativa do desempenho fica mais confiável.

**Como os pesos são ajustados.** Durante cada treino, em tempo real, lote a lote, do jeito que a seção 2.10 mostra.
Os pesos das rodadas nunca são somados nem viram média. Cada rodada é um treino separado:

1. Cria-se um modelo novo, com pesos sorteados. Aproveitar os da rodada anterior seria trapaça, porque eles já viram a
   parte que agora serve de teste.
2. O modelo treina com k−1 partes, por várias épocas, e os pesos mudam a cada lote.
3. Os pesos são congelados e o modelo prevê a parte de teste. Sai uma nota.
4. A nota é guardada, e o modelo é descartado.

![Os quatro passos de uma rodada, as cinco rodadas e o modelo final](figuras/validacao_cruzada.png)

- **Bloco A:** os quatro passos da lista, com os dados da rodada 1.
- **Bloco B:** as cinco rodadas. A nota é a porcentagem de acerto no teste. Na rodada 1 foram 5 erros em 114 exames,
  então (114 − 5) ÷ 114 = 95,6%.
- **Bloco C:** a média das notas, (95,6 + 97,4 + 96,5 + 96,5 + 98,2) ÷ 5 = 96,8%. Com uma divisão só, a estimativa
  poderia ter saído 95,6% ou 98,2%, dependendo da sorte.

**Por que o modelo é descartado.** O objetivo da rodada é dar uma nota à configuração, isto é, às escolhas feitas antes
do treino: quantos neurônios, quantas épocas, qual o tamanho do lote. A configuração não se perde, porque volta a ser
usada no treino final. Já ficar com um dos cinco modelos não compensa, por dois motivos:

- **Ele viu menos dados.** O da rodada 1 treinou com 455 exames, e o modelo final treina com os 569.
- **A nota mais alta pode ser sorte.** Cada modelo foi testado em exames diferentes, e uns são mais fáceis que outros.
  Da melhor nota para a pior, a diferença é de só 3 erros: 2 em 113 exames contra 5 em 114.

O modelo que vai para o uso sai de um treino a mais, do zero e com todos os dados, usando a configuração aprovada nas
rodadas. A média das notas é a estimativa do desempenho dele.

Tirar a média dos pesos não funcionaria. Cada rodada parte de um sorteio diferente e chega a uma combinação própria, em
que os pesos só fazem sentido juntos. Nesse mesmo exemplo, um dos pesos terminou as cinco rodadas valendo 0,205, −0,171,
−0,220, 0,211 e 0,479. A média, 0,101, não corresponde a nenhuma das redes treinadas.

Fonte: treinos feitos para este resumo com a base de câncer de mama do scikit-learn (569 exames, tumor maligno ou
benigno) e uma MLP de 8 neurônios ocultos, em 30 épocas com lote de 32.

> A validação cruzada comum embaralha os dados entre os folds, e por isso não serve para séries temporais
> (unidade 6): ela treinaria com dados do futuro para prever o passado, usando uma informação que o modelo
> não teria na vida real.

#### Walk-forward validation

É a versão da validação cruzada para séries temporais. Ela respeita a ordem cronológica: a janela de treino
avança no tempo e o teste é sempre o ponto seguinte.

```
Rodada 1: treino[1..10]  → testa em [11]
Rodada 2: treino[1..11]  → testa em [12]
Rodada 3: treino[1..12]  → testa em [13]
...
```

Existe também a variante com janela de tamanho fixo, que desliza em vez de crescer.

![Walk-forward com janela que cresce e com janela fixa](figuras/walk_forward.png)

- **Por que funciona:** simula o uso real, em que se prevê o próximo valor só com o que já aconteceu. Uma
  divisão única, com o período mais antigo no treino e o mais recente no teste, também respeita a ordem,
  mas mede o desempenho num período só.

**Como os pesos são ajustados.** Igual à validação cruzada: lote a lote, dentro do treino de cada rodada, e sem média de
pesos. O ponto de teste é previsto com os pesos congelados, e a média do final é a dos erros. A diferença está na ordem.
Quando a rodada 2 começa, o instante 11 já aconteceu, então ele deixa de ser teste e entra no treino.

Cada rodada pode começar de dois jeitos:

- **Do zero**, com pesos novos. É o mais simples de interpretar e o mais demorado, com um treino completo para cada ponto
  previsto.
- **Dos pesos da rodada anterior**, com algumas épocas a mais que já incluem o ponto novo. É mais rápido, e aqui não é
  trapaça: tudo o que esses pesos viram está no passado do ponto que falta prever.

### 2.12 Conclusão da unidade

Parâmetros mal escolhidos levam a uma perda muito alta e a poucos acertos. O material
destaca as funções de ativação e de perda, o número de neurônios na camada oculta, a divisão entre treino e
teste (70/30) e o número de épocas.

---

## Unidade 3: Rede Neural Convolucional (CNN)

### 3.1 Conceito e por que não usar uma MLP para imagens

A CNN é uma arquitetura de rede neural profunda usada em visão computacional, como reconhecimento de
imagens e processamento de vídeo. Ela foi projetada para dados com muitas dimensões e aprende padrões
visuais em níveis: primeiro bordas, depois formas, depois objetos.

A MLP já consegue classificar os dígitos do MNIST, então por que usar outra rede? Porque entregar uma
imagem a uma MLP traz dois problemas.

#### Problema 1: a explosão de parâmetros

Pela regra da seção 2.4, a camada de entrada tem um neurônio por dado do elemento. Isso funciona para
imagens de 28×28 em escala de cinza, mas não para uma foto comum:

| Imagem | Neurônios de entrada | Neurônios na 1ª camada oculta | Pesos entre as duas |
|---|---|---|---|
| MNIST 28×28 cinza | 28 × 28 = 784 | 397 (regra da seção 2.4) | 784 × 397 ≈ **311 mil** |
| Foto 224×224 colorida (RGB) | 224 × 224 × 3 = 150.528 | 1.000 (valor de exemplo) | 150.528 × 1.000 ≈ **150 milhões** |

Uma camada convolucional com 32 filtros 3×3 nessa mesma foto usa 896 parâmetros: (3 × 3 × 3 + 1) × 32,
fórmula explicada na seção 3.2.

#### Problema 2: achatar a imagem destrói a vizinhança

Para entrar numa MLP, a imagem precisa ser esticada num vetor, operação chamada de *flatten*. Veja o que
acontece com uma imagem 3×3:

```
Imagem original            Vetor achatado (o que a MLP recebe)
┌─────────┐
│ A  B  C │                [ A  B  C  D  E  F  G  H  I ]
│ D  E  F │        →         ↑        ↑
│ G  H  I │                  A e D eram vizinhos na vertical,
└─────────┘                  mas ficaram a 3 posições de distância
```

Para a MLP, `A` e `D` são apenas as posições 1 e 4 do vetor, sem nenhuma relação especial entre elas. A
informação de que pixels próximos formam bordas, texturas e formas se perdeu. É isso que o material quer
dizer, na unidade 1, com "a MLP não leva em consideração a estrutura espacial dos dados".

#### As três ideias que resolvem isso

| Ideia | O que é | Consequência |
|---|---|---|
| **Campo receptivo local** | Cada neurônio olha só uma pequena janela (3×3, por exemplo), não a imagem inteira | Preserva a vizinhança e corta muito o número de conexões |
| **Compartilhamento de pesos** | O mesmo filtro percorre a imagem toda | Poucos parâmetros, e um detector de borda aprendido num canto funciona em qualquer outro lugar da imagem |
| **Hierarquia** | Camadas empilhadas combinam características simples em complexas | Bordas viram cantos, cantos viram partes, partes viram objetos |

### 3.2 O vocabulário da CNN: canal, kernel, filtro e mapa de características

Quatro palavras aparecem o tempo todo no estudo das CNNs e são fáceis de confundir. Elas se encaixam umas
nas outras:

```
   CANAL     uma grade 2D de números (uma "fatia" do volume)
   KERNEL    uma matriz de pesos que atua sobre UM canal
   FILTRO    um kernel por canal de entrada + 1 viés
   MAPA      a grade 2D que UM filtro produz na saída
```

Volume é a pilha de grades que entra numa camada ou sai dela, com altura × largura × canais. A relação entre filtro,
mapa e canal cabe em uma linha:

> 1 filtro → 1 mapa de características → 1 canal da saída.

![Canal, kernel, filtro e mapa de características](cnn_canal_filtro_kernel.png)

No painel 1 da figura, a foto tem um canal só, então cada filtro tem um kernel e produz um mapa. No painel
2, os três mapas viram três canais de entrada, e cada filtro passa a precisar de três kernels. O painel 3
percorre a rede do MNIST que a seção 3.10 monta passo a passo.

#### Canal: uma fatia 2D do volume

Um canal é uma "fatia" 2D de informação. Os canais de uma mesma imagem têm todos o mesmo tamanho e
descrevem as mesmas posições, mas cada um guarda um tipo de informação sobre elas.

**Imagem em escala de cinza (1 canal).** Cada pixel é um único número, a intensidade de luz: 0 é preto e
255 é branco (ou de 0 a 1, depois de normalizar). A imagem inteira é uma matriz 2D. É por isso que o MNIST
tem formato (*shape*) `28 × 28 × 1`: o 1 do final é o número de canais.

**Imagem colorida RGB (3 canais).** Cada pixel são três números: quanto há de vermelho, de verde e de azul
naquela posição. A imagem é formada por 3 grades empilhadas, do mesmo tamanho e alinhadas pixel a pixel:

```
     Canal R (vermelho)      Canal G (verde)       Canal B (azul)
   ┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
   │ 255   0   128   │     │  0   255   64   │     │  0    0   200   │
   │  ...            │     │  ...            │     │  ...            │
   └─────────────────┘     └─────────────────┘     └─────────────────┘

              empilhados em profundidade → altura × largura × 3 canais

   O pixel na posição (0,0) da imagem inteira é: (R=255, G=0, B=0) = vermelho puro
```

Pense em três folhas transparentes sobrepostas: todas do mesmo tamanho e com o mesmo desenho, cada uma
pintando uma cor.

#### Kernel e filtro: qual é a diferença

Muita gente usa os dois termos como sinônimos, mas eles não são a mesma coisa:

| Termo | O que é | Atua sobre |
|---|---|---|
| **Kernel** | a matriz 2D de pesos (3×3, por exemplo) | um único canal |
| **Filtro** | o conjunto completo: um kernel por canal de entrada, mais 1 viés | o volume inteiro |

Quando a entrada tem só 1 canal, o filtro tem um kernel só, e trocar os nomes não causa problema. A
diferença aparece quando a entrada tem profundidade:

```
1 FILTRO da camada (atuando sobre uma entrada RGB, 3 canais)

   Canal R           Canal G           Canal B
 ┌─────────┐       ┌─────────┐       ┌─────────┐
 │ kernel  │       │ kernel  │       │ kernel  │      ← cada kernel é 3×3,
 │  R (3×3)│   +   │  G (3×3)│   +   │  B (3×3)│        um por canal
 └─────────┘       └─────────┘       └─────────┘
      │                  │                  │
      └──────────────────┼──────────────────┘
                         │
                  SOMA dos 3 resultados + viés
                         │
                         ▼
             1 MAPA DE CARACTERÍSTICAS (saída deste filtro)
```

No Keras, `Conv2D(32, kernel_size=(3,3))` sobre uma imagem RGB cria 32 filtros, cada um com 3 kernels de
3×3. O `kernel_size` descreve só a dimensão espacial de cada kernel. O primeiro argumento (`filters`) diz
quantos filtros a camada tem e, portanto, quantos mapas ela gera.

#### A profundidade do filtro

Quando se diz "filtro 3×3", fica faltando a terceira dimensão: o filtro sempre atravessa toda a profundidade
da entrada.

| Entrada | "Filtro 3×3" na verdade é | Parâmetros de 1 filtro |
|---|---|---|
| Imagem cinza (1 canal) | 3 × 3 × **1** | 9 + 1 (viés) = 10 |
| Imagem RGB (3 canais) | 3 × 3 × **3** | 27 + 1 = 28 |
| Saída de uma conv com 32 filtros | 3 × 3 × **32** | 288 + 1 = 289 |

Daí sai a fórmula de parâmetros de uma camada convolucional, em que F é o lado do kernel:

```
params = (F × F × canais_entrada + 1) × nº_filtros
                                   ↑
                                 o viés
```

#### Mapa de características: a saída de um filtro

Cada filtro produz um mapa de características: uma grade 2D em que cada posição diz o quanto aquilo que o
filtro procura apareceu ali. Os mapas de todos os filtros, empilhados, formam o volume de saída, e cada mapa
vira um canal da entrada da camada seguinte.

```
   ENTRADA              32 FILTROS             SAÍDA
  28×28×1      →      cada um 3×3×1     →    26×26×32
  (1 canal)           (32 detectores          (32 mapas de
                       diferentes)             características)

  Um filtro pode detectar bordas verticais, outro bordas horizontais,
  outro manchas claras. É a rede que decide quais criar.
```

#### O que "canal" significa depois da primeira convolução

Depois de uma `Conv2D` com 32 filtros, a saída tem 32 canais, mas eles já não são cores. Cada um é um mapa
de características aprendido.

| Onde | O que "canal" significa ali | Quantos canais tem |
|---|---|---|
| Imagem cinza (entrada) | Intensidade de luz | 1 |
| Imagem RGB (entrada) | Componente de cor (R, G ou B) | 3 |
| Saída de uma `Conv2D` | Um mapa de característica aprendido (borda, textura, mancha...) | = nº de filtros da camada |

Ou seja, a partir da primeira camada convolucional, "canal" passa a significar uma característica aprendida,
guardada como grade 2D. A conta não muda por causa disso: a segunda camada trata esses 32 canais como a
primeira tratou os 3 canais RGB, e cada filtro dela tem 32 kernels, um por canal (seção 3.11).

#### A estrutura de dados (shape)

Em Python, com o Keras, uma imagem ou um volume é um array 3D no formato `(altura, largura, canais)`. No
trecho abaixo, as três variáveis guardam dados já carregados:

```python
imagem_cinza.shape    # (28, 28, 1)     - MNIST, 1 canal
imagem_colorida.shape # (224, 224, 3)   - foto RGB, 3 canais
saida_conv.shape      # (26, 26, 32)    - depois de Conv2D(32, ...), 32 canais
```

> O último número do shape, o de canais, determina quantos kernels cada filtro da próxima camada precisa
> ter. Se entram 32 canais, cada filtro carrega 32 kernels.

### 3.3 A operação de convolução, passo a passo

Comecemos pelo caso mais simples: uma entrada com um único canal, em que o filtro tem um kernel só. O kernel
é uma pequena matriz de pesos que desliza sobre a imagem. Em cada posição, multiplica-se elemento a elemento
e soma-se tudo.

#### Os ingredientes

Imagine uma imagem 5×5 com uma barra clara vertical no meio (1 é claro, 0 é escuro) e um filtro 3×3 que
detecta bordas verticais:

```
      IMAGEM (5×5)                    FILTRO (3×3)
   ┌───────────────┐              ┌────────────┐
   │ 0  1  1  1  0 │              │  1  0  -1  │
   │ 0  1  1  1  0 │              │  1  0  -1  │
   │ 0  1  1  1  0 │      *       │  1  0  -1  │
   │ 0  1  1  1  0 │              └────────────┘
   │ 0  1  1  1  0 │           (coluna esquerda menos
   └───────────────┘            coluna direita)
```

#### Posição 1: canto superior esquerdo

A janela 3×3 cobre as linhas 0–2 e colunas 0–2:

```
  Janela da imagem      Filtro           Produtos
  ┌─────────┐        ┌──────────┐
  │ 0  1  1 │        │ 1  0  -1 │      (0×1)+(1×0)+(1×-1) = -1
  │ 0  1  1 │   ⊙   │ 1  0  -1 │  →   (0×1)+(1×0)+(1×-1) = -1
  │ 0  1  1 │        │ 1  0  -1 │      (0×1)+(1×0)+(1×-1) = -1
  └─────────┘        └──────────┘                    SOMA = -3
```

#### Posição 2: 1 pixel à direita (colunas 1 a 3)

```
  ┌─────────┐        ┌──────────┐
  │ 1  1  1 │        │ 1  0  -1 │      (1×1)+(1×0)+(1×-1) = 0
  │ 1  1  1 │   ⊙   │ 1  0  -1 │  →   (1×1)+(1×0)+(1×-1) = 0
  │ 1  1  1 │        │ 1  0  -1 │      (1×1)+(1×0)+(1×-1) = 0
  └─────────┘        └──────────┘                    SOMA =  0
```

#### Posição 3: mais 1 pixel à direita (colunas 2 a 4)

```
  ┌─────────┐        ┌──────────┐
  │ 1  1  0 │        │ 1  0  -1 │      (1×1)+(1×0)+(0×-1) = 1
  │ 1  1  0 │   ⊙   │ 1  0  -1 │  →   (1×1)+(1×0)+(0×-1) = 1
  │ 1  1  0 │        │ 1  0  -1 │      (1×1)+(1×0)+(0×-1) = 1
  └─────────┘        └──────────┘                    SOMA =  3
```

Repetindo para todas as posições, porque a janela também desce, obtém-se o mapa de características
(*feature map*):

```
   MAPA DE CARACTERÍSTICAS (3×3)        Depois da ReLU (seção 2.5)
   ┌────────────┐                       ┌───────────┐
   │ -3   0   3 │                       │ 0   0   3 │
   │ -3   0   3 │       ReLU →          │ 0   0   3 │
   │ -3   0   3 │                       │ 0   0   3 │
   └────────────┘                       └───────────┘
      ↑   ↑   ↑
      │   │   └── borda DIREITA (claro→escuro): resposta +3
      │   └────── interior uniforme: resposta 0
      └────────── borda ESQUERDA (escuro→claro): resposta -3
```

O filtro respondeu onde havia transição de intensidade e ficou em zero na região uniforme. É isso que o
material chama de "extrair características relevantes, como bordas, texturas e formas". A ReLU zera as
respostas negativas, então sobram só as bordas em que o claro passa para o escuro.

> **O que a rede treina:** os números do filtro acima foram escolhidos à mão. Numa CNN real, eles são os
> pesos: começam aleatórios e são aprendidos pela backpropagation (seção 2.10). É a rede que descobre quais
> detectores precisa criar.

### 3.4 Como o mapa de características é gerado, do início ao fim

O exemplo acima mostrou 3 das 9 posições, e com um canal só. Faltam três peças: o deslizamento vertical, a
soma através dos canais e a repetição por filtro.

#### Peça 1: o deslizamento vertical

O filtro também desliza para baixo. Esta é a janela que cobre as linhas 1 a 3 e as colunas 0 a 2, uma linha
abaixo da posição 1:

```
Janela (linhas 1-3, colunas 0-2)     Kernel
0  1  1                              1   0  -1
0  1  1              ⊙               1   0  -1
0  1  1                              1   0  -1

Produtos: (0×1 + 1×0 + 1×-1) por linha = -1, repetido nas 3 linhas
SOMA = -1 + -1 + -1 = -3
```

O resultado é o mesmo −3 da posição 1, porque nesta imagem todas as linhas são iguais: a barra a atravessa de
cima a baixo. Por isso o mapa final tem as 3 linhas repetidas:

```
   MAPA COMPLETO (3×3): as 3 linhas saem iguais neste exemplo
   ┌────────────┐
   │ -3   0   3 │   ← linha 0 (janela nas linhas 0-2 da imagem)
   │ -3   0   3 │   ← linha 1 (janela nas linhas 1-3 da imagem), a que acabamos de calcular
   │ -3   0   3 │   ← linha 2 (janela nas linhas 2-4 da imagem)
   └────────────┘
```

> Numa imagem que também tivesse uma borda horizontal, as linhas do mapa seriam diferentes entre si. A
> repetição é desta imagem, não da operação.

#### Peça 2: a soma através dos canais

A seção 3.2 explicou essa soma em palavras. Aqui ela aparece com números, numa entrada de 2 canais de 3×3 (do
tamanho do kernel, para haver uma única posição de saída). Os valores foram escolhidos para o exemplo, e o
viés é 0,5:

```
Canal A                    Canal B                    Kernel_A          Kernel_B
1  0  1                    0  1  0                    1  1  1           0   1  0
0  1  0                    1  1  1                    0  0  0           1  -4  1
1  0  1                    0  1  0                   -1 -1 -1           0   1  0
```

Primeiro, a convolução dentro de cada canal, separadamente:

```
Canal A ⊙ Kernel_A:                    Canal B ⊙ Kernel_B:
linha0: 1×1 + 0×1 + 1×1  =  2          linha0: 0×0 + 1×1 + 0×0  =  1
linha1: 0×0 + 1×0 + 0×0  =  0          linha1: 1×1 + 1×-4 + 1×1 = -2
linha2: 1×-1 + 0×-1 + 1×-1 = -2        linha2: 0×0 + 1×1 + 0×0  =  1

soma_A = 2 + 0 - 2 = 0                 soma_B = 1 - 2 + 1 = 0
```

Depois, a soma dos dois canais com o viés, que dá um único valor de saída:

```
z = soma_A + soma_B + viés = 0 + 0 + 0,5 = 0,5
a = ReLU(0,5) = 0,5      ← este número é 1 pixel do mapa de características
```

É por isso que a tabela da seção 3.2 diz que um filtro 3×3 é, na verdade, 3×3×canais. Cada kernel convolui
com o seu canal, e os resultados são somados num valor só, em vez de gerar um valor por canal.

#### Peça 3: um mapa por filtro

Cada filtro repete as peças 1 e 2 sozinho, com os próprios pesos, sobre a mesma entrada. Nenhum vê o
resultado dos outros:

```
                              ┌── Filtro 1 (pesos próprios) → desliza pela entrada inteira → MAPA 1
                              │
   ENTRADA (28×28×1) ─────────┼── Filtro 2 (pesos próprios) → desliza pela entrada inteira → MAPA 2
                              │
                              ├── Filtro 3 (pesos próprios) → desliza pela entrada inteira → MAPA 3
                              │            ...
                              └── Filtro 32(pesos próprios) → desliza pela entrada inteira → MAPA 32

                                    empilhados  →  SAÍDA 26×26×32
```

É por isso que o número de filtros é igual ao número de canais da saída: cada filtro contribui com uma fatia
da profundidade.

#### A fórmula que une as três peças

```
mapa_k[p][q]  =  ativação(  viés_k  +  Σc Σi Σj  peso_k[c][i][j] × entrada[c][p+i][q+j]  )

  k     = índice do filtro           (peça 3: gera um mapa por filtro)
  c     = índice do canal de entrada (peça 2: soma através da profundidade)
  i, j  = posição dentro do kernel   (a janela que multiplica e soma)
  p, q  = posição no mapa de saída   (peça 1: onde a janela está parada ao deslizar)
```

#### A receita em pseudocódigo

```
para cada filtro k (1 até nº_de_filtros):                    ← gera 1 mapa por filtro (peça 3)
    para cada posição de saída (p, q):                        ← desliza em 2D (peça 1)
        soma = viés[k]
        para cada canal c da entrada:                         ← soma pela profundidade (peça 2)
            para cada posição do kernel (i, j):
                soma += peso[k][c][i][j] × entrada[c][p+i][q+j]
        mapa[k][p][q] = ativação(soma)
```

Esse laço, rodado para todos os filtros de uma camada, é a operação de convolução. O resultado é o volume de
mapas que segue para o pooling (seção 3.6) ou para a próxima camada convolucional.

### 3.5 Padding, stride e o cálculo das dimensões

No exemplo da seção 3.3 a imagem encolheu: entrou 5×5 e saiu 3×3. Dois parâmetros controlam isso.

#### Stride (passo)

É quantos pixels a janela pula a cada deslocamento.

```
Stride = 1 (padrão)              Stride = 2
┌──┬──┬──┬──┬──┐                 ┌──┬──┬──┬──┬──┐
│▓▓│▓▓│▓▓│  │  │  posição 1      │▓▓│▓▓│▓▓│  │  │  posição 1
└──┴──┴──┴──┴──┘                 └──┴──┴──┴──┴──┘
┌──┬──┬──┬──┬──┐                 ┌──┬──┬──┬──┬──┐
│  │▓▓│▓▓│▓▓│  │  posição 2      │  │  │▓▓│▓▓│▓▓│  posição 2
└──┴──┴──┴──┴──┘                 └──┴──┴──┴──┴──┘
  (sobreposição alta)              (pula, saída menor)
```

#### Padding (preenchimento)

É uma borda de zeros adicionada ao redor da imagem antes da convolução.

```
padding = 'valid' (P = 0)        padding = 'same' (P = 1 para filtro 3×3)
sem borda, a saída encolhe       borda de zeros: a saída fica do tamanho da entrada

                                 ┌──────────────────────┐
   ┌────────────────┐            │ 0  0  0  0  0  0  0  │
   │ 0  1  1  1  0  │            │ 0  0  1  1  1  0  0  │
   │ 0  1  1  1  0  │            │ 0  0  1  1  1  0  0  │
   │ 0  1  1  1  0  │            │ 0  0  1  1  1  0  0  │
   │ 0  1  1  1  0  │            │ 0  0  1  1  1  0  0  │
   │ 0  1  1  1  0  │            │ 0  0  1  1  1  0  0  │
   └────────────────┘            │ 0  0  0  0  0  0  0  │
                                 └──────────────────────┘
     5×5  →  saída 3×3             7×7  →  saída 5×5
```

O padding também evita que os pixels da borda pesem menos que os outros. Nessa imagem 5×5 sem padding, o
pixel do canto participa de 1 janela, e o do centro participa de 9.

#### A fórmula das dimensões

```
              (I − F + 2P)
    O  =  ⌊ ─────────────── ⌋  +  1
                    S

    O = tamanho da saída       F = tamanho do filtro      S = stride
    I = tamanho da entrada     P = padding
```

Conferindo com o exemplo da seção 3.3, em que I = 5, F = 3, P = 0 e S = 1: (5 − 3 + 0) ÷ 1 + 1 = 3.

### 3.6 Pooling na prática

O pooling diminui o mapa e mantém o que há de mais forte em cada região. O padrão do material é o MaxPooling
2×2, que pega o maior valor de cada bloco de 2×2 e anda de 2 em 2 (stride 2).

```
   MAPA DE CARACTERÍSTICAS (4×4)          APÓS MaxPooling 2×2 (2×2)
   ┌───────┬───────┐
   │ 1   3 │ 2   4 │                        ┌─────┬─────┐
   │ 5   2 │ 1   0 │                        │  5  │  4  │
   ├───────┼───────┤          →             ├─────┼─────┤
   │ 0   1 │ 8   3 │                        │  6  │  8  │
   │ 2   6 │ 4   7 │                        └─────┴─────┘
   └───────┴───────┘
    max=5   max=4                    ↑ 16 valores viraram 4 (75% de redução)
    max=6   max=8
```

São três os ganhos:

1. **Menos parâmetros** nas camadas densas seguintes, o que deixa a rede mais leve e menos propensa ao
   overfitting.
2. **Tolerância a pequenos deslocamentos.** Se a borda se mover 1 pixel dentro do mesmo bloco, o máximo
   continua igual, e a rede ainda reconhece o objeto.
3. **Campo receptivo maior.** Depois do pooling, cada posição representa uma região maior da imagem
   original, e as camadas seguintes conseguem detectar padrões maiores.

> O MaxPooling guarda a evidência mais forte de que a característica existe ali, e é o padrão em
> classificação. O AveragePooling tira a média do bloco, o que suaviza o mapa.

#### Kernel e janela de pooling têm tamanhos independentes

Dá para usar pooling 2×2 com kernel 3×3, e essa é a combinação mais comum (é a do exemplo da seção 3.10). Os
dois tamanhos não precisam combinar, porque são operações em sequência, sobre dados diferentes:

```
ENTRADA               CONVOLUÇÃO              POOLING
(imagem)              (kernel 3×3)            (janela 2×2)

┌──────────┐          ┌──────────────┐        ┌───────────────┐
│ 28×28×1  │   ──▶    │ mapa 26×26   │  ──▶   │ mapa 13×13    │
└──────────┘          │ (extrai      │        │ (reduz o mapa,│
                      │  bordas e    │        │  não a imagem │
                      │  texturas)   │        │  original)    │
                      └──────────────┘        └───────────────┘
```

- O kernel define quanto da entrada cada neurônio enxerga para extrair uma característica.
- A janela de pooling define quanto o resultado já extraído vai encolher.

O único cuidado é com a sobra. Quando o mapa não é divisível pela janela (13×13 com pooling 2×2, por
exemplo), o Keras descarta a última linha e a última coluna (`⌊13/2⌋ = 6`) ou, com `padding='same'`, arredonda
para cima (7).

### 3.7 Flatten e camadas densas

Depois das convoluções e dos poolings, sobra um volume 3D de mapas de características. As camadas densas só
aceitam vetores 1D, e o flatten faz essa conversão.

```
   VOLUME 5×5×64                    VETOR 1D
   (64 mapas de 5×5)        →       [ 1600 valores ]

   5 × 5 × 64 = 1600
```

> **Se na seção 3.1 o flatten destruía a informação, por que aqui ele serve?** Porque agora ele achata
> características já extraídas, e não pixels. As camadas convolucionais já fizeram o trabalho espacial, e o
> que chega ao flatten são respostas do tipo "há uma curva nesta região". Perder a geometria nesse ponto
> custa pouco.

A camada totalmente conectada (densa) combina as características e produz a saída:

- Na classificação, a última camada tem um neurônio por classe e ativação softmax.
- Na regressão, tem 1 neurônio, ou um por valor a prever.

### 3.8 As camadas de uma CNN, juntas

O diagrama mostra o caminho de uma imagem do MNIST até a classe prevista. Leia da esquerda para a direita:
convolução e pooling se repetem, o flatten transforma o volume em vetor e as camadas densas decidem a classe.

```mermaid
flowchart LR
    A["Imagem<br/>28×28×1"] --> B["Conv 3×3<br/>32 filtros<br/>ReLU"]
    B --> C["MaxPool<br/>2×2"]
    C --> D["Conv 3×3<br/>64 filtros<br/>ReLU"]
    D --> E["MaxPool<br/>2×2"]
    E --> F["Flatten"]
    F --> G["Densa 128<br/>ReLU"]
    G --> H["Densa 10<br/>Softmax"]
    H --> I["Classe<br/>prevista"]
```

| Camada | Função | Tem pesos treináveis? |
|---|---|---|
| **Convolução** | Extrai características (bordas, texturas, formas) com filtros que deslizam | Sim, os filtros |
| **Pooling** | Reduz o mapa e dá tolerância a deslocamentos | Não, só escolhe o máximo |
| **Flatten** | Converte o volume 3D em vetor 1D | Não, só reorganiza |
| **Densa** | Combina as características e decide a saída | Sim |

- O número de camadas convolucionais depende da complexidade. Problemas simples se resolvem com uma; os
  complexos pedem várias, empilhadas.
- As funções de ativação (ReLU, sigmoid, tanh) introduzem a não linearidade. Sem elas, empilhar camadas não
  adiantaria, porque uma sequência de operações lineares equivale a uma única operação linear.

O treinamento segue o ciclo da seção 2.10: a rede compara a saída com o rótulo, calcula a perda e ajusta os
pesos com a backpropagation e o otimizador.

### 3.9 Como os pesos do filtro são ajustados

O ciclo é o da seção 2.10, com uma particularidade: como o mesmo kernel passa por várias posições da imagem
(o compartilhamento de pesos, ou *weight sharing*), o gradiente de cada peso soma a contribuição de todas
elas.

#### Exemplo concreto: kernel 3×3 sobre uma entrada 4×4

Com stride 1 e sem padding, o mapa de saída é `(4−3)/1+1 = 2`, ou seja, 2×2. São 4 posições de saída, e o
mesmo kernel (9 pesos, de `w11` a `w33`) serve às 4:

```
     Entrada 4×4            Kernel 3×3 (os pesos)        Saída 2×2 (4 posições)
  ┌───┬───┬───┬───┐        ┌─────┬─────┬─────┐
  │x11│x12│x13│x14│        │ w11 │ w12 │ w13 │
  ├───┼───┼───┼───┤        ├─────┼─────┼─────┤          ┌─────┬─────┐
  │x21│x22│x23│x24│        │ w21 │ w22 │ w23 │          │ z11 │ z12 │
  ├───┼───┼───┼───┤   ⊙    ├─────┼─────┼─────┤    →     ├─────┼─────┤
  │x31│x32│x33│x34│        │ w31 │ w32 │ w33 │          │ z21 │ z22 │
  ├───┼───┼───┼───┤        └─────┴─────┴─────┘          └─────┴─────┘
  │x41│x42│x43│x44│           + viés b
  └───┴───┴───┴───┘
                         Estes 9 pesos + 1 viés são
                         tudo o que o filtro aprende,
                         e servem às 4 posições
```

As quatro janelas que o kernel percorre:

```
  z11: linhas 1-3, colunas 1-3      z12: linhas 1-3, colunas 2-4
  z21: linhas 2-4, colunas 1-3      z22: linhas 2-4, colunas 2-4
```

O peso `w11`, do canto superior esquerdo do kernel, participa de 4 multiplicações, uma em cada janela:

```
z11 usa w11 × x11        z12 usa w11 × x12
z21 usa w11 × x21        z22 usa w11 × x22
```

Na backpropagation, o gradiente de `w11` é a soma das 4 contribuições:

```
∂L/∂w11 = (∂L/∂z11 × x11) + (∂L/∂z12 × x12) + (∂L/∂z21 × x21) + (∂L/∂z22 × x22)
              ↑
      quanto o erro em cada posição de saída indica que w11 deveria mudar
```

Para qualquer peso `w_ij` do kernel e para o viés `b`, com os índices começando em 1:

```
∂L/∂w_ij = Σ (sobre todas as posições p,q de saída)  [ ∂L/∂z_pq × x_(p+i−1, q+j−1) ]
∂L/∂b    = Σ (sobre todas as posições p,q de saída)    ∂L/∂z_pq
```

O otimizador (seção 3.16) faz a atualização de sempre:

```
w_ij_novo = w_ij_antigo − taxa_de_aprendizado × ∂L/∂w_ij
```

#### Por que isso importa

- Os mesmos 9 pesos e 1 viés aprendem com todas as posições da imagem. É como se o filtro treinasse com muito
  mais exemplos do que um neurônio de MLP, já que a pergunta "há uma borda aqui?" se repete pela imagem toda.
- É daí que vem a economia de parâmetros das seções 3.1 e 3.10: a rede aprende um kernel, e não um peso para
  cada posição da imagem.

### 3.10 Arquitetura completa comentada: MNIST do início ao fim

A tabela acompanha cada dimensão e cada contagem de parâmetros, com as fórmulas das seções 3.5 (dimensões) e
3.2 (parâmetros). Nas camadas densas, os parâmetros são entradas × neurônios + 1 viés por neurônio:

```
CAMADA                      SAÍDA          CÁLCULO DA DIMENSÃO        PARÂMETROS
─────────────────────────────────────────────────────────────────────────────────
Entrada                     28×28×1        —                                   0
Conv2D(32, 3×3) + ReLU      26×26×32       (28−3)/1 + 1 = 26          (3·3·1+1)·32 =      320
MaxPooling2D(2×2)           13×13×32       26 / 2 = 13                                     0
Conv2D(64, 3×3) + ReLU      11×11×64       (13−3)/1 + 1 = 11          (3·3·32+1)·64 =  18.496
MaxPooling2D(2×2)            5×5×64        ⌊11 / 2⌋ = 5                                    0
Flatten                     1600           5 · 5 · 64 = 1600                              0
Dense(128) + ReLU           128            —                          1600·128 + 128 = 204.928
Dense(10) + Softmax         10             = nº de classes            128·10 + 10 =     1.290
─────────────────────────────────────────────────────────────────────────────────
                                                              TOTAL = 225.034 parâmetros
```

Fonte: cálculo próprio, conferido montando a mesma rede no Keras, que conta os mesmos 225.034 parâmetros.

#### Três lições dessa tabela

1. **A parte convolucional é pequena.** As duas camadas Conv somam 320 + 18.496 = 18.816 parâmetros, 8,4% do
   total. A Dense(128) sozinha tem 204.928, ou 91,1%.
2. **A imagem encolhe enquanto a profundidade cresce:** 28×28×1, 26×26×32, 13×13×32, 11×11×64, 5×5×64. A rede
   perde resolução espacial e ganha variedade de características.
3. **A CNN usa menos parâmetros que a MLP da unidade 2.** A rede 784, 397, 10 tem (784 + 1) × 397 + (397 + 1) ×
   10 = 315.625 parâmetros. Mesmo menor, a CNN costuma acertar mais no MNIST, porque respeita a estrutura
   espacial.

### 3.11 A segunda convolução por dentro: 64 filtros sobre 32 mapas

Na tabela acima, a segunda convolução recebe um volume de 13×13×32 e tem 64 filtros. É comum imaginar que cada
filtro escolhe um dos 32 mapas, ou que os mapas são somados antes. Nenhuma das duas coisas acontece: os mapas
ficam empilhados, e cada filtro enxerga todos ao mesmo tempo.

#### Passo 1: a saída da primeira camada é um volume só

Depois de `Conv2D(32, ...)` e do MaxPooling, você tem um único volume de shape `13×13×32`, do mesmo jeito que
uma imagem RGB é um volume de `altura×largura×3`. Os 32 mapas ficam empilhados, cada um com a sua identidade:

```
VOLUME DE SAÍDA DA 1ª CONVOLUÇÃO + POOLING (13×13×32)

   mapa 1 (detecta bordas verticais)      ┐
   mapa 2 (detecta bordas horizontais)    │
   mapa 3 (detecta manchas claras)        │  32 "fatias" 13×13,
   mapa 4 (detecta textura X)             │  empilhadas em profundidade,
   ...                                    │  cada uma ainda distinta
   mapa 32 (detecta padrão Y)             ┘

   Shape: (13, 13, 32)  ←  mesma estrutura de uma imagem RGB (altura, largura, canais)
```

Até aqui nada foi somado. Os 32 mapas são 32 informações separadas que compartilham a mesma grade 13×13.

#### Passo 2: cada filtro lê os 32 mapas ao mesmo tempo

Para enxergar o volume inteiro, cada um dos 64 filtros precisa ter profundidade 32. Ele é um volume de
`3×3×32`: 32 kernels, um por mapa de entrada, mais 1 viés. É o mecanismo da peça 2 da seção 3.4, com 32 canais
no lugar de 2.

```
1 FILTRO da 2ª convolução (produz 1 dos 64 mapas de saída)

  kernel p/ mapa 1     kernel p/ mapa 2     kernel p/ mapa 3            kernel p/ mapa 32
  ┌─────────┐          ┌─────────┐          ┌─────────┐        ...     ┌─────────┐
  │  3×3    │          │  3×3    │          │  3×3    │                │  3×3    │
  └─────────┘          └─────────┘          └─────────┘                └─────────┘
       │                    │                    │                          │
       ▼                    ▼                    ▼                          ▼
  convolui com          convolui com         convolui com               convolui com
  o mapa 1              o mapa 2             o mapa 3                   o mapa 32
       │                    │                    │                          │
       └────────────────────┴─────────┬──────────┴──────────────────────────┘
                                       ▼
                        SOMA os 32 resultados + viés
                                       │
                                       ▼
                    1 valor de saída → 1 pixel do NOVO mapa de características
```

Isso se repete em cada uma das 11×11 posições em que a janela 3×3 cabe no volume de 13×13, e o filtro gera um
mapa de saída de 11×11. A fórmula é a da seção 3.4, com 32 canais:

```
mapa_k[p][q]  =  ativação(  viés_k  +  Σ(c=1 até 32) Σi Σj  peso_k[c][i][j] × entrada[c][p+i][q+j]  )
```

#### Passo 3: os 64 filtros trabalham em paralelo

Cada um dos 64 filtros tem o seu conjunto de 32 kernels e viés, independente dos outros 63. O filtro 1 pode
combinar "bordas verticais" com "bordas horizontais" para detectar cantos, e o filtro 2 pode combinar outros
mapas para detectar curvas. É a hierarquia de características da seção 3.12.

```
VOLUME DE ENTRADA (13×13×32)
        │
        ├── Filtro 1 (32 kernels + viés, todos próprios) → combina os 32 mapas → MAPA 1 (11×11)
        ├── Filtro 2 (32 kernels + viés, todos próprios) → combina os 32 mapas → MAPA 2 (11×11)
        ├── Filtro 3 (32 kernels + viés, todos próprios) → combina os 32 mapas → MAPA 3 (11×11)
        │              ...
        └── Filtro 64(32 kernels + viés, todos próprios) → combina os 32 mapas → MAPA 64(11×11)

                              empilhados  →  SAÍDA (11×11×64)
```

#### Conferindo com a tabela da seção 3.10

```
Parâmetros de 1 filtro  = 3 × 3 × 32 canais de entrada + 1 viés = 289
Parâmetros da camada    = 289 × 64 filtros = 18.496, o mesmo valor da tabela
```

Se cada filtro visse só 1 mapa de entrada, seriam (9 + 1) × 64 = 640 parâmetros, quase 29 vezes menos.

#### Duas dúvidas comuns

| Pergunta | Resposta |
|---|---|
| Os 32 mapas são sobrepostos? | São empilhados num volume de 13×13×32, mas continuam separados |
| Como cada um dos 64 filtros usa os 32 mapas? | Em cada posição, pega um pedaço 3×3 de cada mapa, multiplica pelo kernel correspondente e soma os 32 × 9 = 288 produtos com o viés, num único valor de saída |

### 3.12 Hierarquia de características: o que cada camada aprende

O material fala em "características hierárquicas" sem detalhar. A ideia é que cada camada combina o que a
anterior encontrou:

| Camada | Do que ela parte | O que ela passa a detectar |
|---|---|---|
| 1 | pixels | bordas e mudanças graduais de tom |
| 2 | mapas de bordas | cantos, curvas e texturas |
| 3 | mapas de cantos e curvas | partes de objetos, como um olho ou uma roda |
| 4 em diante | mapas de partes | objetos inteiros, como um rosto ou um carro |

Isso acontece porque cada camada só enxerga a saída da anterior. A primeira vê pixels e só consegue detectar
transições simples. A segunda vê mapas de bordas e, juntando uma borda vertical com uma horizontal, encontra um
canto. Numa rede real a separação não é tão limpa quanto na tabela, mas a progressão é essa.

> É por isso que se aumenta o número de filtros nas camadas profundas (seção 3.13). Existem poucas formas de
> borda, mas muitas combinações de partes de objeto.

### 3.13 Quantidade de neurônios e filtros

**Camadas convolucionais.** O material sugere começar com 32 ou 64 filtros e aumentar aos poucos nas camadas
mais profundas. Problemas simples pedem menos filtros, e os complexos, mais. Uma progressão típica é 32, 64,
128, 256, dobrando depois de cada pooling: a profundidade compensa parte da resolução espacial que se perdeu.

**Camadas densas.** O número de neurônios depende da complexidade do problema e do tamanho do vetor que chega
da camada anterior. É comum haver uma camada densa intermediária entre as convolucionais e a saída.

> **Atenção:** neurônios em excesso aumentam os parâmetros e levam ao overfitting. O material sugere a validação
> cruzada (seção 2.11) para calibrar esse número. Como a camada densa concentra a maior parte dos parâmetros
> (seção 3.10), é nela que o dropout costuma ajudar mais.

### 3.14 Funções de ativação

São as mesmas da MLP (seção 2.5): ReLU, sigmoid, tangente hiperbólica e softmax, esta última na saída.

### 3.15 Funções de perda (lista ampliada da CNN)

| Função | Uso |
|---|---|
| **Categorical crossentropy** | Classificação multiclasse em que cada dado é de uma classe só. É a entropia cruzada da seção 2.6 |
| **Binary crossentropy** | Classificação binária. É a entropia cruzada binária da seção 2.6 |
| **MSE** (*Mean Squared Error*) | Regressão; sensível a desvios grandes (erro elevado ao quadrado) |
| **MAE** (*Mean Absolute Error*) | Regressão; menos sensível a desvios grandes (valores absolutos) |
| **Categorical hinge** | Multiclasse; só dá perda zero quando a classe certa vence as outras com folga de 1. Adapta a *hinge*, usada em classificação binária |
| **Logcosh** | Regressão; é o logaritmo do cosseno hiperbólico do erro. Parecida com o MSE nos erros pequenos e com o MAE nos grandes, e por isso menos sensível a *outliers* (valores muito fora do padrão) |

### 3.16 Otimizadores (lista ampliada da CNN)

| Otimizador | Característica |
|---|---|
| **Adam** | Combina a taxa adaptativa do RMSprop com o *momentum* (média móvel dos gradientes). É muito usado em CNNs, por ser eficiente e convergir rápido |
| **SGD** | O mais simples; taxa de aprendizado fixa; costuma convergir mais devagar que o Adam |
| **RMSprop** | Variação do SGD com taxa adaptativa, calculada pela média móvel dos quadrados dos gradientes |
| **Adadelta** | Extensão do Adagrad, parecida com o RMSprop; na versão original não exige taxa de aprendizado inicial |
| **Adagrad** | Taxa maior para os pesos que recebem gradiente poucas vezes, menor para os que recebem sempre; como ela só diminui, treinos longos podem travar |
| **Adamax** | Variante do Adam que divide o passo pelo maior gradiente recente (norma infinita), e não pela média dos quadrados (norma L2); útil quando a escala dos gradientes varia muito |
| **Nadam** | Adam com o gradiente acelerado de Nesterov, que mede o gradiente um passo à frente; bom com gradientes esparsos, em que quase todos os valores são zero |

### 3.17 Métricas de desempenho

| Métrica | Quando usar |
|---|---|
| **Accuracy (acurácia)** | Classificação: proporção de previsões corretas |
| **MSE** | Regressão: média dos quadrados das diferenças. Quanto menor, melhor |
| **MAE** | Regressão: média das diferenças absolutas, na mesma unidade do valor previsto. Quanto menor, melhor |

### 3.18 Épocas e tamanho do lote (*batch size*)

| Conceito | Definição | O que se ganha e o que se perde |
|---|---|---|
| **Época** | Uma passagem completa de todo o conjunto de treinamento pela rede | Com mais épocas, a rede aprende padrões mais complexos, mas pode cair em overfitting |
| **Tamanho do lote** (*batch size*) | Quantidade de amostras processadas em paralelo antes de atualizar os pesos | Maior: acelera o treino, mas exige mais memória. Menor: atualiza mais vezes e ajuda a escapar de mínimos locais, mas deixa o treino mais lento |

---

## Unidade 4: Comparativo de desempenho entre MLP e CNN

### 4.1 O experimento

A base é o MNIST, com imagens de dígitos de 0 a 9, e a tarefa é classificação. O objetivo é alterar em Python os
parâmetros ajustáveis (função de ativação, função de perda, número de camadas, número de neurônios, otimizador) e
observar o efeito no desempenho.

### 4.2 Recapitulação das arquiteturas

| | MLP | CNN |
|---|---|---|
| Tipo | Densamente conectada: cada neurônio se liga a todos os da camada seguinte | Convolucional: cada neurônio vê só um trecho da camada anterior |
| Como extrai características | Não extrai: recebe os pixels como estão | A convolução extrai as características e o pooling reduz a dimensionalidade |
| Adequada para | Classificação simples | Classificação de imagens |

### 4.3 Pré-processamento (MNIST)

1. **Redimensionamento** das imagens para um tamanho-padrão.
2. **Normalização dos valores de pixel**, em geral dividindo por 255 para que fiquem entre 0 e 1, o que
   facilita o treinamento.

### 4.4 Checklists de configuração

**MLP:**
- [ ] Quantidade de neurônios das camadas
- [ ] Funções de ativação (usar não lineares para aprender relações complexas)
- [ ] Função de perda
- [ ] Otimizador
- [ ] Métrica de desempenho
- [ ] Percentual do conjunto de teste
- [ ] Número de épocas e de amostras

**CNN:**
- [ ] Percentual de dados para treinamento
- [ ] Funções de ativação
- [ ] Estrutura da rede
  - [ ] Tamanho das matrizes de convolução
  - [ ] Número de neurônios das camadas
- [ ] Otimizador
- [ ] Função de perda
- [ ] Métrica de desempenho
- [ ] Número de épocas e de amostras

### 4.5 Conclusões da unidade

- **MLP:** é preciso definir bem o número de camadas ocultas, o número de neurônios, a taxa de aprendizado e o
  otimizador. Uma escolha ruim leva ao overfitting e à perda de generalização.
- **CNN:** contam o tamanho e o número de filtros, o stride, a função de ativação e a configuração do pooling. Um
  ajuste ruim perde informação relevante ou extrai mal as características.
- **Nas duas:** o ajuste é uma experimentação sistemática. O material sugere a validação cruzada (seção 2.11) e a
  otimização bayesiana, que usa os resultados dos testes anteriores para escolher a próxima combinação a testar.

---

## Unidade 5: Rede Neural Competitiva (RNC)

### 5.1 Definição

A RNC também é conhecida como mapa auto-organizável (SOM, de *Self-Organizing Map*) ou rede de Kohonen. Ela se
baseia na competição entre neurônios e serve para agrupamento, classificação e reconhecimento de padrões.

### 5.2 Princípios básicos

| Princípio | Explicação |
|---|---|
| **Competição** | Os neurônios competem para se tornar o mais ativado em resposta a um estímulo |
| **Aprendizado não supervisionado** | Não requer dados rotulados: aprende com os padrões dos próprios dados |
| **Auto-organização** | Identifica e mapeia relações nos dados, criando uma representação compacta e ordenada |
| **Vizinhança topológica** | Os neurônios ficam numa grade (ex.: bidimensional); vizinhos tendem a ativar juntos |
| **Ajuste dos pesos sinápticos** | Neurônios vizinhos passam a responder de forma parecida a padrões parecidos (competição cooperativa) |
| **Mapeamento de entradas para neurônios** | Vence o neurônio cujo vetor de pesos está mais próximo do padrão de entrada (seção 5.2.1) |
| **Generalização** | Depois de treinada, reconhece padrões semelhantes aos vistos no treino |

### 5.2.1 Mapeamento de entradas para neurônios, em detalhe

O material resume o mapeamento assim:

> "Cada neurônio na camada competitiva possui um vetor de pesos sinápticos que define sua sensibilidade a
> diferentes características do padrão de entrada. Durante a ativação, o neurônio com pesos mais próximos ao
> padrão de entrada é escolhido."

Quase tudo o que a RNC faz sai dessas duas frases. Os itens abaixo explicam cada parte, sempre com o mesmo
exemplo: agrupar veículos.

#### 1. O vetor de pesos mora no mesmo espaço dos dados

O vetor de pesos de um neurônio competitivo tem o mesmo tamanho da entrada. Se cada veículo é descrito por 2
atributos (cilindrada e eficiência, como nas unidades 7 e 8), cada neurônio tem 2 pesos. Esses 2 números podem
ser desenhados no mesmo gráfico dos veículos, porque o neurônio também é um ponto no espaço dos dados. É isso
que o material quer dizer quando afirma que o vetor de pesos "define sua posição no espaço de entrada".

O peso, portanto, não se lê como na MLP:

| | Peso na MLP | Peso na RNC |
|---|---|---|
| O que o número significa | quanto aquela entrada importa para o neurônio | a coordenada do neurônio naquele atributo |
| Pode ser comparado com o dado? | não, tem outro significado | sim, está na mesma escala do dado |

Os exemplos desta unidade usam três neurônios, os mesmos da figura da seção 5.3. Os valores foram escolhidos para
o exemplo, com os atributos normalizados entre 0 e 1:

| Neurônio | Pesos (cilindrada ; eficiência) | Perfil que ele representa |
|---|---|---|
| A | (0,2 ; 0,9) | motor pequeno, muito eficiente |
| B | (0,6 ; 0,5) | motor médio, eficiência média |
| C | (0,5 ; 0,1) | motor médio, pouco eficiente |

#### 2. "Sensibilidade": cada neurônio responde a uma região do espaço

Quando um veículo **x** chega, calcula-se a distância dele até o vetor de pesos de cada neurônio, e vence o mais
próximo:

```
d_j = ‖x − w_j‖ = √[(x₁ − w_j1)² + (x₂ − w_j2)²]        vencedor = neurônio com o menor d_j
```

A tabela aplica essa fórmula a quatro veículos de exemplo e aos três neurônios acima:

| Veículo x | d até A | d até B | d até C | Vence |
|---|---|---|---|---|
| (0,80 ; 0,30) | 0,849 | **0,283** | 0,361 | B |
| (0,25 ; 0,85) | **0,071** | 0,495 | 0,791 | A |
| (0,45 ; 0,15) | 0,791 | 0,381 | **0,071** | C |
| (0,55 ; 0,55) | 0,495 | **0,071** | 0,453 | B |

Dois pontos dessa tabela:

- **Cada neurônio cobre uma região.** Os veículos em que A vence formam a região de A, e o mesmo vale para B e C.
  O espaço inteiro fica dividido assim. A fronteira entre duas regiões é a mediatriz do segmento que liga os dois
  vetores de pesos, isto é, a reta que cruza esse segmento no meio, em ângulo reto. Essa divisão se chama diagrama
  de Voronoi. A "sensibilidade" do material é isso: um neurônio é sensível aos padrões que caem na região dele.
- **Sempre existe um vencedor, mesmo que ninguém esteja perto.** O veículo (0,80 ; 0,30) está a 0,283 de B, quatro
  vezes a distância entre os outros três e os seus vencedores (0,071), e é atribuído a B do mesmo jeito. O valor
  da menor distância também é informação: se for grande, o dado é atípico para o mapa, o que permite usar a RNC
  para detectar anomalias.

#### 3. Distância euclidiana ou similaridade do cosseno

A RNC aceita duas medidas de similaridade, e elas medem coisas diferentes:

| Medida | Fórmula | O que compara | Quem vence |
|---|---|---|---|
| **Distância euclidiana** | ‖x − w‖ = √[ Σ (xᵢ − wᵢ)² ] | a posição da ponta do vetor: módulo e direção | o menor valor |
| **Similaridade do cosseno** | (x · w) / (‖x‖ · ‖w‖) | só a direção, ou seja, a proporção entre os atributos | o maior valor (1 = mesma direção) |

![Distância euclidiana × similaridade do cosseno](similaridade_cosseno_euclidiana.png)

A figura mostra um caso em que a escolha da medida muda o vencedor. O dado x = (0,2 ; 0,4) é apresentado a dois
neurônios. Eles se chamam B e C, mas os pesos de B são outros, escolhidos para este caso:

| Neurônio | Pesos w | Distância até x | Cosseno com x |
|---|---|---|---|
| **B** | (0,4 ; 0,8) | 0,447 | **1,000** (vence no cosseno) |
| **C** | (0,5 ; 0,1) | **0,424** (vence na euclidiana) | 0,614 |

O motivo é que w_B é x multiplicado por 2. Os dois estão na mesma reta que passa pela origem, com ângulo de 0°
entre eles e cosseno 1: para essa medida, são o mesmo padrão. A euclidiana enxerga outra coisa, porque o módulo
dobrou e as pontas ficaram a 0,447 uma da outra. Já w_C forma um ângulo de 52,1° com x, mas a ponta dele caiu um
pouco mais perto, a 0,424.

**Normalizar o módulo faz as duas medidas concordarem.** Dividindo cada vetor pelo próprio módulo, todos passam a
ter comprimento 1, e vale a relação `d² = 2 · (1 − cos θ)`: quanto maior o cosseno, menor a distância. No
exemplo, x̂ e ŵ_B viram o mesmo ponto (d = 0), e a distância de x̂ até ŵ_C fica em √(2 · (1 − 0,614)) = 0,879. Por
isso, quando a RNC usa o cosseno, os pesos costumam ser renormalizados depois de cada atualização.

Para veículos, a euclidiana faz mais sentido: um carro com o dobro da cilindrada e o dobro da eficiência é outro
carro, e não o mesmo em escala maior. O cosseno serve quando a proporção importa mais que o valor absoluto, como
na contagem de palavras em textos de tamanhos diferentes.

#### 4. A escala dos atributos decide quem é sensível a quê

Como o vencedor é decidido por distância, um atributo com números grandes domina a decisão, seja ele relevante ou
não. Veja dois carros descritos por cilindrada em litros e CO₂ em g/km (valores de exemplo):

| | Carro 1 | Carro 2 | Diferença |
|---|---|---|---|
| Cilindrada (L) | 1,6 | 3,6 | 2,0 |
| CO₂ (g/km) | 150 | 160 | 10 |
| **Distância sem normalizar** | | | √(2,0² + 10²) = **10,20** |

Os motores são muito diferentes, um com mais que o dobro do outro, mas a distância de 10,20 vem quase toda dos 10
g/km de CO₂. A cilindrada praticamente não participa da competição.

Agora a mesma conta com os atributos normalizados entre 0 e 1, supondo faixas de 1 a 6 L para a cilindrada e de
100 a 400 g/km para o CO₂:

| | Diferença normalizada |
|---|---|
| Cilindrada | 2,0 ÷ (6 − 1) = 0,400 |
| CO₂ | 10 ÷ (400 − 100) = 0,033 |
| **Distância normalizada** | √(0,400² + 0,033²) = **0,401** |

Dessa vez é a cilindrada que pesa. Sem normalizar, quem define a "sensibilidade" dos neurônios é a unidade de
medida, e não os dados. A seção 5.5 trata dessa preparação.

#### 5. Especialização: o vetor de pesos vira o retrato do grupo

A regra de atualização aproxima o vencedor (e os vizinhos, com força menor) do dado:

```
w ← w + η · h · (x − w)        η = taxa de aprendizado     h = força da vizinhança (1 no vencedor)
```

Cada vez que vence, o neurônio anda uma fração do caminho até aquele dado. Depois de muitas passadas, ele se
acomoda muito perto da média dos dados que vence. Um exemplo com um neurônio que começa em (0,6 ; 0,5) e vence
sempre estes três veículos:

| Veículo | Cilindrada | Eficiência |
|---|---|---|
| 1 | 0,78 | 0,32 |
| 2 | 0,84 | 0,26 |
| 3 | 0,81 | 0,28 |
| **Média** | **0,810** | **0,287** |

Com η = 0,1, depois de 30 passadas pelos três veículos os pesos chegam a **(0,811 ; 0,285)**, praticamente a
média. A seção 5.4.1 mostra os primeiros passos dessa conta.

É o que o material chama de "codificação do grupo de dados que ele representa". O vetor de pesos de um neurônio
treinado equivale a um veículo típico do grupo. Desfazendo a normalização, dá para ler o perfil diretamente, como
"motores grandes e pouco eficientes". Os pesos de uma MLP não permitem essa leitura.

#### 6. Vizinhança: quem é vizinho na grade vira vizinho nos dados

Os vizinhos do vencedor também são puxados na direção do dado, então neurônios próximos na grade terminam o treino
com pesos parecidos. O resultado é um mapa que preserva a topologia: veículos parecidos caem em neurônios
próximos, e andar pela grade equivale a andar aos poucos pelo espaço dos dados. É por isso que neurônios vizinhos
passam a responder "de maneira semelhante a padrões de entrada semelhantes", nas palavras do material. Na figura
da seção 5.3, é o caso do neurônio C, que é vizinho de B na grade e também se move na direção de x.

#### 7. Armadilhas do mapeamento

| Problema | O que acontece | Como evitar |
|---|---|---|
| **Neurônio morto** | Um neurônio inicializado longe de todos os dados nunca vence, então nunca aprende e fica inútil | Inicializar os pesos dentro da faixa dos dados; usar vizinhança larga no início do treino; usar a variante com consciência, que penaliza quem vence demais (DeSieno, 1988) |
| **Poucos neurônios** | Cada região fica grande e grupos diferentes acabam no mesmo neurônio | Aumentar a grade |
| **Neurônios demais** | Cada neurônio cobre poucos dados e o mapa fragmenta grupos que deveriam estar juntos | Reduzir a grade e avaliar a coesão dos grupos (seção 5.6) |
| **Atributos em escalas diferentes** | Um atributo domina a distância (item 4) | Normalizar antes de treinar |

> **Ligação com as unidades 7 e 8:** cada combinação treinada (cilindrada e eficiência, cilindrada e CO₂,
> eficiência e CO₂) tem 2 colunas, e é por isso que `combinacao.shape[1]` dá 2 no código da seção 8.1. Os três
> treinamentos geram três mapas independentes, cada um organizando os mesmos veículos por um par de atributos.

### 5.2.2 O espaço de dados: onde os dados e os neurônios moram

O "espaço dos dados" não é figura de linguagem: é um espaço geométrico, com eixos e distâncias. Boa parte do
comportamento da RNC se explica por ele.

#### Como o espaço é construído

Há um eixo por atributo, e cada registro vira um ponto com aquelas coordenadas.

Com dois atributos normalizados, o espaço é um quadrado que cabe numa folha de papel, e um veículo de cilindrada
0,45 e eficiência 0,15 é o ponto (0,45 ; 0,15). Com 10 atributos o espaço tem 10 dimensões e ninguém consegue
desenhá-lo, mas todas as contas continuam valendo.

Os vetores de pesos moram nesse mesmo espaço, como mostrou o item 1 da seção 5.2.1. O neurônio é um ponto, medido
na mesma unidade dos dados, e por isso os pesos de um neurônio treinado podem ser lidos como um veículo.

#### Como o espaço é dividido: o diagrama de Voronoi

Cada neurônio fica com os pontos que estão mais perto dele do que de qualquer outro. A fronteira entre dois
neurônios é o lugar em que as duas distâncias empatam: a mediatriz do segmento que liga os dois, perpendicular a
ele e passando pelo ponto médio.

Com os três neurônios do exemplo da seção 5.2.1, A = (0,2 ; 0,9), B = (0,6 ; 0,5) e C = (0,5 ; 0,1):

| Fronteira | Equação da reta | Ponto médio | Quem decide ali |
|---|---|---|---|
| A × B | atributo₂ = 1,000 · atributo₁ + 0,300 | (0,40 ; 0,70) | os dois atributos, em peso igual |
| A × C | atributo₂ = 0,375 · atributo₁ + 0,369 | (0,35 ; 0,50) | mais o atributo₂ que o atributo₁ |
| B × C | atributo₂ = −0,250 · atributo₁ + 0,438 | (0,55 ; 0,30) | quase só o atributo₂ |

Fonte: cálculo próprio, igualando as distâncias aos dois neurônios de cada par (atributo₁ é a cilindrada e
atributo₂ é a eficiência).

A inclinação da fronteira revela qual atributo decide. Como ela é perpendicular ao segmento que liga os dois
neurônios, manda a direção em que os dois mais diferem. B e C têm atributo₁ quase igual (0,6 e 0,5) e atributo₂
bem diferente (0,5 e 0,1), então a fronteira entre eles é quase horizontal, e a decisão sai quase só pelo
atributo₂. Já A e B diferem igualmente nos dois eixos, e a fronteira sai a 45°.

As regiões também não têm o mesmo tamanho:

| Região | Fatia do espaço |
|---|---|
| A | 24,1% |
| B | 45,0% |
| C | 30,9% |

Fonte: medição própria, contando os pontos de uma malha fina sobre o quadrado de 0 a 1 em que cada neurônio vence.

B governa quase metade do espaço só por estar no meio. Isso não quer dizer que o grupo dele seja o maior: o
tamanho do grupo depende de onde os dados estão. Uma região enorme numa parte vazia do espaço rende um neurônio
morto (item 7 da seção 5.2.1).

#### A geometria depende da unidade de medida

A distância parece uma propriedade objetiva dos dados, mas ela depende das unidades escolhidas.

Um experimento mostra isso. Mantêm-se os dados e os neurônios, mas o atributo₁ passa a ser multiplicado por 3,
como numa troca de unidade. Dados e pesos mudam juntos naquele eixo, então as posições relativas ficam iguais.
Mesmo assim, **30,5% do espaço troca de dono**. O ponto (0,40 ; 0,45), por exemplo, era vencido por B e passa a
ser vencido por C.

Nenhum dado e nenhum peso mudou de lugar, só a régua. A normalização define qual geometria a RNC usa e, portanto,
quais grupos existem. É o mesmo fenômeno do item 4 da seção 5.2.1, visto pelo lado geométrico.

![Diagrama de Voronoi dos três neurônios](voronoi_rnc.png)

No painel da esquerda, as linhas tracejadas são as mediatrizes inteiras, e as coloridas são as fronteiras de
fato: só o pedaço da mediatriz em que aqueles dois neurônios são os dois mais próximos. Os segmentos finos ligam
cada par de neurônios, com o ponto médio marcado. Os losangos são os quatro veículos da tabela da seção 5.2.1.

O painel da direita mostra o mesmo espaço medido com a outra régua. A área hachurada é a que trocou de dono, e o ✕
marca o ponto (0,40 ; 0,45), que sai da região de B e vai para a de C. As fronteiras ficaram quase verticais:
quando o atributo 1 passa a valer mais, é ele quem decide quase sozinho.

#### Nem toda mudança de escala importa

O experimento acima mexeu em um eixo só. Quando a escala de todos muda junto, nada acontece:

| Transformação | Quanto do espaço troca de dono |
|---|---|
| Multiplicar **os dois** eixos por 5 | **0%** |
| Multiplicar **os dois** eixos por 0,001 | **0%** |
| Multiplicar **só o atributo₁** por 3 | 30,5% |
| Multiplicar **só o atributo₂** por 1,5 | 12,7% |

Fonte: medição própria, com os neurônios A, B e C, comparando o vencedor de cada ponto da malha antes e depois da
mudança.

A demonstração cabe em uma linha. Multiplicando tudo por um mesmo fator s:

```
‖s·x − s·w‖ = s · ‖x − w‖
```

Todas as distâncias crescem na mesma proporção, a ordem entre elas não muda e o vencedor é o mesmo. O que muda o
resultado é a escala de um eixo em relação aos outros.

#### Então normalizar é obrigatório?

O algoritmo não exige. A RNC roda sem normalização, não dá erro e produz grupos. O problema é que, nesse caso, a
geometria foi escolhida pela unidade em que os dados foram registrados, e não por você. Na prática:

| Situação | Normalizar |
|---|---|
| Atributos na mesma unidade e em faixas parecidas (pixels de 0 a 255, por exemplo) | **Opcional.** É uma escala uniforme e não muda nenhum vencedor. Ajuda o treino da MLP e da CNN por causa do gradiente, mas não altera uma competição por distância |
| Atributos em unidades diferentes (litros e km/L, reais e anos, quilos e metros) | **Necessário.** Somar litros com km/L dentro de uma raiz quadrada só faz sentido depois de decidir quanto um vale em relação ao outro |

> **Cuidado:** há mais de uma forma de normalizar. A min-max divide cada eixo pela amplitude; a padronização
> (z-score) divide pelo desvio-padrão. Como os fatores são diferentes, as geometrias também são, e os grupos podem
> mudar. Escolher a normalização é escolher o peso relativo entre os atributos.

#### Quando o espaço tem muitas dimensões

Uma imagem de 28×28 do MNIST vira um ponto num espaço de 784 dimensões, um eixo por pixel. As fórmulas continuam
iguais, mas a intuição falha. Para ver o efeito, sorteiam-se 2.000 pontos ao acaso no cubo de lado 1 e mede-se a
distância deles até um ponto de referência, também sorteado:

| Dimensões | Mais perto | Mais longe | Contraste |
|---|---|---|---|
| 2 | 0,010 | 1,046 | 103,6 |
| 10 | 0,482 | 1,967 | 3,08 |
| 50 | 2,085 | 3,603 | 0,73 |
| 784 | 10,661 | 12,175 | **0,14** |

Contraste = (mais longe − mais perto) ÷ mais perto. Fonte: simulação própria; as duas distâncias são a mediana de
100 sorteios, gerados por este código:

```python
import numpy as np

rng = np.random.default_rng(0)
for dim in (2, 10, 50, 784):
    perto, longe = [], []
    for _ in range(100):
        # distância de 2.000 pontos sorteados até um ponto de referência sorteado
        d = np.linalg.norm(rng.random((2000, dim)) - rng.random(dim), axis=1)
        perto.append(d.min())
        longe.append(d.max())
    print(dim, round(np.median(perto), 3), round(np.median(longe), 3))
```

Em 2 dimensões, o ponto mais distante está cerca de 100 vezes mais longe que o mais próximo. Em 784 dimensões, a
diferença é de só 14%: todos ficam quase à mesma distância de todos, e "o mais próximo" perde o sentido. Isso é
conhecido como maldição da dimensionalidade. Outro sintoma é o vazio: para cobrir o espaço com meros 10 pontos por
eixo seriam necessários 10⁷⁸⁴ exemplos.

> **Limite do teste:** pontos sorteados de maneira uniforme são um caso desfavorável. Dados reais se concentram
> numa região de dimensão muito menor (dígitos manuscritos não são pixels aleatórios), e é isso que torna o
> problema tratável. Mesmo assim, quanto mais atributos, menos informativa fica a distância, e reduzir as
> dimensões antes de treinar uma RNC costuma ajudar.

#### O vocabulário da RNC visto no espaço de dados

| Conceito da RNC | O que ele é, visto no espaço de dados |
|---|---|
| Vetor de pesos | a posição do neurônio |
| Competição | qual ponto está mais perto do dado |
| Grupo | a região de Voronoi de um neurônio |
| Treinamento | os neurônios caminhando até as áreas densas |
| Neurônio morto | um neurônio numa região vazia do espaço |
| Normalização | a escolha da régua, e portanto do formato das regiões |
| Detecção de anomalia | um dado que caiu longe de qualquer neurônio |

### 5.3 Arquitetura

```
Camada de Entrada  →  Camada Competitiva  →  Camada de Saída
(1 neurônio por        (1 neurônio por         (mapa que mostra
 dimensão do dado)      grupo/cluster)          quem venceu)
```

| Componente | Papel |
|---|---|
| **Neurônios de entrada** | Recebem os dados brutos ou pré-processados. Há um neurônio por dimensão: dados com 10 dimensões pedem 10 |
| **Neurônios competitivos** | São o centro da RNC. Cada um tem um vetor de pesos, que é a posição dele no espaço de entrada, e se especializa numa região |
| **Neurônios de saída** | Mostram o resultado da competição num mapa com o formato da grade (ver a observação no fim da seção) |
| **Conexões** | Entrada → todos os competitivos; competitivos → saída |

![Arquitetura da Rede Neural Competitiva](arquitetura_rnc.png)

A figura mostra o caminho completo: um veículo por vez entra pelas duas entradas (cilindrada e eficiência), que se
ligam aos 16 neurônios da grade. Vence o neurônio com os pesos mais próximos do dado, e ele e os vizinhos na grade
se aproximam desse dado. Não há viés (*bias*, na figura), porque o neurônio competitivo mede distância em vez de
fazer soma ponderada. O −b tracejado mostra onde ele entraria na variante com consciência (DeSieno, 1988), que
penaliza quem vence demais.

> **Diferença em relação ao material:** o PDF descreve a saída de dois jeitos, como um neurônio por classe e como a
> grade que forma o mapa, com pesos próprios. Na rede de Kohonen, os pesos e a grade são da camada competitiva, e a
> saída só informa qual neurônio venceu, como na figura. Ela dá o grupo do dado, e não uma classe: para ter classes,
> alguém precisa dar nome aos grupos depois do treino.

### 5.4 Algoritmo de Kohonen: os 6 passos

1. **Inicialização dos pesos** com valores aleatórios pequenos, geralmente entre 0 e 1.
2. **Apresentação dos dados**, um dado de entrada por vez.
3. **Competição:** vence o neurônio mais parecido com o dado de entrada, também chamado de BMU (*Best Matching
   Unit*). A semelhança é medida pela distância euclidiana ou pelo cosseno (item 3 da seção 5.2.1).
4. **Atualização do vencedor:** os pesos dele são ajustados para ficar ainda mais próximos do dado.
5. **Atualização dos vizinhos**, com intensidade que diminui conforme a distância ao vencedor aumenta. É isso que
   gera a organização topológica.
6. **Repetição** dos passos 2 a 5 para cada dado, a cada época.

### 5.4.1 Como os pesos sinápticos são alterados, passo a passo

Os passos 4 e 5 são o treinamento da RNC. Esta é a conta por trás deles.

#### A regra de atualização

```
w_j(t+1) = w_j(t) + η(t) · h_jv(t) · [ x(t) − w_j(t) ]
```

| Termo | O que é | Papel na conta |
|---|---|---|
| `x(t)` | o dado apresentado agora | o destino |
| `w_j(t)` | os pesos atuais do neurônio j | o ponto de partida |
| `x − w_j` | vetor que aponta do neurônio até o dado | a direção do ajuste |
| `η(t)` | taxa de aprendizado, entre 0 e 1 | o tamanho do passo |
| `h_jv(t)` | vizinhança entre j e o vencedor v | quem aprende, e quanto |

O neurônio anda uma fração do caminho até o dado, e essa fração é o produto η · h. A fórmula não tem rótulo, erro de
saída, derivada nem backpropagation: a diferença (x − w) já é o ajuste.

#### O que a taxa de aprendizado faz

Um neurônio em (0,6 ; 0,5) recebe o dado x = (0,8 ; 0,3), sozinho (h = 1):

| η | Fração do caminho | Novos pesos |
|---|---|---|
| 1,00 | 100% | (0,800 ; 0,300), em cima do dado |
| 0,50 | 50% | (0,700 ; 0,400) |
| 0,10 | 10% | (0,620 ; 0,480) |
| 0,01 | 1% | (0,602 ; 0,498) |

Com η = 1 o neurônio esquece tudo o que aprendeu e vira uma cópia do último dado, então o mapa nunca estabiliza.
Com η muito pequeno, o mapa leva épocas demais para se organizar. Por isso η começa alto e vai diminuindo.

#### Quem é atualizado: a função de vizinhança

```
h_jv = exp( − dist_grade(j, v)² / (2 · σ²) )
```

O detalhe que mais confunde é que `dist_grade` é medida na grade, e não no espaço dos dados. Dois neurônios podem
ter pesos parecidos e estar longe um do outro na grade. É a distância na grade que decide a força do ajuste, e é
por isso que os vizinhos são arrastados juntos.

| Neurônio | Distância na grade até o vencedor | h (com σ = 0,85) |
|---|---|---|
| o vencedor | 0 | 1,000 |
| vizinho imediato | 1 | 0,500 |
| a 2 casas | 2 | 0,063 |
| a 4 casas | 4 | 0,000015 (na prática, parado) |

#### O passo completo, com números

São os três neurônios da seção 5.2.1, com o dado **x = (0,8 ; 0,3)**, η = 0,5 e σ = 0,85. Na grade, C é vizinho
imediato de B, e A está a 4 casas (contando os passos em linha e em coluna, como num tabuleiro):

| Neurônio | Pesos antes | Distância até x | Grade | h | η · h | Pesos depois |
|---|---|---|---|---|---|---|
| A | (0,2 ; 0,9) | 0,849 | 4 casas | 0,000015 | 0,000008 | (0,2 ; 0,9), parado |
| **B** | (0,6 ; 0,5) | **0,283** (vence) | 0 | 1,000 | 0,500 | **(0,700 ; 0,400)** |
| C | (0,5 ; 0,1) | 0,361 | 1 casa | 0,500 | 0,250 | (0,575 ; 0,150) |

O que a tabela mostra:

- Todos os neurônios são atualizados a cada dado, mas com forças tão diferentes que só o vencedor e a vizinhança
  se movem de fato.
- A perdeu a competição e não foi punido. Não existe ajuste negativo: quem não vence fica onde está.
- C se aproximou de um dado que não era dele. É esse o preço da vizinhança, e é ele que faz neurônios vizinhos na
  grade representarem regiões vizinhas dos dados.

#### As duas fases do treino: η e σ encolhem juntos

A tabela usa η₀ = 0,5, σ₀ = 2 e decaimento exponencial, com η = η₀ · e^(−t/100), σ = σ₀ · e^(−t/100) e t em épocas. O
passo efetivo do vizinho é η · h:

| Época | η | σ | h do vizinho imediato | Passo efetivo do vizinho |
|---|---|---|---|---|
| 0 | 0,500 | 2,000 | 0,882 | 0,441 |
| 25 | 0,389 | 1,558 | 0,814 | 0,317 |
| 50 | 0,303 | 1,213 | 0,712 | 0,216 |
| 75 | 0,236 | 0,945 | 0,571 | 0,135 |
| 100 | 0,184 | 0,736 | 0,397 | 0,073 |

- **Fase de ordenação** (início, σ grande): blocos inteiros da grade se movem juntos. O mapa se desdobra e acerta a
  organização global, ou seja, quem fica perto de quem.
- **Fase de convergência** (fim, σ pequeno): quase só o vencedor se move, e pouco. É o ajuste fino de cada região.

#### Por que o peso acaba na média do grupo

Cada vitória puxa o neurônio um pouco na direção daquele dado. Como as puxadas vêm de todos os dados da região dele,
elas se equilibram perto da média. Este é o exemplo do item 5 da seção 5.2.1, passo a passo, com η = 0,1 e h = 1:

| Passo | Dado apresentado | Pesos depois |
|---|---|---|
| início | | (0,600 ; 0,500) |
| 1 | (0,78 ; 0,32) | (0,618 ; 0,482) |
| 2 | (0,84 ; 0,26) | (0,640 ; 0,460) |
| 3 | (0,81 ; 0,28) | (0,657 ; 0,442) |
| … | … | … |
| 90 (30 passadas) | (0,81 ; 0,28) | **(0,811 ; 0,285)** |

A média dos três veículos é (0,810 ; 0,287).

#### Variações que aparecem na literatura

| Variação | O que muda |
|---|---|
| **On-line** (Kohonen clássico) | Atualiza a cada dado apresentado. É a versão das fórmulas acima |
| **Em lote (*batch*)** | Passa a época inteira e só então põe cada neurônio na média dos dados que caíram na vizinhança dele, ponderada por h. É mais estável e não depende da ordem dos dados |
| **Vizinhança retangular** | h = 1 dentro de um raio e 0 fora, em vez da gaussiana. É mais simples, com resultado mais grosseiro |
| **Com similaridade do cosseno** | Mesma regra, mas os pesos são renormalizados para módulo 1 depois de cada atualização |
| **Com consciência** (DeSieno, 1988) | Neurônios que vencem demais recebem uma penalidade `− b`, para que os neurônios mortos também tenham chance |

### 5.4.2 A vizinhança em detalhe: o que são h e σ

Os dois símbolos são fáceis de confundir:

- **h** é o volume do aprendizado de cada neurônio: que fração do ajuste ele recebe.
- **σ** é o alcance: até onde, na grade, esse aprendizado ainda chega.

Pense numa lanterna apontada para a grade de neurônios. O vencedor é o centro do facho, h é o brilho que chega em
cada neurônio e σ é a abertura do facho. Treinar uma RNC é ir fechando essa lanterna aos poucos.

#### Lendo os índices de h

Em `h_jv(t)`, j é o neurônio que está sendo atualizado, v é o vencedor daquele dado e t é o instante do treino. Ou
seja, `h_jv` responde: quanto o neurônio j aprende, se quem venceu foi o v, nesta altura do treino? O valor fica
sempre entre 0 e 1, e é 1 no próprio vencedor, onde `dist_grade = 0`.

#### O que σ faz com o perfil de h

σ é o desvio-padrão da gaussiana, medido em casas da grade. É ele que decide o tamanho do grupo que se move junto.
A tabela aplica a fórmula de h da seção 5.4.1:

| Distância na grade | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| σ = 3,0 | 1,000 | 0,946 | 0,801 | 0,607 | 0,411 | 0,249 |
| σ = 2,0 | 1,000 | 0,882 | 0,607 | 0,325 | 0,135 | 0,044 |
| σ = 1,0 | 1,000 | 0,607 | 0,135 | 0,011 | 0,0003 | 0,000 |
| σ = 0,85 | 1,000 | 0,500 | 0,063 | 0,002 | 0,00002 | 0,000 |
| σ = 0,5 | 1,000 | 0,135 | 0,0003 | 0,000 | 0,000 | 0,000 |

![A vizinhança h e o efeito de σ](vizinhanca_h_sigma.png)

Com σ = 3, um neurônio a 4 casas do vencedor ainda recebe 41% do ajuste dele, e pedaços grandes da grade se movem em
bloco. Com σ = 0,5, o vizinho imediato já recebe só 13,5%, e todo o resto está parado. A linha de σ = 0,85 é a do
exemplo da seção 5.4.1, em que o vizinho imediato recebe metade do ajuste do vencedor.

#### σ ao longo do treino

Costuma-se começar com σ₀ perto de metade do lado da grade (numa grade 4×4, σ₀ = 2) e deixá-lo cair para menos de 1,
quando quase só o vencedor se move. São as duas fases da seção 5.4.1. Não adianta refinar nada na primeira, porque
tudo ainda vai se mexer muito.

> **Erro clássico:** encolher σ rápido demais. O mapa congela torcido, com regiões vizinhas na grade representando
> dados que nada têm a ver, e não se conserta mais, porque já não existe vizinhança larga o bastante para
> desentortá-lo.

#### Duas confusões comuns

- **h não é η.** O η é o tamanho do passo naquela época, igual para a rede inteira. O h diz qual fração desse passo
  cabe a cada neurônio. Os dois encolhem durante o treino por motivos diferentes: η para estabilizar o aprendizado,
  σ (e portanto h) para focar a vizinhança.
- **A gaussiana não é obrigatória.** A versão retangular é mais barata, mas cria uma fronteira dura entre quem
  aprendeu e quem não aprendeu. A gaussiana faz a transição suave, e é a mais usada.

### 5.5 Pré-processamento dos dados

O material recomenda preparar os dados antes de treinar a RNC, em duas etapas.

**Limpeza:**

- **Ruídos e outliers:** identificar com uma análise exploratória e remover.
- **Valores ausentes:** remover, preencher com a média ou usar outra técnica de imputação.

**Escala:**

| Técnica | O que faz | Fórmula |
|---|---|---|
| **Normalização min-max** | Põe cada variável entre 0 e 1 | (valor − mínimo) ÷ (máximo − mínimo) |
| **Padronização (z-score)** | Deixa cada variável com média 0 e desvio-padrão 1 | (valor − média) ÷ desvio-padrão |

As duas evitam que uma variável de faixa maior domine o treinamento. Com atributos em unidades diferentes, uma delas
é indispensável, e a seção 5.2.2 explica por quê.

> **Sobre os nomes:** o material cita o z-score dentro da normalização "entre 0 e 1" e a padronização em separado. As
> duas são a mesma técnica, e o resultado dela não fica limitado a 0 e 1.

### 5.6 Avaliação do desempenho

1. **Análise dos grupos formados:** os dados de um mesmo grupo devem ser parecidos, e os grupos devem ser diferentes
   entre si.
2. **Teste com novos dados:** apresentar dados inéditos e observar a resposta dos neurônios.

> O código do exercício desta unidade também aplica uma regressão linear ao conjunto de dados, para apoiar a análise
> e permitir prever novos valores de Y a partir de X.

---

## Unidade 6: Rede Neural Temporal (RNT)

### 6.1 Conceito

A RNT processa dados sequenciais ao longo do tempo. As redes tradicionais tratam cada entrada de forma isolada; a RNT
tem conexões recorrentes, que guardam informação anterior para usar em decisões futuras. Ela é adequada quando a
ordem dos elementos importa, como em séries temporais, linguagem natural e processamento de sinais.

> **O conceito é geral, mas o exercício é de previsão.** A RNT serve para qualquer dado sequencial, e o material lista
> cinco áreas de aplicação (seção 6.2). Já a parte prática da unidade trata de prever uma série histórica: a janela de
> previsão (`janela_prev`, quantos valores passados a rede usa para prever o próximo), as métricas MSE, MAE e R² (seção
> 6.8) e a base de cotações. De um caso para outro, o que muda é basicamente a camada de saída (seção 6.3.3).

### 6.1.1 A conexão recorrente, em detalhe

#### O que muda em relação a uma conexão comum

Numa MLP ou numa CNN, a saída de um neurônio só anda para frente. Quando a próxima amostra chega, nada do que a rede
calculou antes continua ali.

A conexão recorrente acrescenta um caminho: a saída do neurônio volta para ele mesmo, no instante seguinte. Ele passa
a ter duas fontes de informação:

```
h(t) = f( W · x(t)  +  U · h(t−1)  +  b )
          └──┬───┘     └────┬───┘
        o que chega      o que ele
           agora         já sabia
```

| Símbolo | O que é |
|---|---|
| `h(t)` | o novo estado do neurônio no instante atual |
| `x(t)` | a entrada do instante atual (a cotação de hoje, a palavra atual) |
| `h(t−1)` | o estado do neurônio no instante anterior, ou seja, a memória |
| `W` | pesos que leem a entrada nova |
| `U` | pesos que leem o passado: é a conexão recorrente |
| `f` | a função de ativação, geralmente tanh |

#### O papel duplo de h(t)

`h(t)` é duas coisas ao mesmo tempo:

| Papel de `h(t)` | Para quem vai |
|---|---|
| a **saída** do neurônio naquele instante | para a camada seguinte, se houver |
| a **memória** que ele leva para o próximo instante | de volta para ele mesmo, como `h(t−1)` |

Numa MLP a saída é entregue e descartada. Aqui ela é entregue e guardada. A consequência é que o neurônio só consegue
lembrar o que ele também mostra na saída: não há um compartimento separado para guardar informação de longo prazo. A
LSTM resolve isso com um segundo estado, que não é a saída (seção 6.6.2).

A letra `h` vem de *hidden state*, estado oculto. "Oculto" quer dizer apenas que é um valor interno da rede, e não a
previsão final, que ainda passa pelas camadas densas.

#### Como a informação fica armazenada

A rede não guarda um histórico: não existe uma lista dos valores passados em lugar nenhum. O que existe é um vetor de
estado de tamanho fixo, o `h`, sobrescrito a cada instante. O passado sobrevive só na medida em que influenciou o
valor atual desse vetor.

Dá para ver o efeito com um neurônio só, com `f = tanh`, `W = 0,5`, `U = 0,8`, `b = 0` e `h(0) = 0`. Ele recebe um único
pulso no primeiro instante e silêncio depois, e cada linha aplica a fórmula acima:

| Instante | Entrada `x(t)` | Estado `h(t)` |
|---|---|---|
| 1 | 1 | 0,4621 |
| 2 | 0 | 0,3537 |
| 3 | 0 | 0,2757 |
| 4 | 0 | 0,2170 |
| 5 | 0 | 0,1719 |
| 6 | 0 | 0,1367 |

A entrada apareceu uma única vez, e cinco instantes depois o estado ainda é diferente de zero. Esse eco é a memória.
Ele enfraquece porque a cada passo é multiplicado por `U = 0,8` e passa pela tanh. No treinamento, essa multiplicação
repetida dá origem ao *vanishing gradient* (seção 6.6.1).

Isso traz consequências:

- **A memória tem tamanho fixo.** Uma camada com 50 neurônios temporais tem 50 números de memória, com uma série de 10
  ou de 10 mil pontos. Guardar o passado é comprimir o passado.
- **O que não couber é esquecido.** Informação antiga e informação nova disputam o mesmo espaço.
- **O estado inicial costuma ser zero.** No começo de cada sequência a rede ainda não sabe nada, e por isso precisa de
  alguns instantes para que a previsão melhore.

#### Desenrolar no tempo

Para entender o treinamento, costuma-se desenrolar (*unroll*) a rede: desenhar uma cópia dela para cada instante da
janela, ligadas em fila pelo estado.

```
x(1) → [rede] → h(1) → [rede] → h(2) → [rede] → h(3) → saída
                          ↑               ↑
                         x(2)            x(3)
```

São cópias da mesma rede, com os mesmos pesos: `W` e `U` não mudam de um instante para o outro. É o compartilhamento de
pesos da CNN (unidade 3), só que ao longo do tempo em vez do espaço. É isso que permite à rede lidar com sequências de
qualquer comprimento sem mudar de tamanho.

### 6.2 Aplicações práticas

| Área | Exemplos |
|---|---|
| **Processamento de linguagem natural** | Tradução automática, análise de sentimentos, geração de texto, resumos automáticos |
| **Previsão de séries temporais** | Vendas, demanda de energia, preços de ações |
| **Processamento de sinais** | Reconhecimento de fala, música, análise de vídeo, detecção de eventos |
| **Dados biomédicos** | Sinais cerebrais, previsão de eventos médicos, diagnóstico, monitoramento |
| **Robótica e controle** | Robôs, sistemas de energia e processos industriais, com aprendizado em tempo real |

### 6.3 Arquitetura

| Componente | Descrição |
|---|---|
| **Neurônios temporais** | Possuem memória temporal: armazenam informação do passado. Cada um tem um estado interno chamado potencial de memória, atualizado a cada instante de tempo |
| **Sinapses temporais** | Conexões entre neurônios; cada uma tem um peso que define a importância da informação transmitida |
| **Camadas ocultas** | Uma ou mais, compostas por neurônios temporais |
| **Camada de saída** | Configuração varia: neurônios de classificação, de regressão ou de geração de texto |

A característica principal são as conexões retroalimentadas. O material diz que elas permitem que a informação flua
"tanto para frente quanto para trás na rede", frase que a seção 6.4.1 esclarece.

![Arquitetura da Rede Neural Temporal](arquitetura_rnt.png)

O painel 1 mostra a rede como ela é escrita no código, com a conexão recorrente saindo da camada e voltando para ela. O
painel 2 mostra a mesma rede desenrolada nos cinco instantes da janela, com `W` e `U` idênticos em todas as cópias. O
painel 3 segue o dado do começo ao fim, na rede de exemplo da seção 6.7.1, e marca o ponto em que o tempo desaparece: da
camada densa em diante, sobra só o resumo. O painel 4 é o gráfico do eco da seção 6.1.1.

### 6.3.1 Neurônios temporais e o potencial de memória

O material define assim:

> "Neurônios temporais: são unidades de processamento que possuem uma propriedade única chamada de memória temporal.
> Eles são capazes de armazenar informações do passado e atualizá-las ao longo do tempo. Cada neurônio temporal possui
> um estado interno chamado de potencial de memória, que é atualizado a cada instante de tempo."

O potencial de memória é o `h(t)` da seção 6.1.1: um número por neurônio, que resume o que aquele neurônio viu até
agora. Numa camada com 50 neurônios temporais, ele é um vetor de 50 números.

| | Neurônio da MLP | Neurônio temporal |
|---|---|---|
| Estado interno | nenhum; calcula e esquece | potencial de memória, que persiste entre instantes |
| O que vê | só a entrada atual | a entrada atual e o próprio estado anterior |
| Mesma entrada, resposta igual? | sempre | não; depende do que veio antes |

A última linha é a diferença que mais importa. Apresente o número 30 a um neurônio de MLP e ele devolve sempre a mesma
coisa. Com um neurônio temporal, a resposta depende de a série vir subindo (10, 20, 30) ou caindo (50, 40, 30). O
contexto muda a resposta, e o contexto está no potencial de memória.

> **Cuidado com a palavra "armazenar":** o potencial de memória é um resumo comprimido, e não um histórico. A pergunta
> "qual era o valor de três instantes atrás?" não tem resposta, porque aquele valor virou parte de um número, misturado
> com os demais.

Na LSTM o estado tem duas partes, que o material não separa:

| Estado | Papel |
|---|---|
| `h` (*hidden state*) | a memória de curto prazo; é também o que a célula entrega para a camada seguinte |
| `c` (*cell state*) | a memória de longo prazo; atravessa os instantes quase sem alteração, e é o que permite à LSTM lembrar de coisas distantes |

### 6.3.2 Sinapses temporais, em detalhe

O material define assim:

> "Sinapses temporais: as sinapses temporais são as conexões entre os neurônios em uma RNT. Cada sinapse possui um peso
> associado que determina a importância da informação transmitida de um neurônio para outro."

Essa definição vale para qualquer rede. O que torna a sinapse temporal é ela ligar dois instantes diferentes. Existem
duas famílias de pesos:

| Família | Liga | Símbolo | Papel |
|---|---|---|---|
| Sinapse de entrada | o dado do instante atual → o neurônio | `W` | decide quanto a novidade importa |
| **Sinapse temporal (recorrente)** | o estado do instante anterior → o neurônio | `U` | decide quanto o passado importa |

As duas aparecem com nome próprio no Keras. Numa camada LSTM com 50 neurônios (`neuronios_LSTM = 50`) e uma variável por
instante, os pesos são estes. O fator 4 vem dos quatro portões da célula, explicados na seção 6.6.2:

| Peso | Formato | O que é |
|---|---|---|
| `kernel` | (1, 200) | as sinapses de entrada: 1 variável → 4 portões × 50 neurônios |
| `recurrent_kernel` | (50, 200) | as sinapses temporais: 50 estados anteriores → 4 portões × 50 neurônios |
| `bias` | (200,) | um viés por portão de cada neurônio |

São 200 + 10.000 + 200 = **10.400 parâmetros**, e 10.000 deles (96%) são sinapses temporais. Quase todos os pesos da
camada existem para ler o próprio passado. Os formatos e o total foram conferidos criando a camada no Keras.

Duas propriedades decorrem disso:

- **A mesma sinapse é usada em todos os instantes.** Não existe "o peso do instante 3": existe um `U` só, aplicado
  repetidamente.
- **Essa repetição tem um custo.** Se `U` é reaplicado 100 vezes, o gradiente que volta por esse caminho é multiplicado
  100 vezes por um fator parecido. Daí vêm o *vanishing* e o *exploding gradient* (seção 6.6.1).

### 6.3.3 A camada de saída: classificação, regressão e geração de texto

O material diz que a camada de saída "pode ter diferentes configurações, como neurônios de classificação, neurônios de
regressão ou neurônios de geração de texto", sem detalhar. São três configurações bem diferentes:

| Objetivo | Neurônios na saída | Ativação | Função de perda | O que sai |
|---|---|---|---|---|
| **Regressão** (série temporal) | 1 | linear (nenhuma) | `mean_squared_error` | o valor previsto, por exemplo a cotação de amanhã |
| **Classificação** | 1 por classe | `softmax` | `categorical_crossentropy` | a probabilidade de cada classe |
| **Geração de texto** | 1 por item do vocabulário | `softmax` | `categorical_crossentropy` | a probabilidade de cada item ser o próximo |

#### Como funciona a saída para geração de texto

Gerar texto é repetir uma classificação: a cada passo, a rede escolhe o próximo token (a unidade de texto, como uma
palavra ou um caractere) entre todos os itens do vocabulário.

1. **Vocabulário.** Primeiro define-se o conjunto de tokens possíveis. Se o token for a palavra, o vocabulário tem
   milhares de itens; se for o caractere, algumas dezenas.
2. **Saída do tamanho do vocabulário.** A camada final tem um neurônio por token e uma softmax, que dá a cada token uma
   probabilidade. A soma é 1.
3. **Escolha do token.** Pegar sempre o mais provável (*greedy*) tende a gerar texto repetitivo. Por isso costuma-se
   sortear o token segundo as probabilidades, e a temperatura controla o sorteio: perto de 0 o texto fica conservador,
   e acima de 1 fica mais variado e mais incoerente.
4. **Retroalimentação da saída.** O token escolhido vira a entrada do passo seguinte. É por isso que essa geração se
   chama autorregressiva.
5. **Parada.** O laço termina num limite de tamanho ou quando a rede emite um token especial de fim.

#### O custo dessa camada de saída

Na geração de texto, a saída costuma ser a parte mais cara do modelo. Com 50 neurônios LSTM e um vocabulário de 5.000
palavras:

| Camada | Parâmetros | Conta |
|---|---|---|
| `LSTM(50)` | 10.400 | 4 × 50 × (1 + 50 + 1) |
| Saída `Dense(5000)` | **255.000** | 5.000 × (50 + 1) |

A saída sozinha tem 255.000 ÷ 10.400 ≈ 24,5 vezes mais parâmetros que a camada recorrente. É por isso que modelos de
texto trabalham com vocabulários reduzidos ou com tokens de sub-palavra. Para prever uma cotação, como no exercício da
disciplina, basta um neurônio na saída.

### 6.4 Fluxo de informação

1. **Etapas de tempo discretas:** a cada etapa, os neurônios atualizam o estado interno com a informação recebida e com
   a memória que já tinham.
2. **Retroalimentação temporal:** informações do passado influenciam o presente e o futuro.
3. **Propagação do erro:** o erro volta pelas etapas de tempo para atualizar os pesos.

### 6.4.1 Retroalimentação temporal, em detalhe

O material define assim:

> "Uma das principais características da RNT é a retroalimentação temporal, que permite que as informações do passado
> influenciem o processamento no presente e futuro. Isso é alcançado por meio das conexões retroalimentadas, que
> permitem que as informações fluam entre as camadas e etapas de tempo."

#### Três coisas diferentes com o mesmo nome

A frase de que a informação flui "tanto para frente quanto para trás na rede" mistura três retroalimentações, que
acontecem em momentos diferentes:

| Retroalimentação | Quando acontece | O que circula | Em que direção |
|---|---|---|---|
| **1. De estado** | sempre, no treino e no uso | o estado `h(t−1)` | para frente no tempo: do instante 1 para o 2, do 2 para o 3 |
| **2. Do erro** (BPTT, *Backpropagation Through Time*, seção 6.5) | só durante o treinamento | o gradiente do erro | para trás no tempo: do último instante de volta ao primeiro |
| **3. Da saída** | só em uso autorregressivo | a própria previsão da rede | de volta à entrada, como o próximo dado |

No uso normal, nada flui para trás: o instante 3 usa o estado deixado pelo 2. O "para trás" do material se refere ao
treinamento, quando o erro medido no fim volta por todos os instantes.

#### 1. Retroalimentação de estado

É o que a seção 6.1.1 descreve: `h(t)` depende de `h(t−1)`. Na prática, a mesma entrada pode produzir saídas
diferentes, porque o resultado depende do estado acumulado.

Com isso, a ordem dos dados passa a importar. Embaralhar os instantes dentro de uma janela destrói a informação, e
separar treino e teste ao acaso mistura futuro com passado. O que se pode embaralhar são as janelas de treino já
montadas, porque cada uma leva a própria sequência completa. É o que o `fit` do Keras faz por padrão.

#### 2. Retropropagação do erro no tempo

Se a previsão do instante 10 saiu errada, a culpa não é só do que entrou no instante 10: o estado que chegou ali foi
construído pelos instantes 1 a 9. O treinamento precisa medir quanto cada instante contribuiu para o erro, e é isso que
o BPTT faz (seção 6.5). Como os pesos são os mesmos em todos os instantes, as contribuições são somadas antes da
atualização.

#### 3. Retroalimentação da saída e a previsão de vários passos

Para prever o próximo valor, a rede usa dados reais. Para prever 30 dias à frente com esse mesmo modelo, a previsão do
dia 1 vira a entrada do dia 2, e assim por diante.

O problema é que o erro se acumula. O erro do dia 1 entra no dia 2 como se fosse dado verdadeiro, e a previsão se afasta
cada vez mais. Desconfie de gráficos que mostram uma RNT prevendo meses à frente com precisão. Na geração de texto o
mecanismo é o mesmo, mas ali ele é desejado: é o que produz texto novo.

### 6.5 Algoritmos de aprendizado

| Algoritmo | Descrição |
|---|---|
| **BPTT** (*Backpropagation Through Time*) | Extensão da backpropagation: o erro volta por todas as etapas de tempo |
| **TBPTT** (*Truncated BPTT*) | Divide a sequência em segmentos menores, o que reduz o custo do BPTT |
| **RTRL** (*Real-Time Recurrent Learning*) | Calcula o gradiente em tempo real, levando as derivadas para frente junto com o estado |
| **LSTM** (*Long Short-Term Memory*) | Célula de memória recorrente projetada contra o *vanishing* e o *exploding gradient*. É a usada nos exercícios |

> **Atenção ao ler o material:** o PDF apresenta os quatro como "algoritmos de aprendizado", mas eles não são a mesma
> categoria de coisa. BPTT, TBPTT e RTRL são algoritmos de treinamento: definem como o gradiente é calculado. A LSTM é
> uma arquitetura de célula: muda o que existe dentro do neurônio. Dá para treinar uma LSTM com BPTT, que é o que o
> Keras faz no exercício da disciplina.

![BPTT, TBPTT e RTRL comparados](treinamento_rnt.png)

Os três painéis desenham a mesma rede de oito instantes, e só muda o caminho do gradiente. No BPTT ele volta pelos oito
instantes. No TBPTT a sequência é cortada, e o gradiente não atravessa o corte. No RTRL nada volta, porque as derivadas
vão para frente com o estado, o que permite atualizar os pesos a cada instante.

### 6.5.1 Como os pesos sinápticos são atualizados

A atualização tem duas etapas. Primeiro o BPTT calcula o gradiente, que diz quanto cada peso contribuiu para o erro.
Depois o otimizador (`sgd`, `adam`, `RMSprop`) aplica a correção.

#### O gradiente é uma soma

Numa MLP, cada peso é usado uma vez por amostra. Numa RNT, o mesmo `U` é usado em todos os instantes da janela. Ele
recebe, então, uma contribuição por instante, e o gradiente final é a soma delas.

O exemplo tem três instantes e um neurônio com `f = tanh`, `W = 0,5`, `U = 0,8`, `b = 0` e `h(0) = 0`. As entradas são
1,0, 0,5 e −0,4, e o alvo é 0,2:

| | Valor |
|---|---|
| `h(1)` | 0,462117 |
| `h(2)` | 0,550915 |
| `h(3)` | 0,236187 |
| Perda `(h(3) − alvo)²` | 0,001309 |

A regra é a da seção 2.10: o gradiente de um peso é o erro do neurônio vezes o valor que entrou por ele. Aqui, quem entra
por `U` é o estado do instante anterior. O erro sai do instante 3 e volta no tempo, e a cada instante é multiplicado por
`U` e pela derivada da tanh, que é 1 − h²:

```
erro no instante 3 = 2 × (h(3) − alvo) × (1 − h(3)²)       = 2 × 0,036187 × 0,944216     = 0,068336
erro no instante 2 = erro no instante 3 × U × (1 − h(2)²)  = 0,068336 × 0,8 × 0,696493   = 0,038077
```

A tabela dá a parcela de cada instante, calculada com os valores sem arredondar:

| Instante em que `U` foi usado | Conta | Contribuição para o gradiente |
|---|---|---|
| 3 (o mais recente) | erro no instante 3 × `h(2)` = 0,068336 × 0,550915 | **+0,03764752** |
| 2 | erro no instante 2 × `h(1)` = 0,038077 × 0,462117 | +0,01759587 |
| 1 | erro no instante 1 × `h(0)`, e `h(0)` é 0 neste exemplo | 0 |
| **Soma** | | **+0,05524339** |

A derivada automática do TensorFlow, aplicada a essa mesma rede, devolve o mesmo valor para `U`: 0,05524339.

O passo do otimizador SGD, com taxa de aprendizado η = 0,1, fica assim:

```
U ← U − η · gradiente
U ← 0,8 − 0,1 × 0,055243 = 0,794476
```

#### O que essa tabela revela sobre o vanishing gradient

O instante 3 contribui com 0,0376 e o instante 2 com 0,0176, menos da metade. Recuando mais, as parcelas tendem a
encolher de novo. É o *vanishing gradient* aparecendo numa janela de três passos. Numa janela de 100, a soma seria
decidida quase só pelos últimos instantes, e a rede aprenderia o passado recente e ignoraria o resto (seção 6.6.1).

#### Em que momento a atualização acontece

| Protocolo | Quando os pesos mudam |
|---|---|
| BPTT (o padrão do Keras) | uma vez por lote, depois que as janelas do lote foram processadas |
| TBPTT | ao fim de cada trecho |
| RTRL | a cada instante |

O parâmetro `lote` da seção 6.7 controla isso. No código da disciplina ele vai direto para o `batch_size` do Keras, que é
o número de janelas por lote: com 100 janelas e `lote = 2`, são 50 atualizações de peso por época.

#### Comparando com a RNC da unidade 5

| | RNC (unidade 5) | RNT (unidade 6) |
|---|---|---|
| Existe um alvo? | não, é não supervisionada | sim, o próximo valor da série |
| Existe erro? | não | sim, a perda |
| Como o ajuste é calculado | direto: `w ← w + η · h · (x − w)` | pela regra da cadeia, somando os instantes |
| Quem é ajustado | o vencedor e a vizinhança | todos os pesos |
| Precisa de derivada? | não | sim, de tudo no caminho |

O `h` da RNC é a força da vizinhança (seção 5.4.2), e não o estado `h(t)` da RNT.

### 6.6 Problemas comuns no treinamento

| Problema | O que acontece | Como mitigar |
|---|---|---|
| ***Vanishing gradient*** | Os gradientes diminuem exponencialmente, e a rede para de aprender o passado distante | LSTM, TBPTT, inicialização adequada dos pesos |
| ***Exploding gradient*** | Os gradientes crescem exponencialmente e causam instabilidade numérica | Limitar o gradiente (*clipping*), TBPTT, inicialização adequada dos pesos |
| ***Overfitting*** (sobreajuste) | A rede se ajusta muito bem ao treino, mas não generaliza | Dropout, regularização L1/L2 |
| ***Underfitting*** (subajuste) | A rede não captura informações importantes dos dados | Mais neurônios ou mais épocas |

Os otimizadores que o material cita para a RNT são SGD, Adam e RMSprop.

### 6.6.1 Vanishing e exploding gradient, em detalhe

#### De onde vem o problema

Os dois problemas têm a mesma causa, a repetição. Quando o erro volta no tempo, a cada etapa ele é multiplicado por um
fator parecido, porque os pesos são os mesmos em todos os instantes.

E multiplicação repetida não tem meio-termo: ou o resultado desaparece, ou explode. A tabela mostra quanto sobra do
gradiente depois de N etapas, ou seja, o fator elevado a N:

| Fator por etapa | 5 etapas | 25 etapas | 50 etapas | 100 etapas |
|---|---|---|---|---|
| 0,50 | 0,0313 | 3,0 × 10⁻⁸ | 8,9 × 10⁻¹⁶ | 7,9 × 10⁻³¹ |
| 0,90 | 0,5905 | 0,0718 | 0,0052 | 2,7 × 10⁻⁵ |
| 0,99 | 0,9510 | 0,7778 | 0,6050 | 0,3660 |
| **1,00** | **1,0000** | **1,0000** | **1,0000** | **1,0000** |
| 1,01 | 1,0510 | 1,2824 | 1,6446 | 2,7048 |
| 1,10 | 1,6105 | 10,83 | 117,4 | 1,4 × 10⁴ |
| 1,50 | 7,59 | 2,5 × 10⁴ | 6,4 × 10⁸ | 4,1 × 10¹⁷ |

Só o fator 1,00 é estável. Um pouco abaixo disso, o gradiente vai a zero; um pouco acima, explode. Com 0,9, sobram
0,0027% do gradiente depois de 100 passos, e a rede não consegue aprender nada que dependa de 100 instantes atrás.

#### Por que o fator quase nunca é 1

O fator de cada etapa é, aproximadamente, o peso recorrente multiplicado pela derivada da ativação. A derivada da
`tanh`, que é `1 − tanh²(x)`, tem um teto baixo:

| x | tanh(x) | derivada |
|---|---|---|
| 0,0 | 0,0000 | **1,0000** |
| 0,5 | 0,4621 | 0,7864 |
| 1,0 | 0,7616 | 0,4200 |
| 2,0 | 0,9640 | 0,0707 |
| 4,0 | 0,9993 | 0,0013 |

Ela chega no máximo a 1, e só em x = 0. Quando a saída encosta em −1 ou 1 (o neurônio satura), a derivada despenca.
Por isso o *vanishing* é o caso comum, e o *exploding* aparece sobretudo quando os pesos recorrentes são grandes.

#### Os dois se manifestam de formas opostas

| | *Vanishing gradient* | *Exploding gradient* |
|---|---|---|
| Sintoma na perda | melhora e estaciona | salta, vira `NaN` ou `inf` |
| Como você percebe | quase não percebe | logo, porque o treino quebra |
| O que a rede aprende | só dependências curtas; ignora o passado distante | nada, os pesos são destruídos |
| Gravidade | maior, porque é silencioso | menor, porque é fácil de detectar e corrigir |

Uma RNT com *vanishing gradient* continua treinando e entregando resultado, só que usa apenas os últimos instantes. Você
pode concluir que "a série não tem memória longa" quando o problema era a rede.

#### Como mitigar

| Técnica | Contra o quê | O que faz |
|---|---|---|
| **Gradient clipping** | *exploding* | corta o gradiente num teto, por exemplo 1,0 |
| **TBPTT** (gradiente truncado) | ambos | limita quantas etapas o erro volta, então o fator é elevado a um expoente menor. O preço é não aprender dependências mais longas que o trecho |
| **Inicialização adequada** | ambos | começar com pesos recorrentes de tamanho (norma) perto de 1 mantém o fator perto de 1 |
| **LSTM** | sobretudo *vanishing* | muda a célula para criar um caminho com fator perto de 1 |

#### Por que a LSTM ajuda

A LSTM acrescenta um segundo estado, o *cell state* `c`, cuja atualização é quase uma soma. A seção 6.6.2 detalha cada
termo:

```
c(t) = f(t) · c(t−1)  +  i(t) · g(t)
       └─┬┘              └────┬────┘
     portão de          o que entra de novo
   esquecimento
```

Ao voltar no tempo por esse caminho, o fator de cada etapa é o portão de esquecimento `f(t)`, e ele é aprendido. Se a
informação importa, a rede aprende a deixar `f` perto de 1, o caso estável da tabela acima. O *cell state* funciona como
uma esteira que atravessa os instantes quase sem alteração, enquanto os portões depositam e retiram informação dela.

> A LSTM reduz o problema, mas não o elimina. Com sequências muito longas ele volta, e por isso existem arquiteturas que
> tratam a sequência inteira de uma vez (seção 6.6.3).

![Por dentro da célula LSTM](celula_lstm.png)

A linha verde que atravessa a célula é o *cell state*. No caminho dela só há uma multiplicação pelo portão `f` e uma
soma, sem nenhuma ativação espremendo o sinal. Os quatro blocos laranja são os portões, e todos recebem a mesma entrada,
`h(t−1)` junto com `x(t)`.

A tabela do rodapé compara os três tipos de neurônio e mostra o preço da memória. Com 50 unidades e uma variável de
entrada, a camada densa tem 50 × (1 + 1) = 100 parâmetros e a recorrente simples, 50 × (1 + 50 + 1) = 2.600. A LSTM tem 4
vezes isso, 10.400, por causa dos quatro portões.

### 6.6.2 Hidden state, cell state e os portões, em detalhe

#### Por que dois estados e não um

Num neurônio recorrente simples, `h` acumula dois papéis, o de saída e o de memória (seção 6.1.1). A LSTM separa os dois:

| Estado | Nome | Papel | Sai da célula? |
|---|---|---|---|
| `c(t)` | *cell state* | a memória de longo prazo, que atravessa os instantes quase intacta | não, fica dentro |
| `h(t)` | *hidden state* | a memória de curto prazo, que é também a saída do instante | sim |

É como a diferença entre um caderno de anotações (`c`) e o que você diz em voz alta agora (`h`). Você pode ter anotado
muita coisa e falar só uma parte, sem apagar o caderno.

#### Os quatro portões

Cada portão é uma pequena camada neural completa, com os próprios pesos de entrada, pesos recorrentes e viés. Todos
recebem a entrada do instante e o estado anterior. Aqui, σ é a função sigmoid, e não o alcance da vizinhança da RNC:

```
f(t) = σ( Wf·x(t) + Uf·h(t−1) + bf )     portão de esquecimento
i(t) = σ( Wi·x(t) + Ui·h(t−1) + bi )     portão de entrada
g(t) = tanh( Wg·x(t) + Ug·h(t−1) + bg )  candidato
o(t) = σ( Wo·x(t) + Uo·h(t−1) + bo )     portão de saída

c(t) = f(t) · c(t−1)  +  i(t) · g(t)
h(t) = o(t) · tanh( c(t) )
```

São quatro conjuntos de pesos em vez de um, e daí vem o fator 4 da contagem de parâmetros.

| Portão | Ativação | Faixa | O que decide |
|---|---|---|---|
| `f` esquecimento | σ | 0 a 1 | quanto do passado sobrevive |
| `i` entrada | σ | 0 a 1 | quanto da novidade entra |
| `g` candidato | tanh | −1 a 1 | qual é a novidade |
| `o` saída | σ | 0 a 1 | quanto da memória vira resposta agora |

O `g` diz o que poderia entrar, e o `i` diz quanto disso entra. Por isso `g` usa tanh, que pode somar ou subtrair da
memória, e os outros usam a sigmoid, que funciona como válvula de 0 a 1.

> Boa parte da literatura fala em três portões (`f`, `i` e `o`) e trata o candidato `g` à parte. Este resumo e as figuras
> contam os quatro blocos como portões, porque cada um tem o seu conjunto de pesos.

#### Um passo completo, com números

Com `c(t−1) = 0,80` e os portões valendo `f = 0,9`, `i = 0,6`, `g = 0,5` e `o = 0,7` (valores de exemplo):

```
c(t) = 0,9 × 0,80  +  0,6 × 0,5  =  0,72 + 0,30  =  1,02
h(t) = 0,7 × tanh(1,02)  =  0,7 × 0,7699  =  0,5389
```

- A memória guardada é 1,02, mas o que sai da célula é 0,5389. O portão de saída liberou 70% do valor que passou pela
  tanh (0,7699). A célula sabe mais do que diz.
- Se o portão de esquecimento estivesse fechado (`f = 0`), o resultado seria `c(t) = 0,30`, e o passado inteiro teria
  sido apagado naquele instante.

#### O fator de esquecimento em detalhe

O `f` multiplica a memória a cada instante. Se ele ficasse constante, e nada novo entrasse, a memória teria uma
meia-vida previsível, de ln(0,5) ÷ ln(f) instantes. Depois de 100 instantes, sobraria f¹⁰⁰:

| `f` | Instantes até a memória cair pela metade | Quanto sobra após 100 instantes |
|---|---|---|
| 0,50 | 1,0 | 7,9 × 10⁻³¹ |
| 0,80 | 3,1 | 2,0 × 10⁻¹⁰ |
| 0,90 | 6,6 | 2,7 × 10⁻⁵ |
| 0,95 | 13,5 | 5,9 × 10⁻³ |
| 0,99 | 69,0 | **0,366** |
| 0,999 | 692,8 | **0,905** |
| **1,00** | nunca decai | **1,000** |

Os valores da última coluna são os da tabela da seção 6.6.1, porque o fator de esquecimento é o fator que multiplica o
gradiente no caminho do *cell state*. Manter `f` perto de 1 preserva a memória e o gradiente ao mesmo tempo.

Três detalhes sobre o `f`:

1. **Ele é um vetor.** Cada neurônio tem o seu valor, então a célula pode esquecer uma dimensão da memória e preservar
   outra no mesmo instante.
2. **Ele é recalculado a cada instante**, a partir de `x(t)` e `h(t−1)`. A rede aprende quando esquecer, conforme o que
   está vendo.
3. **O viés `bf` costuma começar com valor positivo.** O Keras usa 1,0 por padrão, para que `f` comece mais perto de 1 e
   a célula nasça lembrando.

### 6.6.3 As arquiteturas que abandonaram a recorrência

A LSTM reduz o problema, mas a causa continua lá: para o instante 1 influenciar o instante 100, a informação precisa
atravessar 99 passos. Cada passo é uma chance de perder o sinal, e o cálculo fica sequencial, porque o instante 2 não
pode ser processado antes do 1. A saída encontrada foi eliminar a recorrência.

#### Mecanismo de atenção e os Transformers

Na atenção, cada posição olha diretamente para todas as outras, em vez de receber a informação de vizinho em vizinho.
Para cada par de posições calcula-se uma pontuação de relevância, e cada posição monta a sua representação como uma média
ponderada das demais, com mais peso onde a pontuação foi maior.

Numa sequência de n posições, a RNT precisa de n − 1 passos para ligar a primeira à última. A atenção liga qualquer par
em 1 passo, ao custo de n² comparações:

| Tamanho da sequência | Passos entre o 1º e o último, na RNT | Passos com atenção | Comparações da atenção |
|---|---|---|---|
| 10 | 9 | **1** | 100 |
| 100 | 99 | **1** | 10.000 |
| 1.000 | 999 | **1** | 1.000.000 |

Além disso, sem dependência sequencial, todas as posições podem ser calculadas ao mesmo tempo, o que aproveita bem a GPU.

| | RNT ou LSTM | Atenção (Transformer) |
|---|---|---|
| Caminho entre dois itens distantes | n − 1 passos | 1 passo |
| Processamento | sequencial, um instante por vez | paralelo, tudo de uma vez |
| Custo por camada | cresce com n | cresce com n² |
| Noção de ordem | vem da própria recorrência | não existe; precisa ser acrescentada |
| Memória de longo alcance | difícil | natural |

O preço está no custo e na ordem. Para 1.000 posições, são um milhão de pares por camada. E, como todas as posições são
olhadas ao mesmo tempo, o modelo não sabe qual veio antes, então a ordem é somada à entrada (*positional encoding*).

Essa é a arquitetura por trás dos modelos de linguagem atuais.

#### Convoluções no tempo (TCN)

Outro caminho é usar convolução 1D ao longo do tempo, a mesma operação da unidade 3 deslizando sobre a série em vez da
imagem. Com convoluções dilatadas, em que cada camada pula um número crescente de instantes, poucas camadas alcançam um
passado longo, e o cálculo também é paralelo.

> **Para a disciplina, nada disso substitui a LSTM.** Com séries curtas, poucos dados e uma variável, ela é adequada e
> muito mais barata. A atenção compensa quando a sequência é longa e há dados suficientes para treinar um modelo grande.

### 6.7 Parâmetros ajustáveis do modelo (código da disciplina)

| Parâmetro | O que controla |
|---|---|
| `janela_prev` | Janela de previsão: quantos dados históricos o modelo usa para prever o próximo valor. Com `janela_prev = 5`, usa 5 valores para prever o 6º |
| Função de perda | `mean_squared_error`, `mean_absolute_error`, `categorical_crossentropy`, `binary_crossentropy` |
| Otimizador | `sgd`, `adam`, `RMSprop` (o PDF escreve "RMSdrop", que não existe no Keras) |
| `neuronios_LSTM` | Número de neurônios da camada LSTM, que lê a série histórica |
| `neuronios_dense` | Número de neurônios da camada densa, que recebe o resumo feito pela LSTM. No script da unidade ele se chama `neuronios_densa` |
| `epocas` | Quantas vezes o modelo percorre o conjunto de dados. Com épocas demais, ele decora a base e não generaliza |
| `lote` | Quantas janelas entram em cada atualização dos pesos (`batch_size`). Com 100 janelas e `lote = 2`, são 50 lotes por época |

> **Diferença em relação ao material:** o PDF define `lote` como o número de subconjuntos por época, e diz que 100 dados
> com lote 2 dão 2 baterias de 50. O código da disciplina passa esse valor ao `batch_size` do Keras, em que ele é o
> tamanho de cada subconjunto. Um treino com 100 janelas e `batch_size=2` faz 50 atualizações por época, e não 2.

### 6.7.1 `neuronios_LSTM` e `neuronios_dense`: qual a diferença

Os dois parâmetros são "quantidade de neurônios de uma camada", mas as camadas fazem trabalhos diferentes. A LSTM enxerga
o tempo: percorre a janela instante por instante, com memória entre eles, e no fim entrega um único vetor, o resumo da
janela. A densa recebe esse resumo pronto e nunca vê a sequência.

```
janela de 5 instantes
   ↓  ↓  ↓  ↓  ↓
[ camada LSTM ]  ← percorre os 5 instantes, um de cada vez, com memória
   ↓
1 vetor de 50 números (o resumo da janela)
   ↓
[ camada densa ]  ← vê só o resumo; para ela o tempo não existe
   ↓
[ saída ]  → o valor previsto
```

> **No script da unidade 6 não existe essa última etapa.** Ele monta só a LSTM e a camada densa, então a densa já é a
> saída, e `neuronios_densa` precisa ser 1 para prever um valor. Para ter uma densa intermediária, como na descrição do
> PDF e no exemplo abaixo, acrescente `model.add(Dense(1))` depois dela. Sem essa linha, um teste com 25 neurônios e
> lote de 16 parou com erro logo no início do treino (TensorFlow 2.21).

#### As duas lado a lado

| | `neuronios_LSTM` | `neuronios_dense` |
|---|---|---|
| Tem estado interno? | sim, o potencial de memória | não, calcula e esquece |
| Vê a sequência? | sim, um instante por vez | não, só o resumo final |
| Portões | 4 por neurônio (esquecimento, entrada, candidato, saída) | nenhum |
| Pesos | `kernel`, `recurrent_kernel` e `bias` | `kernel` e `bias` |
| O que controla | quanta memória e quantos padrões temporais a rede consegue reter | quanta capacidade ela tem de combinar esse resumo para chegar à resposta |

#### O custo de cada um

O exemplo é a rede `LSTM(50) → Dense(25) → Dense(1)`, com `janela_prev = 5` e uma variável por instante. As contagens
foram conferidas no Keras:

| Camada | Parâmetros | Conta |
|---|---|---|
| `LSTM(50)` | **10.400** | 4 × 50 × (1 + 50 + 1) |
| `Dense(25)` | 1.275 | 25 × (50 + 1) |
| `Dense(1)` | 26 | 1 × (25 + 1) |
| **Total** | **11.701** | |

A camada LSTM sozinha tem 10.400 ÷ 11.701 = 89% dos parâmetros. As fórmulas explicam por quê:

```
LSTM :  4 · n · (entrada + n + 1)     → o 4 são os portões, e o n dentro do parêntese
                                        torna o crescimento quadrático
Densa:      n · (entrada + 1)         → crescimento linear
```

Dobrar `neuronios_LSTM` de 50 para 100 multiplica os parâmetros dessa camada por 3,92 (de 10.400 para 40.800). Dobrar
`neuronios_dense` de 25 para 50 só dobra os dela (de 1.275 para 2.550).

#### O que a janela de previsão faz com cada uma

| `janela_prev` | `LSTM(50)` | Densa de 50 sobre a janela: 50 × (janela + 1) |
|---|---|---|
| 5 | 10.400 | 300 |
| 10 | 10.400 | 550 |
| 30 | 10.400 | 1.550 |
| 100 | 10.400 | 5.050 |

A LSTM não cresce quando a janela aumenta, porque reaplica os mesmos pesos a cada instante. Uma camada densa precisa de
um peso novo para cada posição da janela.

#### Como ajustar na prática

- **`neuronios_LSTM`** de menos leva ao subajuste, porque a rede não consegue reter os padrões da série. De mais, a rede
  decora o treino, e em séries curtas isso acontece fácil: 10.400 parâmetros já são muita capacidade para algumas
  centenas de pontos.
- **`neuronios_dense`** é o botão barato. Muda pouco o total de parâmetros e ajusta a capacidade de transformar o resumo
  em resposta.
- Como a LSTM domina a contagem, comece por `neuronios_LSTM` e deixe `neuronios_dense` para o ajuste fino.

### 6.8 Como avaliar o modelo (console do Spyder)

| Métrica | Como ler |
|---|---|
| **MSE** (erro quadrático médio) | Média dos erros ao quadrado, que pesa mais os erros grandes. Quanto menor, melhor |
| **MAE** (erro absoluto médio) | Média do tamanho dos erros, na unidade da própria série. Quanto menor, melhor |
| **R²** (coeficiente de determinação) | Parte da variação da série que o modelo explica. Quanto mais próximo de 1, melhor |

O material recomenda testar o máximo de combinações entre os parâmetros e anotar, a cada treino, os valores escolhidos e
os resultados, para poder comparar e voltar à melhor configuração.

---

## Unidade 7: RNC e RNT, duplo treinamento

### 7.1 O que muda em relação às unidades 5 e 6

Os conceitos e as arquiteturas são os mesmos. Muda a forma de usar:

- **RNC:** treinamento duplo, com dois modelos no mesmo código.
- **RNT:** nova base de dados, com a mesma estrutura de código.

### 7.2 RNC: treinamento duplo

A base descreve veículos automotores:

| Coluna | Unidade |
|---|---|
| `Cilindrada` | litros (L) |
| `Eficiencia` | km/L |
| `CO2` | gramas por quilômetro (g/km) |

No modelo simples (unidade 5), agrupavam-se cilindrada e eficiência. Agora a mesma estrutura inclui a variável CO₂ e
treina dois modelos na mesma execução: um com cilindrada e eficiência, o outro com cilindrada e CO₂.

A vantagem é que os resultados e as métricas dos dois saem juntos na fase de teste. Dá para comparar os agrupamentos e
procurar novas relações entre as variáveis sem duplicar o código.

O trecho abaixo é do material; `data` é a tabela (`DataFrame` do pandas) com a base já carregada:

```python
# Extrair as colunas de interesse
columns = ['Cilindrada', 'Eficiencia', 'CO2']
data = data[columns]

# Converter as colunas em arrays numpy
cilindrada = data['Cilindrada'].values
eficiencia = data['Eficiencia'].values
co2        = data['CO2'].values
```

### 7.3 RNT: nova base

A estrutura do código não muda. Muda só a base carregada:

| Modelo | Base |
|---|---|
| Unidade 6 | Valores de ações, em dólar, ao longo de um período |
| Unidade 7 | Cotação do dólar, em reais, em um período diferente |

A lição da unidade é que a configuração que funcionou bem para uma série temporal pode não servir para outra, porque cada
série tem o próprio ritmo, a própria escala e o próprio nível de ruído. Cada base nova pede um novo ajuste da janela de
previsão, da função de perda, do otimizador, do número de neurônios LSTM e densos, das épocas e do tamanho do lote.

---

## Unidade 8: RNC e RNT, continuação (múltiplas variáveis)

### 8.1 RNC: treinamento triplo

Agora são três combinações de variáveis treinadas no mesmo código, com resultados e métricas em conjunto:

| Combinação | Par de variáveis |
|---|---|
| `combinacao1` | Cilindrada e eficiência |
| `combinacao2` | Cilindrada e CO₂ |
| `combinacao3` | Eficiência e CO₂ |

O trecho do material continua o da seção 7.2:

```python
import numpy as np

# Concatenar os dados combinados em um único array

# Cilindrada x Eficiência
combinacao1 = np.column_stack((cilindrada, eficiencia))
inshape1 = combinacao1.shape[1]

# Cilindrada x CO2
combinacao2 = np.column_stack((cilindrada, co2))
inshape2 = combinacao2.shape[1]

# Eficiencia x CO2
combinacao3 = np.column_stack((eficiencia, co2))
inshape3 = combinacao2.shape[1]   # assim no material; ver a observação abaixo
```

> **Atenção ao ler o material:** a última linha usa `combinacao2`, mas deveria ser `combinacao3.shape[1]`. O código
> funciona porque as três combinações têm 2 colunas. Numa base em que elas tivessem tamanhos diferentes, daria erro.

### 8.2 RNT: treinar, salvar e reutilizar

A novidade da unidade é a separação entre treinamento e uso:

```
Unidade 7:  treina → testa → prevê        (tudo no mesmo script, retreinando a cada execução)

Unidade 8:  script 1: treina → salva o modelo no computador
            script 2: carrega o modelo → prevê, sem retreinar
```

Uma vez treinado, o modelo pode ser usado depois sem repetir o treinamento. A etapa de treino continua exigindo o ajuste
dos mesmos parâmetros listados na seção 7.3.

### 8.3 Conclusão da disciplina

1. É possível treinar dois ou mais modelos que compartilham a mesma base com uma única estrutura de código.
2. Salvar o modelo treinado evita retreinos nas aplicações futuras.

---

## Tabelas de síntese

### Qual rede escolher

```mermaid
flowchart TD
    A{"Os dados têm rótulo<br/>ou valor a prever?"}
    A -- Não --> B["RNC (SOM)<br/>agrupar por semelhança"]
    A -- Sim --> C{"A ordem no tempo<br/>importa?"}
    C -- Sim --> D["RNT (LSTM)<br/>séries e sequências"]
    C -- Não --> E{"São imagens<br/>ou vídeo?"}
    E -- Sim --> F["CNN<br/>visão computacional"]
    E -- Não --> G["MLP<br/>atributos em tabela"]
```

Comece pela pergunta do topo e siga a resposta até uma caixa sem saída: ela traz a rede indicada. A tabela dá o motivo de
cada escolha:

| Se o problema é... | Use | Por quê |
|---|---|---|
| Classificar ou prever a partir de atributos em tabela, sem estrutura espacial | **MLP** | Totalmente conectada, simples, supervisionada |
| Reconhecer objetos ou padrões em imagens ou vídeo | **CNN** | A convolução preserva a estrutura espacial |
| Agrupar dados sem rótulos conhecidos | **RNC** (SOM) | Não supervisionada, auto-organizável |
| Prever valores futuros de uma série histórica ou processar sequências | **RNT** (LSTM) | As conexões recorrentes dão memória temporal |

### Função de perda por tipo de problema

| Problema | Função de perda |
|---|---|
| Classificação **binária** | `binary_crossentropy` |
| Classificação **multiclasse** | `categorical_crossentropy` (ou `categorical_hinge`) |
| Regressão (padrão) | `mean_squared_error` (MSE) |
| Regressão com **outliers** | `mean_absolute_error` (MAE) ou `logcosh` |

### Função de ativação por posição

| Posição | Função recomendada |
|---|---|
| Camadas ocultas | ReLU |
| Saída, classificação multiclasse | **Softmax** |
| Saída, classificação binária | **Sigmoid** |
| Saída, regressão ou série temporal | Linear (nenhuma) |
| Entradas simétricas em torno de zero | Tangente hiperbólica |

### Métrica por tipo de problema

| Problema | Métricas |
|---|---|
| Classificação | Acurácia, precisão, recall, F1-Score (quanto maiores, melhor) |
| Regressão ou série temporal | MSE e MAE (quanto menores, melhor) e R² (quanto mais perto de 1, melhor) |

---

## Glossário

| Termo | Definição |
|---|---|
| **Backpropagation** | Retropropagação do erro, da saída para as camadas anteriores, que calcula o gradiente de cada peso |
| **BMU (neurônio vencedor)** | Neurônio competitivo mais parecido com o dado de entrada |
| **BPTT** | Backpropagation aplicada ao longo das etapas de tempo (RNT) |
| **Canal** | Fatia 2D de um volume: uma cor, na imagem de entrada; uma característica aprendida, nas camadas seguintes |
| **Cell state (`c`)** | Memória de longo prazo da LSTM |
| **Convergência** | Ponto em que o treino deixa de trazer melhora significativa |
| **Convolução** | Aplicação de filtros a regiões da imagem para extrair características |
| **Dropout, L1 e L2** | Técnicas de regularização contra o overfitting |
| **Época** | Uma passagem completa do conjunto de treinamento pela rede |
| **Filtro** | Um kernel por canal de entrada, mais um viés; gera um mapa de características |
| **Flatten** | Conversão dos mapas de características em um vetor |
| **Fully connected (densa)** | Camada em que cada neurônio se liga a todos os da camada vizinha |
| **Função de ativação** | Transforma a soma ponderada do neurônio na saída dele |
| **Função de perda (custo)** | Mede a diferença entre a previsão e o valor real |
| **Gradiente** | Quanto, e em que direção, a perda muda quando um peso muda |
| **Hidden state (`h`)** | Estado do neurônio recorrente: a saída do instante e a memória de curto prazo |
| **Janela de previsão** | Quantos valores passados a RNT usa para prever o próximo |
| **Kernel** | Matriz 2D de pesos que atua sobre um canal |
| **Lote (*batch*)** | Grupo de amostras processado antes de cada atualização dos pesos |
| **LSTM** | Célula de memória recorrente que reduz o *vanishing gradient* |
| **Mapa de características** | Grade 2D produzida por um filtro |
| **Mínimo local** | Vale da perda menos fundo que o melhor, em que o treino pode ficar preso |
| **Otimizador** | Algoritmo que ajusta os pesos para diminuir a perda |
| **Outlier** | Valor muito fora do padrão dos outros |
| **Overfitting** | O modelo se ajusta demais ao treino e não generaliza |
| **Padding** | Borda de zeros posta em volta da imagem antes da convolução |
| **Perceptron** | Neurônio que faz a soma ponderada e a ativação (o material usa o nome para a camada de entrada; ver a seção 2.2) |
| **Peso (sinapse)** | Valor da conexão entre dois neurônios; é o que a rede aprende |
| **Pooling** | Redução do mapa de características (padrão: MaxPooling 2×2) |
| **SOM (Kohonen)** | Mapa auto-organizável, o mesmo que rede neural competitiva |
| **Stride** | Tamanho do passo da janela |
| **Taxa de aprendizado (η)** | Tamanho do passo na atualização dos pesos |
| **Underfitting** | O modelo não captura os padrões relevantes dos dados |
| **Validação cruzada** | Treina e testa em partes alternadas dos dados para estimar melhor o desempenho |
| **Vanishing e exploding gradient** | Gradientes que somem ou explodem ao voltar no tempo em RNTs |
| **Viés (*bias*)** | Valor somado à soma ponderada do neurônio, também aprendido |
| **Vizinhança topológica** | Organização dos neurônios competitivos em grade; vizinhos aprendem juntos |
| **Walk-forward validation** | Validação cruzada para séries temporais: treina no passado e testa no instante seguinte |

---

## Autoavaliação

Responda sem consultar o resumo e depois confira na seção indicada.

**Conceitos gerais**

1. Qual a diferença essencial entre um problema de regressão e um de previsão de série temporal? ([seção 1.3](#13-os-quatro-tipos-de-problema))
2. Por que a quantidade de elementos, e não a complexidade, justifica o uso de RNAs para reconhecer dígitos
   manuscritos? ([seção 1.4](#14-por-que-usar-rnas-em-vez-de-fazer-manualmente))

**MLP**

3. Numa imagem 28×28 com 10 classes, quantos neurônios há em cada camada? Qual a regra prática para a oculta? ([seção 2.4](#24-como-dimensionar-as-camadas))
4. A base tem 20 elementos, com divisão 70/30, 7 épocas e lote de 2. Quantos lotes há por época, e quantas atualizações
   de peso no treino inteiro? ([seção 2.9](#29-épocas-e-lotes))
5. Por que a softmax fica na camada de saída, e não nas ocultas? ([seção 2.5](#25-funções-de-ativação))

**CNN**

6. Qual a função de cada uma das quatro camadas: convolução, pooling, flatten e densa? ([seção 3.8](#38-as-camadas-de-uma-cnn-juntas))
7. Por que aumentar o número de filtros nas camadas mais profundas? ([seção 3.12](#312-hierarquia-de-características-o-que-cada-camada-aprende))
8. Um lote maior deixa o treino mais rápido. Qual o custo disso? ([seção 3.18](#318-épocas-e-tamanho-do-lote-batch-size))

**MLP e CNN**

9. Por que a CNN tende a superar a MLP no MNIST? ([seção 3.1](#31-conceito-e-por-que-não-usar-uma-mlp-para-imagens))
10. Cite dois parâmetros da CNN que não existem na MLP. ([seção 3.5](#35-padding-stride-e-o-cálculo-das-dimensões))

**RNC**

11. Por que a RNC não precisa de dados rotulados? ([seção 5.2](#52-princípios-básicos))
12. No algoritmo de Kohonen, o que acontece com os vizinhos do neurônio vencedor, e por que isso importa? ([seção 5.4](#54-algoritmo-de-kohonen-os-6-passos))
13. Em que caso é indispensável normalizar os dados antes de treinar uma RNC, e por quê? ([seção 5.2.2](#522-o-espaço-de-dados-onde-os-dados-e-os-neurônios-moram))

**RNT**

14. O que é a janela de previsão, e como ela afeta o modelo? ([seção 6.7](#67-parâmetros-ajustáveis-do-modelo-código-da-disciplina))
15. Qual problema a LSTM reduz, e por que ele surge nas RNTs? ([seção 6.6.1](#661-vanishing-e-exploding-gradient-em-detalhe))
16. Qual a diferença entre BPTT e TBPTT? ([seção 6.5](#65-algoritmos-de-aprendizado))
17. Como interpretar MSE, MAE e R² ao avaliar o modelo? ([seção 6.8](#68-como-avaliar-o-modelo-console-do-spyder))

**Unidades 7 e 8**

18. Qual a vantagem de treinar vários modelos dentro de um mesmo código? ([seção 7.2](#72-rnc-treinamento-duplo))
19. Por que a mesma configuração de parâmetros pode falhar ao trocar a base da série temporal? ([seção 7.3](#73-rnt-nova-base))
20. Qual a vantagem prática de salvar o modelo treinado em disco? ([seção 8.2](#82-rnt-treinar-salvar-e-reutilizar))

---

## Referências

Bibliografia indicada nos PDFs da disciplina:

- BRAGA, A. P.; CARVALHO, A. C. P. L. F.; LUDERMIR, T. B. *Redes neurais artificiais: Teoria e aplicações*. Rio de Janeiro, RJ: LTC, 2000. p. 262.
- FACELI, K. et al. *Inteligência artificial: Uma abordagem de aprendizagem de máquina*. Rio de Janeiro, RJ: LTC, 2011.
- HAYKIN, S. *Redes neurais: Princípios e prática*. 2. ed. Porto Alegre, RS: Bookman, 2007.
- SILVA, F. M. et al. *Inteligência artificial*. Porto Alegre, RS: SAGAH, 2019.
- SILVA, I. N.; SPATTI, D. H.; FLAUZINO, R. A. *Redes neurais artificiais: Para engenharia e ciências aplicadas*. São Paulo, SP: Artliber, 2010. p. 399.

Citadas nas figuras e nas seções sobre a RNC:

- DESIENO, D. Adding a conscience to competitive learning. *IEEE International Conference on Neural Networks*, 1988.
- KOHONEN, T. *Self-Organizing Maps*. Springer, 2001.
