-- Consultas sobre os dados do pet shop com clínica veterinária

-- =====================================================
-- TRATAMENTO DOS DADOS (dados/bruto/csv/)
-- =====================================================

-- 11. Na tabela de atendimentos de banho e tosa, a coluna modalidade deveria ter só dois valores: Plano e Avulso. Quais valores diferentes aparecem nessa coluna e quantas linhas tem cada um?
SELECT atendimentos_banho_tosa.modalidade, COUNT(*)
FROM atendimentos_banho_tosa
GROUP BY atendimentos_banho_tosa.modalidade;

-- 12. Corrija a coluna modalidade: onde estiver AVULSO, troque por Avulso. Onde estiver PLANO, troque por Plano.
UPDATE atendimentos_banho_tosa
SET modalidade = 'Avulso'
WHERE modalidade = 'AVULSO' OR modalidade = 'avulso';

UPDATE atendimentos_banho_tosa
SET modalidade = 'Plano'
WHERE modalidade = 'PLANO' OR modalidade = 'plano';

-- 13. Na tabela de animais, a coluna especie deveria ter só dois valores: Cão e Gato. Quais valores diferentes aparecem nessa coluna e quantas linhas tem cada um?
SELECT animais.especie, COUNT(*)
FROM animais
GROUP BY animais.especie;

-- 14. Padronize a coluna especie na tabela animais: Canina e Felina.
UPDATE animais
SET especie = 'Canina'
WHERE especie = 'Cão' OR especie = 'CÃO' OR especie = 'cão' OR especie = 'Cachorro' OR especie = 'Canino';

UPDATE animais
SET especie = 'Felina'
WHERE especie = 'Gato' OR especie = 'gato' OR especie = 'GATO' OR especie = 'felino' OR especie = 'Felino';

-- 15. Na tabela de animais, a coluna porte deveria ter só quatro valores: P, M, G e GG. Quais valores diferentes aparecem nessa coluna e quantas linhas tem cada um?
SELECT animais.porte, COUNT(*)
FROM animais
GROUP BY porte;

-- 16. Padronize a coluna porte da tabela animais: P, M, G e GG.
UPDATE animais
SET porte = 'P'
WHERE porte = 'p' OR porte = 'Pequeno' OR porte = 'pequeno';

UPDATE animais
SET porte = 'M'
WHERE porte = 'm' OR porte = 'Médio' OR porte = 'médio';

UPDATE animais
SET porte = 'G'
WHERE porte = 'g' OR porte = 'Grande' OR porte = 'grande';

UPDATE animais
SET porte = 'GG'
WHERE porte = 'gg' OR porte = 'Gigante' OR porte = 'gigante';

-- 17. Na tabela de atendimentos de banho e tosa, algumas linhas estão com a coluna valor vazia. Quantas são?
SELECT COUNT(*)
FROM atendimentos_banho_tosa
WHERE valor IS NULL;

-- 22. Investigue a tabela de tutores e encontre os problemas dos dados. Para cada problema, escreva a consulta que mostra ele.
-- Problema: bairros escritos de jeitos diferentes
SELECT tutores.bairro, COUNT(*)
FROM tutores
GROUP BY tutores.bairro;

-- Correção: bairros em maiúsculas
UPDATE tutores
SET bairro = 'Jardim América'
WHERE bairro = 'JARDIM AMÉRICA';

UPDATE tutores
SET bairro = 'Jardim das Flores'
WHERE bairro = 'JARDIM DAS FLORES';

UPDATE tutores
SET bairro = 'Parque Industrial'
WHERE bairro = 'PARQUE INDUSTRIAL';

UPDATE tutores
SET bairro = 'Santa Cruz'
WHERE bairro = 'SANTA CRUZ';

UPDATE tutores
SET bairro = 'Vila Nova'
WHERE bairro = 'VILA NOVA';

UPDATE tutores
SET bairro = 'Vila Rica'
WHERE bairro = 'VILA RICA';

