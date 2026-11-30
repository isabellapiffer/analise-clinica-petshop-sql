# Colinha de SQL

```sql
SELECT tabela1.coluna, tabela2.coluna      -- o que eu quero ver
FROM tabela1                               -- tabela 1
JOIN tabela2                               -- tabela 2
ON tabela1.outra_id = tabela2.id           -- o que liga as duas
WHERE tabela.coluna = 'valor'              -- filtro (opcional)
GROUP BY coluna                            -- agrupa (opcional)
ORDER BY coluna;                           -- ordena (opcional)
```

## JOIN

- `ON`: liga as tabelas. Aqui sempre vão os ids, porque é o id que aparece nas duas tabelas (`id_servico_clinica`).
- `SELECT`: escolhe o que aparece no resultado. Pode ser qualquer coluna de qualquer uma das duas tabelas.

## ORDER BY

```sql
ORDER BY coluna         -- do menor para o maior (A→Z, 1→9)
ORDER BY coluna DESC    -- do maior para o menor (Z→A, 9→1)
```

## GROUP BY

Toda coluna do SELECT precisa estar no GROUP BY ou dentro de uma função. Se não estiver, o banco dá erro.

Quando usar:
- Só `COUNT(*)` no SELECT: devolve um número só, o total. Não precisa de GROUP BY.
- Uma coluna ao lado do `COUNT(*)`: devolve um número para cada valor da coluna. Essa coluna vai no GROUP BY.

```sql
SELECT COUNT(*)                                   -- total: 12437
FROM atendimentos_banho_tosa;

SELECT atendimentos_banho_tosa.modalidade, COUNT(*)  -- um número por modalidade
FROM atendimentos_banho_tosa
GROUP BY atendimentos_banho_tosa.modalidade;
```
