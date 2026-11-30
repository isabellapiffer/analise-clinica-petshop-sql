# Análise de oportunidades perdidas: pet shop com clínica veterinária

> Dados fictícios, gerados para estudo. Nomes de pessoas e animais são inventados.
> Os nomes dos produtos são marcas reais do mercado pet brasileiro, mas preços e vendas são inventados.

## O problema de negócio

Um pet shop de bairro tem três frentes no mesmo endereço: **banho e tosa**, **loja/farmácia** e
**clínica veterinária** (veterinários Bruna, Pedro e João).

O banho e tosa vai bem: atende cerca de 300 animais por mês e cresceu de 2024 para 2025.
A clínica não acompanhou. O faturamento ficou parado e o ticket médio (valor médio gasto por cliente)
não sobe. A dona desconfia que muitos animais passam pelo banho toda semana e nunca entram no
consultório.

**Pergunta principal:** quanto dinheiro a clínica está deixando de ganhar com clientes que já
frequentam o pet shop, e o que fazer para recuperar esse valor?

## Perguntas para a análise

1. Quantos animais do banho e tosa também são clientes da clínica? E de 2024 para 2025, isso mudou?
2. Quantos animais do banho e tosa estão sem vacina registrada nos últimos 12 meses?
3. Quantos animais do banho e tosa nunca compraram antiparasitário na loja?
4. Quantos cães compram remédio para coceira (Apoquel, Zenrelia, Numelvi) ou shampoo dermatológico,
   mas nunca passaram em consulta? Quantos poderiam usar Cytopoint na clínica?
5. Quantos animais idosos de porte grande compram suplemento articular, mas não fazem Librela/Solensia?
6. Quanto cada uma dessas oportunidades vale em reais por ano (usando os preços das tabelas)?
7. Cães x gatos: qual espécie a clínica atende melhor?

## Período

De 01/01/2024 a 31/12/2025, para comparar um ano com o outro.

## Pastas

| Pasta | Para que serve |
|---|---|
| `dados/bruto/` | Dados **com problemas de propósito**, para você tratar (padronizar textos, achar duplicados, valores faltando etc.). É por aqui que você começa. |
| `dados/limpo/` | Gabarito: os mesmos dados já tratados. Use só para conferir o seu tratamento. |
| `scripts/gerar_dados.py` | Gera as duas versões. **O final dele lista todos os problemas da versão bruta (spoiler).** |
| `scripts/conferir_dados.py` | Confere se o gabarito está coerente. |

Cada pasta tem `clinica_pet.xlsx` (uma aba por tabela, para olhar no Excel) e `csv/` (um arquivo por
tabela, para importar no MySQL; o assistente de importação do MySQL Workbench lê CSV, não lê .xlsx).

## Tabelas

| Tabela | Uma linha é | Liga com |
|---|---|---|
| `tutores` | um dono | |
| `animais` | um animal | `id_tutor` |
| `servicos_banho_tosa` | um serviço com preço por porte | |
| `atendimentos_banho_tosa` | um banho/tosa feito | `id_animal`, `id_servico` |
| `produtos` | um produto da loja ou da clínica | |
| `vendas` | uma compra na loja | `id_tutor`, `id_animal` (vazios quando o cliente não é cadastrado) |
| `itens_venda` | um produto dentro de uma compra | `id_venda`, `id_produto` |
| `veterinarios` | um veterinário | |
| `servicos_clinica` | um serviço da clínica com preço | |
| `atendimentos_clinica` | um atendimento na clínica | `id_animal`, `id_veterinario`, `id_servico_clinica`, `id_produto` (vacina ou medicamento aplicado) |

Observações:
- `modalidade` no banho e tosa: **Plano** (pacote mensal, 15% de desconto) ou **Avulso**.
- `porte`: P, M, G, GG.
- `area` em produtos: Dermatologia, Articular, Parasitas, Infecção, Gastrointestinal,
  Dor e inflamação, Prevenção, Nutrição.
- `valor_total` na clínica = preço do serviço + preço do produto aplicado (se houver).
- Numelvi foi lançado no Brasil em 2026; aqui ele aparece em 2024 e 2025 só porque os dados são fictícios.

## Como gerar de novo

```
python scripts/gerar_dados.py
python scripts/conferir_dados.py
```