-- 23. A tabela de tutores ainda tem problemas em outras colunas. O bairro já foi corrigido, e a data está certa. Investigue as colunas que sobraram e encontre os problemas.
-- Problema: nomes com espaço sobrando no começo ou no fim
SELECT tutores.nome
FROM tutores
WHERE tutores.nome <> TRIM(tutores.nome);

-- Correção: tirar os espaços sobrando dos nomes
UPDATE tutores
SET nome = TRIM(nome)
WHERE nome <> TRIM(nome);

-- Correção: nomes todos em maiúsculas ou todos em minúsculas
UPDATE tutores
SET nome = 'Natália Cardoso'
WHERE nome = 'natália cardoso';

UPDATE tutores
SET nome = 'Daniel Souza'
WHERE nome = 'DANIEL SOUZA';

UPDATE tutores
SET nome = 'Daniel Ferreira'
WHERE nome = 'DANIEL FERREIRA';

UPDATE tutores
SET nome = 'Gustavo Lima'
WHERE nome = 'gustavo lima';

UPDATE tutores
SET nome = 'Débora Ribeiro'
WHERE nome = 'DÉBORA RIBEIRO';

UPDATE tutores
SET nome = 'Daniel Freitas'
WHERE nome = 'daniel freitas';

UPDATE tutores
SET nome = 'Jorge Santos'
WHERE nome = 'jorge santos';

UPDATE tutores
SET nome = 'Rodrigo Martins'
WHERE nome = 'rodrigo martins';

UPDATE tutores
SET nome = 'William Santos'
WHERE nome = 'william santos';

UPDATE tutores
SET nome = 'Gustavo Araújo'
WHERE nome = 'GUSTAVO ARAÚJO';

UPDATE tutores
SET nome = 'Caio Cardoso'
WHERE nome = 'caio cardoso';

UPDATE tutores
SET nome = 'Ana Freitas'
WHERE nome = 'ana freitas';

UPDATE tutores
SET nome = 'Renato Almeida'
WHERE nome = 'RENATO ALMEIDA';

-- Problema: tutores cadastrados duas vezes (linhas idênticas, com o mesmo id_tutor)
SELECT id_tutor, COUNT(*)
FROM tutores
GROUP BY id_tutor
HAVING COUNT(*) > 1;

-- Correção: deixar uma cópia de cada tutor
CREATE TABLE tutores_sem_repeticao AS SELECT DISTINCT * FROM tutores;
DROP TABLE tutores;
ALTER TABLE tutores_sem_repeticao RENAME TO tutores;

-- =====================================================
-- TRATAMENTO: ATENDIMENTOS (banho e tosa e clínica)
-- =====================================================

-- 26. Algumas datas vieram como 13/07/2024 em vez de 2024-07-13 (ano-mês-dia). Encontre e padronize essas datas nas duas tabelas de atendimento.
SELECT COUNT(*)
FROM atendimentos_banho_tosa
WHERE data LIKE '%/%';

UPDATE atendimentos_banho_tosa
SET data = STR_TO_DATE(data, '%d/%m/%Y')
WHERE data LIKE '%/%';

SELECT COUNT(*)
FROM atendimentos_clinica
WHERE data LIKE '%/%';

UPDATE atendimentos_clinica
SET data = STR_TO_DATE(data, '%d/%m/%Y')
WHERE data LIKE '%/%';

-- 27. Algumas linhas das tabelas de atendimento estão repetidas (cópias idênticas, com o mesmo id_atendimento). Encontre e remova as repetidas.
SELECT id_atendimento, COUNT(*)
FROM atendimentos_banho_tosa
GROUP BY id_atendimento
HAVING COUNT(*) > 1;

CREATE TABLE banho_sem_repeticao AS SELECT DISTINCT * FROM atendimentos_banho_tosa;
DROP TABLE atendimentos_banho_tosa;
ALTER TABLE banho_sem_repeticao RENAME TO atendimentos_banho_tosa;

