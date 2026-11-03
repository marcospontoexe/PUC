# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Visão geral

Pasta do repositório `PUC` (github.com/marcospontoexe/PUC) com o material da disciplina **IA na Indústria 4.0** (PUCPR EAD). A pasta tem os PDFs das 8 unidades e o resumo de estudo delas, [resumo.md](resumo.md). Não há código, dados, build nem testes. Escreva sempre em pt-BR. O estado da sessão fica em [CONTEXTO.md](CONTEXTO.md).

No resumo, o que não está nos PDFs fica marcado como **Nota do resumo**, e cada unidade termina com perguntas "Para fixar" de resposta escondida (`<details>`). Os códigos do resumo também são notas: foram escritos para ele e testados com dados e imagens sintéticos, porque a base e as imagens da disciplina não estão na pasta. Mantenha esse padrão ao editar e teste de novo qualquer código que mudar.

Os enunciados das atividades não estão na pasta. Se o usuário pedir uma atividade, o enunciado tem de vir dele. Pelos PDFs, as atividades são estas:

| Unidade | Tipo | O que o PDF diz |
|---|---|---|
| 3 | formativa | SE em Python com a base de conhecimento num arquivo à parte (p. 8) |
| 4 | somativa | Construir um SE para um problema industrial específico (pp. 6–7) |
| 5 | formativa | Árvore de decisão no RapidMiner com o HeatingSystemIA. A montagem do processo só aparece na videoaula (p. 10) |
| 6 | formativa | Nada além do convite (p. 9) |
| 7 | formativa | Nada além do convite (p. 13) |
| 8 | somativa | Projeto integrado de IA e processamento de imagens na manutenção industrial, com OpenCV (ver a última seção) |

## Como ler os PDFs

O texto sai limpo com `pypdf`, que só está no `python` do PATH. Grave a saída em UTF-8 no scratchpad, porque o console do PowerShell estraga os acentos:

```powershell
# Extrai o texto de um PDF, página a página (separador "=== PAGE ===")
python -c "import pypdf,sys; open(sys.argv[2],'w',encoding='utf-8').write('\n=== PAGE ===\n'.join(p.extract_text() or '' for p in pypdf.PdfReader(sys.argv[1]).pages))" "<arquivo>.pdf" "<scratchpad>\saida.txt"
```

- Os PDFs são curtos (6 a 14 páginas) e o texto sai inteiro. A p. 1 é a capa, e as páginas citadas aqui contam a partir dela.
- Só três trechos dependem de imagem (Read com `pages`):
  - Unidade 3, p. 5: o diagrama da estrutura de um SE, com 5 blocos (base de conhecimento, motor de inferência, módulo explanador, interface e módulo de aquisição de conhecimento). O usuário e o especialista falam com a interface.
  - Unidade 5, pp. 4–10: as capturas do RapidMiner Studio Free 9.8. As colunas do HeatingSystemIA só aparecem nelas (pp. 7–9).
  - Unidade 6, pp. 5–6: as saídas do `OpenCV_S6.py`, que são só ilustrativas.
- As videoaulas não estão nos PDFs. Elas fazem falta em dois pontos:
  - Unidade 5: a montagem do processo da árvore de decisão no RapidMiner.
  - Unidade 6: a seção "3. Aplicações práticas e estudos de caso" (p. 8) é só um título. A conclusão (pp. 9–10) cita um estudo de caso em reconhecimento de imagens que o texto não traz.

## Onde está cada conceito

