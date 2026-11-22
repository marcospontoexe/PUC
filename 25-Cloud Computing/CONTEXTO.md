# CONTEXTO DA SESSÃO

- **Última atualização:** 2026-11-22 20:03
- **Sessão nº:** 4
- **Status geral:** pronto para revisão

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
- Sessão 3: respondido o [questionário](questionario.docx) de 5 questões. O usuário pediu as respostas no chat, então o arquivo não foi alterado. Gabarito: 1-D, 2-D, 3-D, 4-D, 5-B (justificativas na seção 5).
- Sessão 3: a pedido do usuário, a regra de revisar todo conteúdo do começo ao fim antes de entregar entrou no [CLAUDE.md raiz](../../CLAUDE.md), que vale para todos os repositórios. Em 2026-11-04, ela foi movida para o [CLAUDE.md global do usuário](../../../../.claude/CLAUDE.md), que vale para todas as sessões.
- Sessão 4: o [resumo.md](resumo.md) foi revisado com a skill `criar-doc`:
  - introdução diz para quem é e o que o leitor consegue fazer; "Sumário" virou "Índice";
  - cada diagrama ganhou uma explicação de como lê-lo, e a Unidade 7 ganhou um diagrama do gateway com dois servidores;
  - tabelas de preço e do caso CrowdStrike ganharam linha `Fonte:` com a página, e as diferenças de preço têm a conta;
  - correções: preços por região estão na p. 11 (e não pp. 11–13), "quase o dobro" é na verdade cerca de 62% a mais, o banco do diagrama da p. 5 é "SQL Data Warehouse", "robusto" trocado por palavras concretas, comandos da Nota da Unidade 4 com IP de exemplo copiável.

## 3. Em andamento 🔧
- nenhum

## 4. Próximos passos (planejado) 📋
- Aguardar a revisão do usuário sobre o [resumo.md](resumo.md), a solução da [atividade 1](atividade%20forrmativa/atividade_1.md) e o gabarito do questionário.
- Se o usuário quiser o gabarito dentro do [questionario.docx](questionario.docx), refazer a edição: a cópia respondida ficou no scratchpad da sessão 3, que não persiste.
- Se o usuário trocar mais PDFs por versões completas, reler as imagens e atualizar o resumo.
- Possíveis extensões, só se o usuário pedir: um simulado com mais questões e um roteiro de prática no Azure.

## 5. Decisões e raciocínio 🧠
- O resumo segue a ordem do material e usa os exemplos do professor.
- Complementos que não estão nos PDFs (CaaS, BYOL, health probes, tags, comandos ssh/ping/telnet) ficam marcados como **Nota do resumo**.
- Nuvem híbrida: o cartão do glossário define como "nuvens públicas e privadas integradas"; o texto da unidade inclui também os servidores locais. O resumo registra as duas formas.
- O PDF antigo da Unidade 3 continua com o infográfico cortado na p. 20; a fonte das 15 perguntas é o PDF 3.1.
- Revisão da sessão 4: o negrito dos termos-chave foi mantido de propósito, porque ajuda a revisar; só foi cortado onde havia três ou mais por item. Os avisos do markdownlint que sobraram (`<details>`, títulos "Para fixar" repetidos, negrito como rótulo, estilo de tabela) são escolhas do resumo, não erros.
- Atividade 1: "em limite no orçamento" foi lido como **sem** limite, porque o enunciado continua com "o que tiver que ser contratado, será!". O provedor escolhido foi a Microsoft (Azure + Microsoft 365), pela identidade única, pela região no Brasil (LGPD e latência) e por ser o provedor usado no curso.
- Questionário:
  - Q1 D: a nuvem cobre quase toda a TI de uma empresa (Unidade 2).
  - Q2 D: mesmo com pressa, é preciso um levantamento mínimo antes de provisionar (Unidade 3).
  - Q3 D: a "dica de ouro" diz para nunca mudar o sizing do fornecedor sem a aprovação dele (Unidade 3).
  - Q4 D: serviços simples e independentes são o caso típico de FaaS; a A erra pelo "único e exclusivo" (Unidades 1 e 4).
  - Q5 B: o Aplicativo Web é PaaS e já vem pré-configurado (Unidade 4).

## 6. Estado do projeto / ambiente
- Pasta `25-Cloud Computing` dentro do repositório `PUC` (branch `main`). Contém 9 PDFs (8 unidades e o 3.1), o [questionario.docx](questionario.docx), a pasta [atividade forrmativa/](atividade%20forrmativa/), [CLAUDE.md](CLAUDE.md), [resumo.md](resumo.md) e este arquivo.
- O `git` não está no PATH; o usuário commita pelo GitHub Desktop.

## 7. Bloqueios e pendências ⚠️
- nenhum

## 8. Comandos úteis
- Extrair o texto de um PDF: veja o comando `pypdf` em [CLAUDE.md](CLAUDE.md#como-ler-os-pdfs).
- Infográfico com letra miúda: extrair a imagem embutida com `pypdf` (`page.images`), recortar e ampliar com o PIL (detalhes em [CLAUDE.md](CLAUDE.md#como-ler-os-pdfs)).

## 9. Como retomar
Leia este arquivo e o [CLAUDE.md](CLAUDE.md). Depois, pergunte ao usuário o que achou do [resumo.md](resumo.md), da [atividade 1](atividade%20forrmativa/atividade_1.md) e do gabarito do questionário, e siga a seção 4.