SELECT id_atendimento, COUNT(*)
FROM atendimentos_clinica
GROUP BY id_atendimento
HAVING COUNT(*) > 1;

CREATE TABLE atendimentos_sem_repeticao AS SELECT DISTINCT * FROM atendimentos_clinica;
DROP TABLE atendimentos_clinica;
ALTER TABLE atendimentos_sem_repeticao RENAME TO atendimentos_clinica;

-- =====================================================
-- CADASTRO
-- =====================================================

-- 3. Quantos animais são cães e quantos são gatos?
SELECT animais.especie, COUNT(*)
FROM animais
GROUP BY especie;

-- 4. Quantos tutores moram em cada bairro?
SELECT tutores.bairro, COUNT(*)
FROM tutores
GROUP BY bairro;

-- 5. Liste cada animal com o nome do tutor.
SELECT animais.nome AS animal, tutores.nome AS tutor
FROM tutores
JOIN animais ON tutores.id_tutor = animais.id_tutor;

-- =====================================================
-- BANHO E TOSA
-- =====================================================

-- 1. Quais são os serviços de banho e tosa e o preço de cada um, do mais caro para o mais barato?
SELECT servicos_banho_tosa.servico, servicos_banho_tosa.preco
FROM servicos_banho_tosa
ORDER BY preco DESC;

-- 8. Quanto o banho e tosa faturou em cada modalidade (Plano ou Avulso)?
SELECT atendimentos_banho_tosa.modalidade, SUM(atendimentos_banho_tosa.valor)
FROM atendimentos_banho_tosa
GROUP BY atendimentos_banho_tosa.modalidade;

-- 10. Quais são os 10 animais que mais vieram ao banho e tosa?
SELECT animais.id_animal, animais.nome, COUNT(*)
FROM animais
JOIN atendimentos_banho_tosa ON animais.id_animal = atendimentos_banho_tosa.id_animal
GROUP BY animais.id_animal, animais.nome
ORDER BY COUNT(*) DESC
LIMIT 10;

-- 25. Quais animais nunca fizeram banho e tosa? Mostre o nome deles.
SELECT animais.nome
FROM animais
LEFT JOIN atendimentos_banho_tosa ON animais.id_animal = atendimentos_banho_tosa.id_animal
WHERE atendimentos_banho_tosa.id_servico IS NULL;

-- =====================================================
-- CLÍNICA
-- =====================================================

-- 6. Quantos atendimentos cada veterinário fez?
SELECT veterinarios.nome, COUNT(*)
FROM atendimentos_clinica
JOIN veterinarios ON atendimentos_clinica.id_veterinario = veterinarios.id_veterinario
GROUP BY veterinarios.nome;

-- 7. Quanto cada veterinário faturou no total?
SELECT veterinarios.nome, SUM(atendimentos_clinica.valor_total)
FROM veterinarios
JOIN atendimentos_clinica ON veterinarios.id_veterinario = atendimentos_clinica.id_veterinario
GROUP BY veterinarios.nome;

-- 9. Qual serviço da clínica é o mais feito?
SELECT servicos_clinica.servico, COUNT(*)
FROM servicos_clinica
JOIN atendimentos_clinica ON servicos_clinica.id_servico_clinica = atendimentos_clinica.id_servico_clinica
GROUP BY servicos_clinica.servico
ORDER BY COUNT(*) DESC;

-- =====================================================
-- PERGUNTAS DE NEGÓCIO
-- =====================================================

-- 28 (C3). Quantos atendimentos a clínica fez em 2024 e quantos em 2025?
SELECT YEAR(atendimentos_clinica.data), COUNT(*)
FROM atendimentos_clinica
GROUP BY YEAR(atendimentos_clinica.data);

