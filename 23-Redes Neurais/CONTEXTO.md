# CONTEXTO DA SESSÃO

- **Última atualização:** 2026-12-27 18:58
- **Sessão nº:** 7
- **Status geral:** pronto para revisão

> Este ficheiro é um **índice**. O detalhe de cada tópico está em [DOCS/](DOCS/), para não
> sobrecarregar a janela de contexto de quem só precisa saber onde as coisas estão.

## 1. Objetivo da tarefa

Estudar a disciplina **Redes Neurais** (PUCPR), com dois produtos: (a) o [Resumo.md](Resumo.md),
material de estudo aprofundado dos 8 PDFs da disciplina; (b) as atividades práticas, executadas de
verdade, com os modelos treinados e os resultados analisados.

## 2. Já feito ✅

| Tópico | Detalhe em | Estado |
|---|---|---|
| **Resumo de estudo** | [DOCS/resumo-estudo.md](DOCS/resumo-estudo.md) | unidades 01 a 06 aprofundadas; a **03 foi reorganizada por inteiro** (3.1 a 3.18); **07 e 08 ainda no nível básico**. **Revisado por inteiro com a skill `criar-doc`** na sessão 6 e de novo em 2026-12-27. **Sessão 7:** 24 figuras novas e explicações ampliadas nas unidades 1 e 2 (seções 1.1, 1.2, 1.5, 2.2, 2.3, 2.5 a 2.7 e 2.9 a 2.11) |
| **Atividade Somativa 1** (MLP × CNN, unidade 04) | [DOCS/atividade-1-mlp-cnn.md](DOCS/atividade-1-mlp-cnn.md) | **concluída**: relatório em [atividade_1/](atividade_1/), com o nome na capa |
| **Notebook de portfólio e post do LinkedIn** | [DOCS/notebook-e-linkedin.md](DOCS/notebook-e-linkedin.md) | prontos e executados |
| **Atividade da unidade 05** (RNC) | [DOCS/atividade-unidade-5-rnc.md](DOCS/atividade-unidade-5-rnc.md) | parâmetros ajustados e saídas analisadas; **relatório não montado** |
| **Atividade formativa da unidade 06** (RNT) | [DOCS/atividade-unidade-6-rnt.md](DOCS/atividade-unidade-6-rnt.md) | **concluída**: parâmetros ajustados e relatório entregue |
| **Atividade formativa da unidade 07** (RNC + RNT) | [DOCS/atividade-unidade-7.md](DOCS/atividade-unidade-7.md) | **concluída**: as duas partes ajustadas e relatório entregue |
| **Atividade Somativa 2** (unidade 08, RNC + RNT) | [DOCS/atividade-somativa-2.md](DOCS/atividade-somativa-2.md) | **concluída**: markdown e `.docx` entregues, com o nome na capa |
| **As 32 figuras do Resumo** (8 na raiz, 24 em [figuras/](figuras/)) | [DOCS/figuras.md](DOCS/figuras.md) | todas geradas, conferidas e inseridas |

## 3. Em andamento 🔧

Nada pela metade. O utilizador está **lendo o [Resumo.md](Resumo.md) em ordem** e manda as dúvidas de cada seção. A
leitura está na **2.7**: em 2026-12-27, às 18:56, a frase das "16 vezes mais íngreme (4²)" foi ajustada pelo próprio
utilizador (manter assim). A seguir vêm a 2.8 à 2.12; destas, a 2.9, a 2.10 e a 2.11 já foram ampliadas na sessão 7.

O último pedido foi **verificar o Resumo inteiro com a `criar-doc`**, e está concluído: nenhum erro de conta, link, citação ou
código; as lacunas de explicação foram preenchidas. Detalhe em [DOCS/resumo-estudo.md](DOCS/resumo-estudo.md),
"Verificação com a `criar-doc` (2026-12-27)".

Ajustes pedidos na leitura, já feitos (detalhe em [DOCS/resumo-estudo.md](DOCS/resumo-estudo.md), "Sessão 7"):

- 1.5: separa treinar com pixels embaralhados de só testar com eles.
- 2.6: explica as duas linhas da entropia cruzada binária e usa os mesmos números nas barras e na conta.
- 2.7: origem da fórmula da perda, figura do vale, primeiro passo do SGD conta por conta e respostas a três dúvidas
  (estrela em (0; 0), forma de tigela, três pesos).

O [rascunho.md](rascunho.md) guarda os pedidos do utilizador antes de irem para o chat. **Tudo o que está lá hoje já foi feito**,
inclusive a origem da equação da perda (2026-12-27) e o item da CNN com a `foto.png` (2026-09-22).

## 4. Próximos passos (planejado) 📋

1. **Ajustar o que o utilizador apontar** na leitura da unidade 2, a partir da 2.7 (ver seção 3).
2. **Aprofundar as unidades 07 e 08** no [Resumo.md](Resumo.md), no mesmo nível das unidades 02,
   03, 05 e 06. Ver o padrão em [DOCS/resumo-estudo.md](DOCS/resumo-estudo.md). Começar pela 8.2, que fala em salvar e
   carregar o modelo sem mostrar o código.
