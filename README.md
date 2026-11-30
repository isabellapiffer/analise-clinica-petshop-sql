# Banho e tosa x clínica veterinária: onde a clínica perde clientes

> Dados fictícios, gerados para estudo. Nomes de pessoas e animais são inventados.

## O problema

Um pet shop de bairro tem banho e tosa e uma clínica veterinária no mesmo endereço.
O banho e tosa cresceu de 2024 para 2025, e a clínica caiu. A suspeita é que muitos
animais tomam banho toda semana e nunca entram no consultório.

**Pergunta principal:** quanto a clínica deixa de ganhar com animais que já frequentam
o banho e tosa?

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

**Os dois juntos**
- Quantos clientes do banho também usam a clínica?
- Quantos clientes do banho estão sem vacina?
- Quantos clientes do banho estão sem check-up?
- Quanto isso vale em reais?

## Tabelas usadas

| Tabela | Uma linha é |
|---|---|
| `animais` | um animal (espécie, porte, idade) |
| `atendimentos_banho_tosa` | um banho ou tosa feito |
| `atendimentos_clinica` | um atendimento na clínica |
| `servicos_clinica` | um serviço da clínica e o preço |

## Tratamento dos dados (SQL)

Os dados de `dados/bruto/` vieram com problemas. O que foi corrigido:

- Espécie escrita de 9 jeitos (`Cão`, `CÃO`, `Cachorro`, `Canino`...): padronizada para `Canina` e `Felina`.
- Porte escrito por extenso (`Pequeno`, `médio`): padronizado para `P`, `M`, `G` e `GG`.
- Modalidade em maiúsculas (`AVULSO`, `PLANO`): padronizada para `Avulso` e `Plano`.
- 409 datas no formato `13/07/2024`: convertidas para `2024-07-13`.
- 17 atendimentos duplicados: removidos.
- 124 banhos sem valor: mantidos fora da soma do faturamento.

## Arquivos

| Arquivo | O que tem |
|---|---|
| `consultas.sql` | todas as consultas, com a pergunta em comentário |
| `dados/bruto/` | dados originais, com os problemas |
| `dados/limpo/` | versão de referência, para conferir o tratamento |
| `scripts/gerar_dados.py` | script que gerou os dados fictícios |
