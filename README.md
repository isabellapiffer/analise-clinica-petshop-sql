# Banho e tosa x clínica veterinária: onde a clínica perde clientes

> Dados fictícios, gerados para estudo. Nomes de pessoas e animais são inventados.

## O problema

Um pet shop de bairro tem banho e tosa e uma clínica veterinária no mesmo endereço.
O banho e tosa cresceu de 2024 para 2025, e a clínica caiu. A suspeita é que muitos
animais tomam banho toda semana e nunca entram no consultório.

**Pergunta principal:** quanto a clínica deixa de faturar com os animais que frequentam
o banho e tosa, mas não usam os serviços veterinários? E quais serviços esses animais
deixam de fazer?

Período analisado: 01/01/2024 a 31/12/2025.

## Perguntas de negócio

**Clínica**
- Quantos clientes novos chegaram em 2025?
- Quem veio em 2024 e não voltou em 2025?
- Quantos atendimentos, vacinações e quanto faturamento em cada ano?
- Quantos cães e quantos gatos são atendidos?

**Banho e tosa**
- Quantos clientes novos chegaram em 2025?
- Quem veio em 2024 e não voltou em 2025?
- Quantos banhos e quanto faturamento em cada ano?
- Quantos são Avulso e quantos são Plano?
- Qual o porte e a espécie dos animais?

**Integração entre banho e tosa e clínica**
- Qual a proporção de animais do banho e tosa que também são atendidos na clínica?
- Quantos animais do banho e tosa estão com a vacinação em atraso?
- Quantos não fizeram consulta de rotina (check-up) no ano?
- Qual a receita potencial que esses animais representam para a clínica?

## Tabelas usadas

| Tabela | Uma linha é |
|---|---|
| `animais` | um animal (espécie, porte, idade) |
| `atendimentos_banho_tosa` | um banho ou tosa feito |
| `atendimentos_clinica` | um atendimento na clínica |
| `servicos_clinica` | um serviço da clínica e o preço |

## Tratamento dos dados

A base original (`dados/bruto/`) tinha inconsistências de padronização, formato e
duplicidade. Todo o tratamento foi feito em SQL:

| Problema encontrado | Tratamento |
|---|---|
| Espécie registrada de 9 formas (`Cão`, `CÃO`, `Cachorro`, `Canino`...) | padronizada em `Canina` e `Felina` |
| Porte por extenso e abreviado (`Pequeno`, `P`, `médio`) | padronizado em `P`, `M`, `G` e `GG` |
| Modalidade com variação de maiúsculas (`AVULSO`, `Avulso`) | padronizada em `Avulso` e `Plano` |
| 409 datas no formato `dd/mm/aaaa` | convertidas para `aaaa-mm-dd` |
| 17 atendimentos duplicados | removidos |
| 124 banhos sem valor registrado | excluídos do cálculo de faturamento |

## Arquivos

| Arquivo | O que tem |
|---|---|
| `consultas.sql` | todas as consultas, com a pergunta em comentário |
| `dados/bruto/` | dados originais, com os problemas |
| `dados/limpo/` | versão de referência, para conferir o tratamento |
| `scripts/gerar_dados.py` | script que gerou os dados fictícios |
