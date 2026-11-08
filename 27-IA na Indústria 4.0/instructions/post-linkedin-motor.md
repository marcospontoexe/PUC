# Post do LinkedIn: sistema especialista do motor

Texto e imagem em inglês para publicar no LinkedIn sobre a atividade somativa da Unidade 4 da disciplina IA na Indústria 4.0, do curso de Inteligência Artificial Aplicada da PUCPR. O texto segue o tom dos posts anteriores do autor: abre com uma afirmação direta, usa um exemplo concreto e diz onde o trabalho é limitado. A última seção mostra de onde vem cada número citado, para o autor conferir antes de publicar.

## Texto do post

```text
A hot motor doesn't tell you what's wrong with it.

Take a stator winding above 140 °C. Voltage unbalanced between phases: the problem is the supply. Voltage fine, current above nominal: overload. Voltage fine, current normal: the cooling. The thermometer reads the same in all three cases and the repair is completely different.

That's the kind of logic inside an expert system I built to diagnose a 30 kW three-phase induction motor. It was my assignment for the AI in Industry 4.0 course, in the Applied AI program at PUCPR.

There's no machine learning in it. It's 13 symptoms, 7 faults and 19 IF-THEN rules in a JSON file, read by an inference engine in plain Python. You can change a limit without touching the code, and every diagnosis shows the rule that produced it.

In a real plant you never have every reading at once. Insulation resistance needs the motor stopped, and someone has to look at the vibration spectrum. So each symptom can be present, absent or unknown. With high radial vibration at running speed and no axial reading, the system won't pick between unbalance and misalignment. It tells you to go measure axial vibration.

All 13 test cases pass, but I wrote them from the same rules, so that only shows the code does what the rules say. Whether the rules hold on a real motor is a different question. The vibration, voltage unbalance and insulation limits come from standards (ISO 10816-3, NEMA MG 1, IEEE 43). A few are rules of thumb or numbers I picked, like the 140 °C up there, and those would need tuning against manufacturer data.

Code and report: https://github.com/marcospontoexe/PUC/tree/main/27-IA%20na%20Ind%C3%BAstria%204.0/Atividade_somativa_1
```

## Imagem

![Fluxo que separa três causas de um enrolamento quente](post-linkedin-motor.png)

O arquivo é o [post-linkedin-motor.png](post-linkedin-motor.png), de 1200 × 1200 px. Leia a imagem de cima para baixo: o sintoma do enrolamento quente se divide em três condições de tensão e corrente, e cada condição leva a um diagnóstico e ao que fazer.

## Origem do que o post afirma

Cada linha liga uma afirmação do post ou da imagem ao lugar do projeto de onde ela saiu. Os valores foram conferidos em 2026-11-08, com um script que leu a base e rodou de novo os casos de teste.

| Afirmação | Origem |
|---|---|
| Motor de 30 kW | Campo `equipamento` de [base_conhecimento.json](../Atividade_somativa_1/base_conhecimento.json) |
| 13 sintomas, 7 falhas e 19 regras | Contagem das seções `sintomas`, `diagnosticos` e `regras` da base |
| Enrolamento acima de 140 °C | Sintoma S09. É um valor adotado no trabalho, 15 °C abaixo do limite de 155 °C da classe F |
| As três causas do enrolamento quente | Regras R08, R06 e R07 da base, confirmadas pelos casos T08, T06 e T07 de [testes.py](../Atividade_somativa_1/testes.py) |
| Desequilíbrio de tensão acima de 1 % | Sintoma S11, com base na NEMA MG 1 |
| O que fazer em cada caso (imagem) | Ações A7, A5 e A6 da base, resumidas e traduzidas |
| Sem leitura axial, o sistema não escolhe e pede a medição | Caso T13: nenhum diagnóstico confirmado e hipóteses D2 (R03) e D3 (R05), as duas dependendo de `vib_axial` |
| Os 13 casos de teste passam | Saída de `python testes.py`: "13 de 13 passaram" |
| Limites que vêm de norma | S01 e S02 (ISO 10816-3), S11 (NEMA MG 1) e S13 (IEEE 43) |
| Limites que são regra prática ou valor escolhido | S03 e S12 (regras práticas), S08 e S09 (valores adotados) |
| Curso de IA Aplicada da PUCPR | Pedido do autor e seção de formação do perfil dele no LinkedIn: "Tecnologia em inteligência artificial aplicada" |
| Link do código e do relatório | Testado em 2026-11-08: a pasta, o código, a base e o `relatorio.md` responderam com status 200 no GitHub |

Fonte: [base_conhecimento.json](../Atividade_somativa_1/base_conhecimento.json) e [testes.py](../Atividade_somativa_1/testes.py), da pasta [Atividade_somativa_1/](../Atividade_somativa_1/) — leitura direta da base e nova execução dos casos de teste.
