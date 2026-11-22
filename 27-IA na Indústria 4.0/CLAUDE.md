# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Visão geral

Pasta do repositório `PUC` (github.com/marcospontoexe/PUC) com o material da disciplina **IA na Indústria 4.0** (PUCPR EAD). A pasta tem:

- os PDFs das 8 unidades;
- o resumo de estudo delas, [resumo.md](resumo.md);
- a base da Unidade 5, [HeatingSystem.csv](HeatingSystem.csv);
- [atividade_formativa_1/](atividade_formativa_1/), com o exemplo de sistema especialista da Unidade 3 e a planilha que serve de base de conhecimento;
- [Atividade_somativa_1/](Atividade_somativa_1/), com o enunciado da somativa da Unidade 4 e a solução (sistema especialista para um motor de indução trifásico);
- [instructions/](instructions/), com o post do LinkedIn sobre essa somativa, em inglês, e a imagem dele.

Não há build. Os únicos testes são os da somativa da Unidade 4 (ver "Somativa da Unidade 4" abaixo). Escreva sempre em pt-BR. O estado da sessão fica em [CONTEXTO.md](CONTEXTO.md).

No resumo, o que não está nos PDFs fica marcado como **Nota do resumo**, e cada unidade termina com perguntas "Para fixar" de resposta escondida (`<details>`). Os códigos do resumo também são notas, escritos para ele e testados. A árvore usa o HeatingSystem.csv real, e o script de OpenCV foi testado com uma imagem sintética, porque as imagens da disciplina não estão na pasta. Mantenha esse padrão ao editar e teste de novo qualquer código que mudar.

Desde a revisão de 2026-11-22, feita com a skill criar-doc, o resumo também tem:

- tabelas de resultado com uma linha "Fonte:" logo abaixo;
- um índice com uma coluna de destaques, cujas âncoras foram conferidas pelo markdownlint do VS Code (regra MD051);
- dois diagramas Mermaid: a visão geral e a Figura 1 da Unidade 3.

Os diagramas Mermaid passaram no parser oficial (mermaid 11.4.1 com jsdom, no Node, instalados só no scratchpad). A pré-visualização do VS Code só desenha Mermaid com uma extensão; o GitHub desenha sem nada.

Só o enunciado da somativa da Unidade 4 está na pasta. Para as outras atividades, o enunciado tem de vir do usuário. Pelos PDFs, as atividades são estas:

| Unidade | Tipo | O que se sabe |
|---|---|---|
| 3 | formativa | SE em Python com a base de conhecimento num arquivo à parte (p. 8). O material está em [atividade_formativa_1/](atividade_formativa_1/), mas o enunciado não |
| 4 | somativa | SE para diagnóstico e manutenção de um equipamento industrial, com pelo menos 6 sintomas e 3 diagnósticos. Enunciado em [Atividade_somativa_1/instruções.md](Atividade_somativa_1/instru%C3%A7%C3%B5es.md). Feita em 2026-11-04, com o relatório em [Atividade_somativa_1/relatorio.md](Atividade_somativa_1/relatorio.md) |
| 5 | formativa | Árvore de decisão no RapidMiner com a base [HeatingSystem.csv](HeatingSystem.csv). A montagem do processo só aparece na videoaula (p. 10) |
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
  - Unidade 5, pp. 4–10: as capturas do RapidMiner Studio Free 9.8. Elas mostram uma versão traduzida do HeatingSystem.csv da pasta (pp. 7–9).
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
| [5](5-Aprendizado%20de%20m%C3%A1quina%20na%20ind%C3%BAstria%204.0.pdf) | 12 | Classificação, regressão e não supervisionado (p. 2); árvore de decisão e variável de resposta (p. 3); instalação do RapidMiner e importação da base HeatingSystem (pp. 3–10); parâmetros Maximal Depth, Minimal Gain e Minimal Leaf Size (p. 11) |
| [6](6-Vis%C3%A3o%20computacional%20e%20processamento%20de%20imagens.pdf) | 10 | Pixel, RGB, intensidade, resolução e formatos (pp. 2–3); filtros de média, gaussiano, mediana e laplaciano; bordas com Sobel e Canny (pp. 3–4); transformações, limiarização, k-means, HOG, GLCM, wavelet e SIFT (pp. 7–8) |
| [7](7-Internet%20das%20Coisas%20e%20Intelig%C3%AAncia%20Artificial.pdf) | 14 | IoT × IA em 6 aspectos (pp. 2–3); histórico (pp. 3–5); arquiteturas edge, nuvem e híbrida (pp. 5–6); componentes (pp. 6–7); desafios e oportunidades (pp. 7–9); ágil, modelo V, DevOps e boas práticas (pp. 9–11); estudos de caso (pp. 11–12) |
| [8](8-Tend%C3%AAncias%20da%20Intelig%C3%AAncia%20Artificial%20na%20Ind%C3%BAstria%204.0.pdf) | 11 | Revisão de IA, IoT e processamento de imagens; CNN e transfer learning (p. 3); modelos híbridos e ferramentas: Jupyter, AWS IoT, Azure IoT, OpenCV, TensorFlow e PyTorch (p. 4); aprendizado federado e FedAvg (pp. 5–7); diretrizes da atividade somativa (pp. 7–9) |