-- 29 (B3). Quantos banhos e tosas foram feitos em 2024 e quantos em 2025?
SELECT YEAR(atendimentos_banho_tosa.data), COUNT(*)
FROM atendimentos_banho_tosa
GROUP BY YEAR(atendimentos_banho_tosa.data);

-- 30 (C4). Quantas vacinações a clínica fez em 2024 e quantas em 2025?
SELECT YEAR(atendimentos_clinica.data), COUNT(*)
FROM atendimentos_clinica
WHERE id_servico_clinica IN (3, 8, 9, 10, 11, 12)
GROUP BY YEAR(atendimentos_clinica.data);

-- 31 (C6). Quanto a clínica faturou em 2024 e quanto em 2025?
SELECT YEAR(atendimentos_clinica.data), SUM(atendimentos_clinica.valor_total)
FROM atendimentos_clinica
GROUP BY YEAR(atendimentos_clinica.data);

-- 32 (B6). Quanto o banho e tosa faturou em 2024 e quanto em 2025?
SELECT YEAR(atendimentos_banho_tosa.data), SUM(atendimentos_banho_tosa.valor)
FROM atendimentos_banho_tosa
GROUP BY YEAR(atendimentos_banho_tosa.data);

-- 33 (B4). Quantos banhos foram Avulso e quantos foram Plano, em cada ano?
SELECT YEAR(atendimentos_banho_tosa.data), atendimentos_banho_tosa.modalidade, COUNT(*)
FROM atendimentos_banho_tosa
GROUP BY YEAR(atendimentos_banho_tosa.data), atendimentos_banho_tosa.modalidade;

-- 34 (B5). Quantos animais diferentes de cada porte fizeram banho e tosa?
SELECT animais.porte, COUNT(DISTINCT atendimentos_banho_tosa.id_animal)
FROM atendimentos_banho_tosa
JOIN animais ON atendimentos_banho_tosa.id_animal = animais.id_animal
GROUP BY animais.porte;

-- 35 (B5). Quantos animais diferentes de cada espécie fizeram banho e tosa?
SELECT animais.especie, COUNT(DISTINCT atendimentos_banho_tosa.id_animal)
FROM animais
JOIN atendimentos_banho_tosa ON animais.id_animal = atendimentos_banho_tosa.id_animal
GROUP BY animais.especie;

-- 36 (C5). Quantos animais diferentes de cada espécie foram atendidos na clínica?
SELECT animais.especie, COUNT(DISTINCT atendimentos_clinica.id_animal)
FROM animais
JOIN atendimentos_clinica ON animais.id_animal = atendimentos_clinica.id_animal
GROUP BY animais.especie;

-- 37 (C1). Quais animais foram à clínica pela primeira vez em 2025? Mostre o id_animal e a data do primeiro atendimento.
SELECT atendimentos_clinica.id_animal, MIN(atendimentos_clinica.data)
FROM atendimentos_clinica
GROUP BY atendimentos_clinica.id_animal
HAVING MIN(atendimentos_clinica.data) >= '2025-01-01';

-- 38 (B1). Quais animais fizeram banho e tosa pela primeira vez em 2025? Mostre o id_animal e a data do primeiro banho.
SELECT atendimentos_banho_tosa.id_animal, MIN(atendimentos_banho_tosa.data)
FROM atendimentos_banho_tosa
GROUP BY atendimentos_banho_tosa.id_animal
HAVING MIN(atendimentos_banho_tosa.data) >= '2025-01-01'
   AND MIN(atendimentos_banho_tosa.data) <= '2025-12-31';

-- 39 (C2). Quais animais foram à clínica em 2024 e não voltaram em 2025? Mostre o id_animal e a data da última visita.
SELECT atendimentos_clinica.id_animal, MAX(atendimentos_clinica.data)
FROM atendimentos_clinica
GROUP BY atendimentos_clinica.id_animal
HAVING MAX(atendimentos_clinica.data) <= '2024-12-31'
   AND MIN(atendimentos_clinica.data) >= '2024-01-01';

