-- Consultas da loja (produtos e vendas), separadas da análise principal para uma versão futura do projeto

-- =====================================================
-- CADASTRO
-- =====================================================

-- 2. Quais produtos precisam de receita?
SELECT produtos.nome, produtos.precisa_receita
FROM produtos
WHERE precisa_receita = 'Sim';

-- 24. Quais produtos nunca foram vendidos na loja?
SELECT produtos.id_produto
FROM produtos
LEFT JOIN itens_venda ON produtos.id_produto = itens_venda.id_produto
WHERE itens_venda.quantidade IS NULL;

-- =====================================================
-- TRATAMENTO DOS DADOS (dados/bruto/csv/)
-- =====================================================

-- 14. Padronize a coluna especie na tabela produtos: Canina e Felina.
UPDATE produtos
SET especie = 'Canina'
WHERE especie = 'Cão' OR especie = 'CÃO' OR especie = 'cão' OR especie = 'Cachorro' OR especie = 'Canino';

UPDATE produtos
SET especie = 'Felina'
WHERE especie = 'Gato' OR especie = 'gato' OR especie = 'GATO' OR especie = 'felino' OR especie = 'Felino';

-- 18. Na tabela de itens de venda, algumas linhas estão com o valor_unitario negativo, o que não faz sentido para um preço. Quantas são?
SELECT COUNT(*)
FROM itens_venda
WHERE valor_unitario < 0;

-- 19. Corrija os valores negativos da coluna valor_unitario: os 35 preços estão certos, só vieram com o sinal de menos. Faça cada um deles virar positivo.
UPDATE itens_venda
SET valor_unitario = valor_unitario * -1
WHERE valor_unitario < 0;

-- 20. Na tabela de itens de venda, algumas linhas estão com a quantidade igual a 0. Não faz sentido vender zero unidades de um produto. Quantas são?
SELECT COUNT(*)
FROM itens_venda
WHERE quantidade = 0;

-- 21. Não dá para saber qual era a quantidade certa nessas 35 linhas. Apague da tabela os itens de venda com quantidade igual a 0.
DELETE FROM itens_venda
WHERE quantidade = 0;
