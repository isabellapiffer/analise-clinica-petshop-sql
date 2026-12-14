# Análise de oportunidades: banho e tosa x clínica veterinária

> Dados fictícios, gerados por script para estudo.

## Resumo

A **Vila Pet** é um pet shop de bairro com banho e tosa e clínica veterinária integrados no mesmo endereço.
Funciona há cerca de 4 anos, mas só passou a registrar os atendimentos de forma organizada há 2 anos, o que
permite comparar 2024 com 2025.

Nesse período, o banho e tosa cresceu em atendimentos e em faturamento, mas a clínica não acompanhou esse
crescimento: seu faturamento recuou 6,7%. Dos **422 animais** que tomaram banho em 2025, só **87** (21%)
passaram pela clínica no mesmo ano. Em 2024 eram 102 de 385 (26%).

Se os animais do banho e tosa que não tomaram a vacina antirrábica na clínica em 2025 fizessem essa vacina, e os
que não passaram por consulta em 2025 fizessem uma consulta, a clínica teria **R$ 83.880** a mais de faturamento,
só com quem já é cliente do pet shop.

## O problema de negócio

O banho e tosa atende cerca de 300 animais por mês. A clínica (veterinários Bruna, Pedro e João) não
acompanhou esse crescimento. A dona desconfia que muitos animais passam pelo banho toda semana e nunca
entram no consultório.

**Pergunta principal:** quanto a clínica veterinária deixa de faturar com quem já é cliente do banho e
tosa, e o que fazer para trazer esses clientes para a clínica?

Período analisado: 01/01/2024 a 31/12/2025.

## O que eu fiz

1. **Carreguei os dados no MySQL** com o script [`scripts/importar_mysql.sql`](scripts/importar_mysql.sql).
2. **Tratei os dados brutos**, que vieram com alguns problemas:
   - padronização de textos (modalidade, espécie e porte escritos de formas diferentes);
   - correção de nomes de tutores (espaços sobrando, letras maiúsculas e minúsculas);
   - padronização de datas para o formato ano-mês-dia;
   - remoção de atendimentos duplicados;
   - identificação de atendimentos sem valor.
3. **Respondi às perguntas de negócio** com `JOIN`, `LEFT JOIN`, `GROUP BY`, `HAVING`, `COUNT(DISTINCT)`
   e funções de data.

Todas as consultas estão em [`consultas.sql`](consultas.sql), com a pergunta em cima de cada uma.

## Resultados

### A clínica não acompanhou o crescimento do banho e tosa

| | 2024 | 2025 | Variação |
|---|---|---|---|
| Banhos realizados | 5.809 | 6.616 | +13,9% |
| Animais atendidos no banho e tosa | 385 | 422 | +9,6% |
| Faturamento do banho e tosa* | R$ 464.134 | R$ 527.467 | +13,6% |
| Atendimentos na clínica | 922 | 867 | −6,0% |
| Animais atendidos na clínica | 161 | 139 | −13,7% |
| Faturamento da clínica | R$ 155.840 | R$ 145.370 | −6,7% |
| Vacinações | 287 | 264 | −8,0% |

\* 124 banhos vieram sem valor (64 em 2024 e 60 em 2025) e ficaram fora da soma. O faturamento real é um pouco maior.

Em 2025, 61 animais fizeram banho pela primeira vez, mas só 14 foram à clínica pela primeira vez.
E 36 animais atendidos na clínica em 2024 não voltaram em 2025.

### Quem está no banho e tosa não chega na clínica

| Animais do banho e tosa | 2024 | 2025 |
|---|---|---|
| Total | 385 | 422 |
| Passaram pela clínica no mesmo ano | 102 (26%) | 87 (21%) |
| Não passaram pela clínica no mesmo ano | 283 (74%) | 335 (79%) |

| Em 2025 (422 animais) | Quantidade | % |
|---|---|---|
| Não tomaram a vacina antirrábica na clínica em 2025 | 351 | 83% |
| Não passaram por uma consulta em 2025 | 349 | 83% |

### Quanto isso vale

| Oportunidade | Conta | Valor |
|---|---|---|
| Vacina antirrábica | 351 animais × R$ 60 | R$ 21.060 |
| Consulta | 349 animais × R$ 180 | R$ 62.820 |
| **Total** | | **R$ 83.880** |

Na vacinação, foi somado somente o valor da vacina antirrábica (R$ 60), por ser a única vacina obrigatória em
todo o território brasileiro. As outras vacinas, como a polivalente, também são importantes para a saúde do
animal, e incluí-las aumentaria esse valor.

### Cães e gatos

Em 2024 e 2025, o banho e tosa atendeu 402 cães e 44 gatos. A clínica atendeu 119 cães e 56 gatos. Gatos são 10% dos
animais do banho, mas 32% dos animais da clínica.

## Recomendações

1. **Lembrete de vacina no banho e tosa.** Na hora de agendar ou entregar o animal, a equipe confere se a
   vacina está em dia e lembra o tutor de que há veterinários no mesmo local para atender.
2. **Avaliações sem custo a partir do banho e tosa.** A equipe do banho já olha o animal de perto. Quando
   o animal não é castrado, oferecer uma avaliação de castração. Quando há tártaro, oferecer uma avaliação
   de profilaxia dentária. As duas avaliações sem custo levam o tutor até o consultório.
3. **Consulta a cada 6 meses para animais idosos.** Dos animais com 8 anos ou mais que tomaram banho em 2025,
   99 nunca passaram por uma consulta.
4. **Analisar o feedback dos clientes da clínica.** Monitorar os comentários no Google e enviar uma mensagem
   de pós-venda após cada atendimento, para identificar problemas e pontos de melhoria e também reconhecer o
   que os clientes elogiam.
5. **Padronizar o atendimento de toda a equipe.** Definir um padrão de atendimento e realizar treinamentos com
   todos da equipe. Para o banho e tosa, os veterinários orientam banhistas e tosadores sobre sinais que não são
   normais (aumento de volume, língua arroxeada, dor ao manipular as patas, entre outros), para que o tutor seja
   avisado e uma consulta seja sugerida.
6. **Indicação do banho e tosa pela clínica.** Assim como o banho e tosa lembra o tutor da clínica, a clínica
   lembra o tutor do banho e tosa. Os veterinários indicam o banho medicamentoso para animais com alterações
   dermatológicas. Para tutores de gatos, a clínica informa que o serviço existe, caso o animal precise.

## Estrutura do projeto

| Arquivo / pasta | Para que serve |
|---|---|
| `consultas.sql` | Consultas do tratamento dos dados e das perguntas de negócio. |
| `scripts/importar_mysql.sql` | Cria o banco `clinica_pet` no MySQL com os dados brutos. |
| `dados/bruto/` | Dados originais, ponto de partida do tratamento. |
| `dados/limpo/` | Gabarito com os dados já tratados, usado para conferir o tratamento. |

## Tabelas usadas

| Tabela | Uma linha é | Liga com |
|---|---|---|
| `tutores` | um dono | |
| `animais` | um animal | `id_tutor` |
| `servicos_banho_tosa` | um serviço com preço por porte | |
| `atendimentos_banho_tosa` | um banho ou tosa realizado | `id_animal`, `id_servico` |
| `veterinarios` | um veterinário | |
| `servicos_clinica` | um serviço da clínica com preço | |
| `atendimentos_clinica` | um atendimento na clínica | `id_animal`, `id_veterinario`, `id_servico_clinica` |

## Ferramentas

MySQL 8 e MySQL Workbench.