## Arquivos de dados e código

### Exemplo de SE da Unidade 3 ([atividade_formativa_1/](atividade_formativa_1/))

- [Sistema_Especialista_Exemplo2_S3.py](atividade_formativa_1/Sistema_Especialista_Exemplo2_S3.py) faz um diagnóstico de automóvel com interface tkinter. Ele lê a base de conhecimento de [Base1_S3.xlsx](atividade_formativa_1/Base1_S3.xlsx), procurando a planilha na pasta atual.
- O arquivo difere do que o PDF descreve (p. 8): tem 3 sintomas, não 2, e a base fica na planilha, não no código.
- A planilha tem 8 linhas, uma para cada combinação dos 3 sintomas, e 4 colunas de diagnóstico com 0 ou 1. Por isso a mensagem "Nenhum problema identificado." nunca aparece. O código fixa o número de sintomas em `columns[:3]` e `regra[3:]`.
- O `pd.read_excel` precisa do `openpyxl`, que só está no Anaconda. Rode o script com o Python do Anaconda.
- O script veio com o texto codificado duas vezes (UTF-8 relido como Latin-1) e não compilava: a linha 26 tinha `condiÃ§Ã£o`. Ele foi corrigido em 2026-11-03, com as quebras CRLF preservadas. Se outro arquivo chegar assim, desfaça com `texto.encode("latin-1").decode("utf-8")`.
- Para testar sem abrir a janela, troque o `tkinter` por um módulo simulado em `sys.modules`, marque as `IntVar` e chame a função do botão. Foi assim que as 8 combinações foram conferidas.

### Base da Unidade 5 ([HeatingSystem.csv](HeatingSystem.csv))

- Separador `;`, 5.389 linhas e as colunas `HS`, `HS_Year`, `Boiler`, `Boiler_Year` e `Maintenance` (YES/NO).
- As capturas do PDF mostram uma versão traduzida, com as mesmas linhas na mesma ordem: `AQUECEDOR` (HS1 a HS5), `ANO_AQUECEDOR`, `CALDEIRA` (B1 a B4), `ANO_CALDEIRA` e `MANUTENCAO` (SIM/NAO). O PDF chama o arquivo de `HeatingSystem.csv` no link e de `HeatingSystemIA.csv` no passo 3.
- `HS` e `Boiler` são códigos numéricos de modelo. Trate-os como categorias: no RapidMiner, com *Change Type → polynominal*; no pandas, com `"HS" + df["HS"].astype(str)` e `get_dummies`.
- Números que o resumo cita (recalcule se a base mudar):
  - 78,5 % de NO e 21,5 % de YES;
  - taxa de YES de 41 % no HS2 e de 40,5 % nos aquecedores de 1991 a 1995;
  - 257 combinações distintas dos atributos, 231 delas com YES e NO ao mesmo tempo, o que limita qualquer modelo a 81,4 % de acurácia;
  - a árvore do resumo (`entropy`, `max_depth=4`, `min_impurity_decrease=0.01`, `min_samples_leaf=2`, teste de 30 % com `random_state=42`) aprende a regra "HS2 com HS_Year de 1994 a 1996 → YES", acerta 80,3 % no teste e encontra 24 % dos YES. Sem os limites de profundidade e de ganho, ela cria 247 folhas e cai para 79,5 % no teste.