-- 40 (B2). Quais animais fizeram banho e tosa em 2024 e não voltaram em 2025? Mostre o id_animal e a data do último banho.
SELECT bt.id_animal, MAX(bt.data)
FROM atendimentos_banho_tosa AS bt
GROUP BY bt.id_animal
HAVING MAX(bt.data) <= '2024-12-31'
   AND MIN(bt.data) >= '2024-01-01';

-- Base da análise: quantos animais diferentes fizeram banho e tosa em 2025?
SELECT COUNT(DISTINCT id_animal)
FROM atendimentos_banho_tosa
WHERE YEAR(data) = 2025;

-- 41 (D1). Em cada ano, quantos animais diferentes fizeram banho e tosa e também foram atendidos na clínica no mesmo ano?
SELECT YEAR(atendimentos_banho_tosa.data), COUNT(DISTINCT atendimentos_clinica.id_animal)
FROM atendimentos_banho_tosa
JOIN atendimentos_clinica ON atendimentos_banho_tosa.id_animal = atendimentos_clinica.id_animal
WHERE YEAR(atendimentos_banho_tosa.data) = YEAR(atendimentos_clinica.data)
GROUP BY YEAR(atendimentos_banho_tosa.data);

-- 42 (D2). Quantos animais diferentes fizeram banho e tosa em 2025, mas não tomaram a vacina antirrábica na clínica em 2025? (antirrábica = serviço 3)
SELECT COUNT(DISTINCT atendimentos_banho_tosa.id_animal)
FROM atendimentos_banho_tosa
LEFT JOIN atendimentos_clinica ON atendimentos_banho_tosa.id_animal = atendimentos_clinica.id_animal
   AND atendimentos_clinica.id_servico_clinica = 3
   AND YEAR(atendimentos_clinica.data) = 2025
WHERE atendimentos_clinica.id_animal IS NULL
  AND YEAR(atendimentos_banho_tosa.data) = 2025;

-- 43 (D3). Quantos animais diferentes fizeram banho e tosa em 2025, mas não passaram por uma consulta na clínica em 2025? (consulta = serviço 1)
SELECT COUNT(DISTINCT atendimentos_banho_tosa.id_animal)
FROM atendimentos_banho_tosa
LEFT JOIN atendimentos_clinica ON atendimentos_banho_tosa.id_animal = atendimentos_clinica.id_animal
   AND atendimentos_clinica.id_servico_clinica = 1
   AND YEAR(atendimentos_clinica.data) = 2025
WHERE atendimentos_clinica.id_servico_clinica IS NULL
  AND YEAR(atendimentos_banho_tosa.data) = 2025;

-- 44 (D4). Quanto a clínica ganharia se cada animal do banho que não foi à clínica em 2025 (422 - 87 = 335) fizesse uma consulta e tomasse a vacina antirrábica? Use os preços da tabela servicos_clinica.
SELECT 335 * servicos_clinica.preco
FROM servicos_clinica
WHERE servicos_clinica.id_servico_clinica = 3;

SELECT 335 * servicos_clinica.preco
FROM servicos_clinica
WHERE servicos_clinica.id_servico_clinica = 1;

-- 45 (D5). Quantos animais com 8 anos ou mais fizeram banho e tosa em 2025, mas nunca passaram por uma consulta na clínica?
SELECT COUNT(DISTINCT atendimentos_banho_tosa.id_animal)
FROM animais
JOIN atendimentos_banho_tosa ON atendimentos_banho_tosa.id_animal = animais.id_animal
LEFT JOIN atendimentos_clinica ON atendimentos_clinica.id_animal = animais.id_animal
   AND atendimentos_clinica.id_servico_clinica = 1
WHERE animais.idade_anos >= 8
  AND atendimentos_clinica.id_animal IS NULL
  AND YEAR(atendimentos_banho_tosa.data) = 2025;