| Unidade | Págs. | Conceitos |
|---|---|---|
| [1](1-Introdu%C3%A7%C3%A3o%20%C3%A0%20ind%C3%BAstria%204.0%20e%20intelig%C3%AAncia%20artificial.pdf) | 9 | Panorama com um parágrafo por tema das Unidades 2 a 7: manutenção preditiva, otimização, ética e segurança, SE, ML, visão e IoT. A conclusão (p. 8) foi escrita como se fosse o fim da disciplina |
| [2](2-%C3%89tica%20e%20seguran%C3%A7a%20na%20IA%20industrial.pdf) | 6 | Justiça, imparcialidade e transparência; viés e equidade (p. 2); responsabilidade e prestação de contas; proteção de dados (p. 3); resiliência a ciberataques; ISO/IEC 27001, NIST e GDPR (p. 4) |
| [3](3-Sistemas%20Especialistas.pdf) | 9 | Instalação do Anaconda e do Spyder com os pacotes do TensorFlow (p. 2); 7 elementos de um SE (pp. 3–4); diagrama (p. 5); 5 problemas industriais típicos (p. 6); saída binária × probabilidade e o exemplo de diagnóstico de automóvel (pp. 7–8) |
| [4](4-Sistemas%20Especialistas_2.pdf) | 8 | Arquitetura em 3 camadas (p. 2); base de conhecimento com o exemplo da impressora industrial (pp. 3–4); motor de inferência e exemplo de lógica fuzzy (pp. 4–6); interface, aquisição de conhecimento e explicação (p. 6) |
| [5](5-Aprendizado%20de%20m%C3%A1quina%20na%20ind%C3%BAstria%204.0.pdf) | 12 | Classificação, regressão e não supervisionado (p. 2); árvore de decisão e variável de resposta (p. 3); instalação do RapidMiner e importação do HeatingSystemIA (pp. 3–10); parâmetros Maximal Depth, Minimal Gain e Minimal Leaf Size (p. 11) |
| [6](6-Vis%C3%A3o%20computacional%20e%20processamento%20de%20imagens.pdf) | 10 | Pixel, RGB, intensidade, resolução e formatos (pp. 2–3); filtros de média, gaussiano, mediana e laplaciano; bordas com Sobel e Canny (pp. 3–4); transformações, limiarização, k-means, HOG, GLCM, wavelet e SIFT (pp. 7–8) |
| [7](7-Internet%20das%20Coisas%20e%20Intelig%C3%AAncia%20Artificial.pdf) | 14 | IoT × IA em 6 aspectos (pp. 2–3); histórico (pp. 3–5); arquiteturas edge, nuvem e híbrida (pp. 5–6); componentes (pp. 6–7); desafios e oportunidades (pp. 7–9); ágil, modelo V, DevOps e boas práticas (pp. 9–11); estudos de caso (pp. 11–12) |
| [8](8-Tend%C3%AAncias%20da%20Intelig%C3%AAncia%20Artificial%20na%20Ind%C3%BAstria%204.0.pdf) | 11 | Revisão de IA, IoT e processamento de imagens; CNN e transfer learning (p. 3); modelos híbridos e ferramentas: Jupyter, AWS IoT, Azure IoT, OpenCV, TensorFlow e PyTorch (p. 4); aprendizado federado e FedAvg (pp. 5–7); diretrizes da atividade somativa (pp. 7–9) |

## Arquivos citados nos PDFs que não estão na pasta

- `Sistema_Especialista_Exemplo2_S3.py` (Unidade 3, p. 7): diagnostica problemas de automóvel a partir de 2 sintomas, com a base de conhecimento dentro do próprio código.
- `HeatingSystem.csv` (Unidade 5, p. 4): o passo 3 chama o mesmo arquivo de `HeatingSystemIA.csv`.
  - As capturas (pp. 7–9) mostram 5.389 linhas, o rótulo `MANUTENCAO` (SIM/NAO) e 4 preditoras: `AQUECEDOR` (HS1, HS2…), `ANO_AQUECEDOR`, `CALDEIRA` (B1 a B3) e `ANO_CALDEIRA`.
  - Para refazer a árvore em Python, use o `DecisionTreeClassifier` com `max_depth` (Maximal Depth), `min_samples_leaf` (Minimal Leaf Size) e `min_impurity_decrease` (parecido com Minimal Gain). O critério padrão do RapidMiner é `gain_ratio`, que o scikit-learn não tem, então as árvores não vão bater exatamente.
  - O RapidMiner foi comprado pela Altair e hoje se chama Altair AI Studio. O link de download da p. 3 pode não funcionar mais.
- Os scripts da Unidade 6 (pp. 5–8). Os dois primeiros leem uma imagem salva na mesma pasta do script.

| Script | O que faz |
|---|---|
| `OpenCV_S6.py` | Mostra a imagem original, a suavizada e a realçada |
| `OpenCV2_S6.py` | Rotação, redimensionamento, escala de cinza e equalização |
| `OpenCV3_S6.py` | Limiarização |
| `OpenCV4_S6.py` | Segmentação por k-means |
| `OpenCV5_S6.py` | Descritor HOG |
| `OpenCV6_S6.py` | Pontos de interesse com SIFT |

## Ambiente Python

A disciplina usa o Spyder pelo Anaconda (Unidade 3, p. 2). O "python 3.1 (ou superior)" do PDF deve ser 3.10. A Unidade 8 sugere Jupyter. Há dois Pythons na máquina, e nenhum tem tudo o que a disciplina usa:

| Interpretador | Tem | Não tem |
|---|---|---|
| `python` do PATH (3.14, Microsoft Store) | scikit-learn 1.8, pandas 3.0, numpy, matplotlib, jupyter, pypdf, python-docx | OpenCV, scikit-image, TensorFlow |
| `$env:USERPROFILE\anaconda3\python.exe` (3.13; nem ele nem o `conda` estão no PATH) | Spyder 6.1, TensorFlow 2.21, scikit-image 0.25, scikit-learn 1.7, jupyter | OpenCV, pypdf |

- O OpenCV (`cv2`) é exigido pelos scripts da Unidade 6 e pela somativa da Unidade 8, e não está instalado. A Unidade 6 (p. 5) manda rodar `!pip install opencv-python` no console do Spyder. Instalar é decisão do usuário.
- Hoje o `pip install opencv-python` instala o OpenCV 5.0, testado num venv descartável:
  - o SIFT segue no pacote principal (`cv2.SIFT_create()`), como desde a versão 4.4. Código antigo com `cv2.xfeatures2d` exige o `opencv-contrib-python`;
  - o `cv2.HOGDescriptor` saiu do pacote principal. Por isso o resumo calcula o HOG e a GLCM com o `skimage.feature`.
- Nenhum dos dois tem biblioteca de lógica fuzzy (`scikit-fuzzy`) ou de SE (`experta`).

```powershell
# Roda um script com o Python do Anaconda, o mesmo que o Spyder usa
& "$env:USERPROFILE\anaconda3\python.exe" "<script>.py"
```

## Pontos de atenção no material

- **A lista de componentes de um SE muda de unidade para unidade.** Ao responder, diga de qual unidade é a lista.
  - Unidade 1 (p. 5): duas partes, a base de conhecimento e o mecanismo de inferência.
  - Unidade 4 (p. 2): três camadas (interface, motor de inferência e base de conhecimento). Logo depois, ela lista cinco componentes, os mesmos do diagrama da Unidade 3 (p. 5).
  - Unidade 3 (pp. 3–4): os "7 elementos" misturam componentes com etapas do desenvolvimento (aquisição, treinamento e testes, manutenção).
- **Sigla SE duplicada (Unidade 4, p. 6):** o PDF chama o módulo de explicação de "Sistema de Explicação (SE)", a mesma sigla de sistema especialista. O diagrama da Unidade 3 o chama de "Módulo Explanador".
- **Encadeamento sem explicação:** a Unidade 4 (p. 4) cita encadeamento para frente e para trás, lógica fuzzy e redes neurais como técnicas do motor de inferência, mas só explica a fuzzy. O encadeamento está explicado na disciplina [Sistemas Especialistas](../17-%20Sistemas%20Especialistas/) (Unidade 6 de lá).
- **Exemplo da impressora incompleto (Unidade 4, pp. 3–4):** tem 6 sintomas, 3 diagnósticos e 3 regras, que terminam em "Etc.". O sintoma S6 (papel sai sem impressão) não está em nenhuma regra. Se for completar o exemplo, avise que as regras novas não são do material.
- **Classificação (Unidade 5, p. 2):** o PDF define classificação como atribuir categorias "sem orientação explícita", o que soa como aprendizado não supervisionado. Classificação é supervisionada, e é assim que a própria unidade a usa, com a árvore e o rótulo `MANUTENCAO`.
- **Redes neurais:** a Unidade 8 (p. 3) diz que a disciplina não as estudou. Nas Unidades 3 e 4 elas são só citadas. Para CNN e transfer learning, a Unidade 8 remete a disciplinas anteriores. Os scripts de CNN do usuário estão em [../23-Redes Neurais/](../23-Redes%20Neurais/).
- **Regulação (Unidade 2, p. 4):** o PDF cita ISO/IEC 27001, NIST e GDPR, mas não a LGPD (Lei 13.709/2018). Se usar a LGPD, deixe claro que ela não está no material.

## Atividade somativa da Unidade 8

O PDF não traz o enunciado, só estas diretrizes (pp. 7–9):

- O tema é IA e processamento de imagens na **manutenção industrial**. Primeiro, liste as etapas do projeto e defina o escopo de cada componente.
- Implemente integrando técnicas de todo o curso, não só desta disciplina.
- Teste cada componente isoladamente antes de integrá-los.
- Apresente e discuta os resultados, os benefícios e os desafios.
- Discuta privacidade, viés algorítmico, impacto socioeconômico e ambiental e inclusão digital.

O fluxo de exemplo da p. 5 é: sensores IoT → pré-processamento com OpenCV → modelo em TensorFlow → implantação em nuvem.