- Para refazer a árvore em Python, use o `DecisionTreeClassifier` com `max_depth` (Maximal Depth), `min_samples_leaf` (Minimal Leaf Size) e `min_impurity_decrease` (parecido com Minimal Gain). O critério padrão do RapidMiner é `gain_ratio`, que o scikit-learn não tem, então as árvores podem não bater exatamente.
- O RapidMiner foi comprado pela Altair e hoje se chama Altair AI Studio. O link de download da p. 3 pode não funcionar mais.

### Somativa da Unidade 4 ([Atividade_somativa_1/](Atividade_somativa_1/))

- SE para um motor de indução trifásico de 30 kW que aciona uma bomba centrífuga. O equipamento foi escolhido pelo Claude, porque o usuário não indicou nenhum.
- A base de conhecimento fica em [base_conhecimento.json](Atividade_somativa_1/base_conhecimento.json): 12 entradas, 13 sintomas, 7 diagnósticos, 9 ações e 19 regras. A negação nas regras é escrita `"NAO S03"`.
- [sistema_especialista.py](Atividade_somativa_1/sistema_especialista.py) faz encadeamento para frente com lógica de três valores e lista hipóteses quando faltam dados. Só usa a biblioteca padrão e roda nos dois Pythons e num kernel IPython, como o do Spyder.
- [testes.py](Atividade_somativa_1/testes.py) roda 13 casos e 3 verificações de validação, e confere se todas as regras disparam. Termina com código 1 se algo falhar.
- O [relatorio.md](Atividade_somativa_1/relatorio.md) reproduz as tabelas da base (seção 3), os resultados dos testes (seção 6) e a saída de `python sistema_especialista.py leitura_exemplo.json`, que precisa ser idêntica. Se a base ou o código mudarem, rode os dois comandos de novo e atualize o relatório.
- O [relatorio.docx](Atividade_somativa_1/relatorio.docx) é a versão de entrega, gerada do relatorio.md em 2026-11-07 com o `python-docx`.
  - Ele acrescenta o nome do aluno, Marcos Daniel Santana (tirado do perfil.pdf do LinkedIn), abaixo do título e no rodapé.
  - O diagrama Mermaid foi redesenhado como imagem com o matplotlib, porque o Word não desenha Mermaid.
  - Na tabela de arquivos, "relatorio.md" foi trocado por "relatorio.docx".
  - O conversor ficou só no scratchpad daquela sessão. Se o .md mudar, o .docx precisa ser gerado de novo.
  - Não há pandoc nem LibreOffice. Para conferir o visual, exporte para PDF com o Word 2013 instalado (COM, `SaveAs2(<pdf>, 17)`) e gere imagens com o `pdftoppm`.