3. **Montar o relatório da atividade da unidade 05** (DOCX ou PDF, para o AVA). Todos os dados,
   tabelas e a figura já existem — ver [DOCS/atividade-unidade-5-rnc.md](DOCS/atividade-unidade-5-rnc.md).
4. **Decidir sobre `Resumo.md.bak`** (154 KB, na raiz).
5. Opcional: limpar a pasta duplicada `C:\RN\RN`, resquício da extração do `.rar`.

## 5. Decisões e raciocínio 🧠

Decisões que valem para o projeto inteiro. As específicas de cada tópico estão nos ficheiros de
[DOCS/](DOCS/).

- **O [Resumo.md](Resumo.md) é material teórico.** Ele **não** menciona a pasta [RNC/](RNC/), o
  `S5_RNC.py`, as bases de dados nem resultados de atividade. O utilizador removeu esse conteúdo
  de propósito. **Não reintroduzir sem pedido explícito.** Referências ao código das unidades 07/08
  que já estavam lá são aceitáveis.
- **O utilizador edita o Resumo entre um pedido e outro.** Rodar `git diff Resumo.md` antes de mexer e preservar
  essas mudanças. A preferência é por parágrafos curtos e listas. Uma frase da 2.7 foi tirada de propósito.
- **Dúvida do utilizador vira conteúdo do Resumo**, não só resposta no chat: conta com números, um passo por linha, e figura.
  Toda curva ou linha de um gráfico precisa ter o significado ou o valor escrito nela.
- **O utilizador vem removendo as ⭐ dos títulos** do Resumo. Não acrescentar estrelas em seções novas.
- **Todo número que entra no Resumo ou num relatório é conferido por script antes de ser escrito.**
  Vários dos achados mais importantes vieram de medir em vez de supor. Manter essa prática.
- **Em série temporal, comparar sempre com um preditor trivial.** Na atividade da unidade 06, a
  previsão ingênua ("amanhã = hoje") **bateu** a LSTM treinada nas três métricas. Um R² de 0,99
  isolado não demonstra aprendizado nenhum.
- **Toda figura é inspecionada renderizada antes de ser dada por pronta.** Em todas elas apareceram
  colisões de rótulo que só o olho pega. Ver [DOCS/figuras.md](DOCS/figuras.md).
- **Figuras novas do Resumo vão para [figuras/](figuras/)**, e os scripts delas para
  [DOCS/scripts-figuras/](DOCS/scripts-figuras/). As 8 antigas continuam na raiz, para não quebrar links.
- **O [Resumo.md](Resumo.md) usa CRLF.** Não editar com `sed -i` no Git Bash: ele troca o arquivo
  inteiro para LF, e o diff marca todas as linhas. Usar Python com `newline=''`.
- **Ao renumerar seções por script, textos autorais novos não podem passar pela função de correção
  de referências** — senão são remapeados duas vezes. Aconteceu na reorganização da unidade 03.
- **Nunca inventar o nome do utilizador.** O e-mail não é um nome verificável.
- **Ao montar um `.docx` a partir de um template cujo corpo é esvaziado, renumerar os `<wp:docPr>`
  das imagens** para ids altos. Sem isso o Word recusa o arquivo como "aparentemente corrompido" a
  partir da quarta imagem, enquanto o `python-docx` o abre sem reclamar. Receita e diagnóstico em
  [DOCS/atividade-somativa-2.md](DOCS/atividade-somativa-2.md).
- **Imprecisões dos materiais da disciplina são sinalizadas no Resumo**, por valor pedagógico. A lista
  completa está em [DOCS/resumo-estudo.md](DOCS/resumo-estudo.md).

## 6. Estado do projeto / ambiente

- **Diretório do projeto:** `c:\Users\marcos\Documents\GitHub\PUC\23-Redes Neurais`
  (o repositório git é a pasta-mãe, `...\GitHub\PUC`).
- **Python:** usar sempre `C:\Users\marcos\anaconda3\python.exe` (TensorFlow 2.21, Keras 3.15,
  scikit-learn, Pillow, matplotlib, pandas, `python-docx`). O `python` do PATH (Windows Store, 3.14)
  **não tem TensorFlow** — não usar para nada de redes neurais.
- **Git não está no PATH do PowerShell.** No Git Bash o `git` funciona. No PowerShell, usar o
  binário do GitHub Desktop:
  `C:\Users\marcos\AppData\Local\GitHubDesktop\app-3.6.5\resources\app\git\cmd\git.exe`
- **Node.js:** instalado em `C:\Program Files\nodejs` (conferido em 2026-12-24). O validador de paleta da skill
  `dataviz` roda direto; a versão em Python citada em [DOCS/figuras.md](DOCS/figuras.md) era de antes disso.