- Origem dos limites: S01 e S02 vêm da ISO 10816-3, S11 da NEMA MG 1 e S13 da IEEE 43. S08 e S09 foram adotados (o S09 parte dos 155 °C da classe F, IEC 60085). S03 e S12 são regras práticas, e S10 é a corrente de placa.
- A frase "Três limites não vêm de norma: os de S08, S09 e S12", na seção 2 do relatório e do .docx, está imprecisa, porque S03 e S10 também não vêm de norma. Ela não foi corrigida, para não mexer no que já pode ter sido entregue, e o usuário foi avisado.
- Para ver a saída com acentos e Ω, redirecione pelo `cmd`, porque o script grava em UTF-8: `cmd /c "python testes.py > <scratchpad>\saida.txt"`. O redirecionamento do PowerShell estraga os caracteres.

### Ainda fora da pasta

Os scripts da Unidade 6 (pp. 5–8). Os dois primeiros leem uma imagem salva na mesma pasta do script. O resumo tem um script único que reproduz os seis.

| Script | O que faz |
|---|---|
| `OpenCV_S6.py` | Mostra a imagem original, a suavizada e a realçada |
| `OpenCV2_S6.py` | Rotação, redimensionamento, escala de cinza e equalização |
| `OpenCV3_S6.py` | Limiarização |
| `OpenCV4_S6.py` | Segmentação por k-means |
| `OpenCV5_S6.py` | Descritor HOG |
| `OpenCV6_S6.py` | Pontos de interesse com SIFT |

## Ambiente Python

A disciplina usa o Spyder pelo Anaconda (Unidade 3, p. 2). O "python 3.1 (ou superior)" do PDF deve ser 3.10. A Unidade 8 sugere Jupyter. Há dois Pythons na máquina. O do Anaconda tem tudo o que a disciplina usa, e o do PATH serve para ler os PDFs (pypdf):

| Interpretador | Tem | Não tem |
|---|---|---|
| `python` do PATH (3.14, Microsoft Store) | scikit-learn 1.8, pandas 3.0, numpy, matplotlib, jupyter, pypdf, python-docx | OpenCV, scikit-image, TensorFlow, openpyxl |
| `$env:USERPROFILE\anaconda3\python.exe` (3.13; nem ele nem o `conda` estão no PATH) | Spyder 6.1, TensorFlow 2.21, OpenCV 5.0, scikit-image 0.25, scikit-learn 1.7, pandas 2.3, numpy 2.3, openpyxl, jupyter | pypdf |

- O OpenCV (`cv2`) é exigido pelos scripts da Unidade 6 e pela somativa da Unidade 8. Ele foi instalado no Anaconda em 2026-11-04 com `pip install opencv-python`, como manda a Unidade 6 (p. 5).
  - A instalação só acrescentou o `opencv-python` 5.0.0.93. O numpy 2.3.5 já atendia ao requisito, e os outros pacotes continuaram importando.
  - É a versão com suporte a janelas (Win32 UI), então o `cv2.imshow` funciona no Spyder.
  - Antes de instalar outro pacote com pip no Anaconda, rode `pip install --dry-run` para ver se ele trocaria o numpy ou outro pacote do conda.
- No OpenCV 5.0, testado no Anaconda com o script do resumo:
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
- **Metodologias (Unidade 7, pp. 9–10):** o PDF dá uma ou duas frases ao ágil, ao modelo V e ao DevOps, e não cita o MLOps. A seção "As metodologias em detalhe" do resumo é toda nota. O workflow do GitHub Actions mostrado no chat ficou fora do resumo, porque não pôde ser testado.

## Atividade somativa da Unidade 8

O PDF não traz o enunciado, só estas diretrizes (pp. 7–9):

- O tema é IA e processamento de imagens na **manutenção industrial**. Primeiro, liste as etapas do projeto e defina o escopo de cada componente.
- Implemente integrando técnicas de todo o curso, não só desta disciplina.
- Teste cada componente isoladamente antes de integrá-los.
- Apresente e discuta os resultados, os benefícios e os desafios.
- Discuta privacidade, viés algorítmico, impacto socioeconômico e ambiental e inclusão digital.

O fluxo de exemplo da p. 5 é: sensores IoT → pré-processamento com OpenCV → modelo em TensorFlow → implantação em nuvem.