- **Git, estado real:** branch `main`. **O utilizador vem commitando o trabalho**; o último commit é `86b8050`
  (2026-12-26, com as primeiras figuras e os scripts da sessão 7). Pendentes em 2026-12-27: o `Resumo.md`,
  `figuras/` (3 PNGs novos e 2 alterados), 3 figuras da raiz com rótulo corrigido, `DOCS/` (com 3 scripts novos),
  `CONTEXTO.md` e o `rascunho.md`, que é do utilizador. O `Resumo.md` **depende** da pasta [figuras/](figuras/): commitar
  os dois juntos.
- **Fora do git** (seguindo a orientação das atividades): `C:\RN\` contém as 20 imagens PNG do
  MNIST, o `base_veiculos.csv` e as séries `serie_treinamento.csv` / `serie_teste.csv`.

## 7. Bloqueios e pendências ⚠️

- **Nenhum bloqueio técnico.**
- **Fora da última verificação do Resumo:** não foram repetidos os treinos por trás dos números da 1.2, da 1.5 e da 2.11, nem a
  renderização dos dois diagramas Mermaid (conferidos nas sessões 6 e 7, sem mudança desde então).
- **Scripts perdidos:** os geradores das 8 figuras antigas (as da raiz) viviam no scratchpad de outra
  sessão e não foram encontrados neste PC em 2026-12-24. As imagens estão intactas. Para mudar alguma, é
  preciso reescrever o script com os parâmetros de [DOCS/figuras.md](DOCS/figuras.md). Para trocar só um rótulo, basta
  o [rotulos_antigos.py](DOCS/scripts-figuras/rotulos_antigos.py).
- As 24 figuras da sessão 7 não têm esse problema: os scripts estão em
  [DOCS/scripts-figuras/](DOCS/scripts-figuras/).
- Os scripts de busca de parâmetros das atividades (nomes nos ficheiros de [DOCS/](DOCS/)) também não foram
  encontrados neste PC em 2026-12-24. Os resultados deles estão registados nesses ficheiros.
- `Resumo.md.bak` (154 KB) continua na raiz, backup da reorganização da unidade 03. Apagar ou manter.
- Os gráficos de treino dos 4 scripts da atividade 1 não foram salvos em arquivo (a execução usou
  backend `Agg`). Para tê-los, rodar no Spyder ou pedir para gerá-los.

## 8. Comandos úteis

```powershell
# rodar qualquer script da disciplina (sempre com o Python do Anaconda)
& "C:\Users\marcos\anaconda3\python.exe" "caminho\do\script.py"

# rodar sem abrir janela de gráfico (útil em terminal)
$env:MPLBACKEND = "Agg"

# as atividades já ajustadas
& "C:\Users\marcos\anaconda3\python.exe" "RNC\S5_RNC.py"
& "C:\Users\marcos\anaconda3\python.exe" "atividade formativa-s6\S6_RNT.py"

# regerar as figuras das unidades 1 e 2 (nome de função como argumento gera uma só)
& "C:\Users\marcos\anaconda3\python.exe" "DOCS\scripts-figuras\passo.py" neuronio

# checar o Resumo depois de editar: índice, links, tabelas, imagens, CRLF e linhas longas
& "C:\Users\marcos\anaconda3\python.exe" "DOCS\scripts-checagem\checa.py" Resumo.md .
# executar os trechos de código do Resumo (rodar com numpy e depois com keras)
& "C:\Users\marcos\anaconda3\python.exe" "DOCS\scripts-checagem\roda_trechos.py" Resumo.md numpy
# refazer as contas do Resumo que não dependem de treino, para comparar com o texto
& "C:\Users\marcos\anaconda3\python.exe" "DOCS\scripts-checagem\contas.py"
# conferir as citações do material nos PDFs: citacoes.py, na mesma pasta (só no Git Bash, por causa do pdftotext)

# git (não está no PATH do PowerShell)
$git = "C:\Users\marcos\AppData\Local\GitHubDesktop\app-3.6.5\resources\app\git\cmd\git.exe"
& $git -C "C:\Users\marcos\Documents\GitHub\PUC" status
```

Reabrir o Spyder (fluxo oficial da disciplina): Anaconda Navigator → aba Home → Launch.

## 9. Como retomar

Leia este ficheiro e abra **apenas** o ficheiro de [DOCS/](DOCS/) correspondente ao que for pedido;
não é preciso ler todos.

O caminho mais provável é o **passo 1 da seção 4**: responder às próximas dúvidas da leitura da unidade 2 e levá-las
para o [Resumo.md](Resumo.md). Terminada a leitura, vem o **passo 2**: aprofundar as unidades 07 e 08, que continuam
no nível básico. Das atividades, só falta montar o relatório da unidade 05 (passo 3).

O roteiro que funcionou nas quatro atividades práticas — ler o enunciado, rodar o código como está,
diagnosticar, buscar parâmetros por varredura com semente fixa e critério declarado antes de ver os
números, comparar com um preditor trivial, e só então escrever o relatório — está documentado em
[DOCS/atividade-unidade-6-rnt.md](DOCS/atividade-unidade-6-rnt.md) e
[DOCS/atividade-somativa-2.md](DOCS/atividade-somativa-2.md).
