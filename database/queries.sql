-- ===================================================
-- CONSULTAS E RELATÓRIOS - OFICINA MECÂNICA
-- Data: 10/11/2025
-- ===================================================

-- ===================================================
-- RELATÓRIO 1: Listar todas as OS em aberto
-- ===================================================

SELECT 
    os.numero_os AS "Nº OS",
    os.data_abertura AS "Data Abertura",
    os.status AS "Status",
    v.placa AS "Placa",
    v.modelo AS "Modelo",
    v.marca AS "Marca",
    c.nome AS "Cliente",
    c.telefone AS "Telefone",
    m.nome AS "Mecânico",
    os.valor_total AS "Valor Total"
FROM ordens_servico os
JOIN veiculos v ON os.id_veiculo = v.id_veiculo
JOIN clientes c ON v.id_cliente = c.id_cliente
JOIN mecanicos m ON os.id_mecanico = m.id_mecanico
WHERE os.status IN ('ABERTA', 'EM_ANDAMENTO')
ORDER BY os.data_abertura DESC;

-- ===================================================
-- RELATÓRIO 2: Total de serviços por mecânico
-- ===================================================

SELECT 
    m.nome AS "Mecânico",
    m.especialidade AS "Especialidade",
    COUNT(os.id_os) AS "Total de OS",
    SUM(CASE WHEN os.status = 'CONCLUIDA' THEN 1 ELSE 0 END) AS "OS Concluídas",
    SUM(CASE WHEN os.status IN ('ABERTA', 'EM_ANDAMENTO') THEN 1 ELSE 0 END) AS "OS em Andamento",
    COALESCE(SUM(CASE WHEN os.status = 'CONCLUIDA' THEN os.valor_total ELSE 0 END), 0) AS "Faturamento Total"
FROM mecanicos m
LEFT JOIN ordens_servico os ON m.id_mecanico = os.id_mecanico
GROUP BY m.id_mecanico, m.nome, m.especialidade
ORDER BY COUNT(os.id_os) DESC;

-- ===================================================
-- RELATÓRIO 3: Faturamento por período
-- ===================================================

-- Faturamento dos últimos 30 dias
SELECT 
    DATE(os.data_abertura) AS "Data",
    COUNT(os.id_os) AS "Qtd OS",
    COALESCE(SUM(os.valor_servicos), 0) AS "Valor Serviços",
    COALESCE(SUM(os.valor_pecas), 0) AS "Valor Peças",
    COALESCE(SUM(os.valor_total), 0) AS "Faturamento Total"
FROM ordens_servico os
WHERE os.status = 'CONCLUIDA'
    AND os.data_conclusao >= DATE('now', '-30 days')
GROUP BY DATE(os.data_abertura)
ORDER BY DATE(os.data_abertura) DESC;

-- Faturamento total por mês
SELECT 
    STRFTIME('%Y-%m', os.data_abertura) AS "Mês",
    COUNT(os.id_os) AS "Qtd OS",
    COALESCE(SUM(os.valor_total), 0) AS "Faturamento"
FROM ordens_servico os
WHERE os.status = 'CONCLUIDA'
GROUP BY STRFTIME('%Y-%m', os.data_abertura)
ORDER BY STRFTIME('%Y-%m', os.data_abertura) DESC;

-- ===================================================
-- RELATÓRIO 4: Peças mais utilizadas
-- ===================================================

SELECT 
    p.codigo AS "Código",
    p.descricao AS "Descrição",
    p.marca AS "Marca",
    COUNT(pu.id_peca_utilizada) AS "Vezes Utilizada",
    SUM(pu.quantidade) AS "Quantidade Total",
    p.valor_unitario AS "Valor Unitário",
    COALESCE(SUM(pu.subtotal), 0) AS "Receita Total",
    p.estoque_atual AS "Estoque Atual",
    p.estoque_minimo AS "Estoque Mínimo"
FROM pecas p
LEFT JOIN pecas_utilizadas pu ON p.id_peca = pu.id_peca
GROUP BY p.id_peca, p.codigo, p.descricao, p.marca, p.valor_unitario, p.estoque_atual, p.estoque_minimo
ORDER BY COUNT(pu.id_peca_utilizada) DESC, SUM(pu.quantidade) DESC
LIMIT 20;

-- ===================================================
-- RELATÓRIO 5: Clientes com mais visitas
-- ===================================================

SELECT 
    c.nome AS "Cliente",
    c.cpf AS "CPF",
    c.telefone AS "Telefone",
    c.email AS "Email",
    COUNT(DISTINCT v.id_veiculo) AS "Qtd Veículos",
    COUNT(os.id_os) AS "Total Visitas",
    COALESCE(SUM(os.valor_total), 0) AS "Valor Total Gasto",
    MAX(os.data_abertura) AS "Última Visita",
    ROUND(AVG(os.valor_total), 2) AS "Ticket Médio"
FROM clientes c
LEFT JOIN veiculos v ON c.id_cliente = v.id_cliente
LEFT JOIN ordens_servico os ON v.id_veiculo = os.id_veiculo
GROUP BY c.id_cliente, c.nome, c.cpf, c.telefone, c.email
HAVING COUNT(os.id_os) > 0
ORDER BY COUNT(os.id_os) DESC, COALESCE(SUM(os.valor_total), 0) DESC;

-- ===================================================
-- RELATÓRIO 6: Veículos em manutenção (status atual)
-- ===================================================

SELECT 
    v.placa AS "Placa",
    v.modelo AS "Modelo",
    v.marca AS "Marca",
    v.ano AS "Ano",
    c.nome AS "Proprietário",
    c.telefone AS "Telefone",
    os.numero_os AS "Nº OS",
    os.status AS "Status",
    os.data_abertura AS "Data Abertura",
    m.nome AS "Mecânico Responsável",
    os.observacoes AS "Observações"
FROM veiculos v
JOIN clientes c ON v.id_cliente = c.id_cliente
JOIN ordens_servico os ON v.id_veiculo = os.id_veiculo
JOIN mecanicos m ON os.id_mecanico = m.id_mecanico
WHERE os.status IN ('ABERTA', 'EM_ANDAMENTO')
ORDER BY os.data_abertura;

-- ===================================================
-- RELATÓRIO 7: Histórico completo de um veículo
-- ===================================================

-- Substitua 'ABC1D23' pela placa desejada
SELECT 
    v.placa AS "Placa",
    v.modelo AS "Modelo",
    v.marca AS "Marca",
    v.ano AS "Ano",
    c.nome AS "Proprietário",
    os.numero_os AS "Nº OS",
    os.data_abertura AS "Data Abertura",
    os.data_conclusao AS "Data Conclusão",
    os.status AS "Status",
    m.nome AS "Mecânico",
    
    -- Serviços realizados
    GROUP_CONCAT(DISTINCT s.descricao || ' (R$ ' || ROUND(ios.subtotal, 2) || ')', ', ') AS "Serviços Realizados",
    
    -- Peças utilizadas
    GROUP_CONCAT(DISTINCT p.descricao || ' (Qtd: ' || pu.quantidade || ', R$ ' || ROUND(pu.subtotal, 2) || ')', ', ') AS "Peças Utilizadas",
    
    os.valor_servicos AS "Valor Serviços",
    os.valor_pecas AS "Valor Peças",
    os.valor_total AS "Valor Total",
    os.observacoes AS "Observações"
FROM veiculos v
JOIN clientes c ON v.id_cliente = c.id_cliente
LEFT JOIN ordens_servico os ON v.id_veiculo = os.id_veiculo
LEFT JOIN mecanicos m ON os.id_mecanico = m.id_mecanico
LEFT JOIN itens_os ios ON os.id_os = ios.id_os
LEFT JOIN servicos s ON ios.id_servico = s.id_servico
LEFT JOIN pecas_utilizadas pu ON os.id_os = pu.id_os
LEFT JOIN pecas p ON pu.id_peca = p.id_peca
WHERE v.placa = 'ABC1D23'  -- ALTERE AQUI
GROUP BY os.id_os
ORDER BY os.data_abertura DESC;

-- ===================================================
-- CONSULTAS ADICIONAIS ÚTEIS
-- ===================================================

-- Estoque baixo de peças
SELECT 
    codigo AS "Código",
    descricao AS "Descrição",
    marca AS "Marca",
    estoque_atual AS "Estoque Atual",
    estoque_minimo AS "Estoque Mínimo",
    (estoque_minimo - estoque_atual) AS "Qtd a Repor",
    valor_unitario AS "Valor Unitário"
FROM pecas
WHERE estoque_atual <= estoque_minimo
ORDER BY (estoque_minimo - estoque_atual) DESC;

-- Serviços mais realizados
SELECT 
    s.descricao AS "Serviço",
    s.categoria AS "Categoria",
    COUNT(ios.id_item) AS "Vezes Realizado",
    s.valor AS "Valor Padrão",
    COALESCE(SUM(ios.subtotal), 0) AS "Receita Total"
FROM servicos s
LEFT JOIN itens_os ios ON s.id_servico = ios.id_servico
GROUP BY s.id_servico
ORDER BY COUNT(ios.id_item) DESC
LIMIT 10;

-- Tempo médio de conclusão de OS por mecânico
SELECT 
    m.nome AS "Mecânico",
    m.especialidade AS "Especialidade",
    COUNT(os.id_os) AS "Total OS",
    ROUND(AVG(JULIANDAY(os.data_conclusao) - JULIANDAY(os.data_abertura)), 1) AS "Tempo Médio (dias)"
FROM mecanicos m
JOIN ordens_servico os ON m.id_mecanico = os.id_mecanico
WHERE os.status = 'CONCLUIDA' AND os.data_conclusao IS NOT NULL
GROUP BY m.id_mecanico
ORDER BY COUNT(os.id_os) DESC;

-- Análise de faturamento por categoria de serviço
SELECT 
    s.categoria AS "Categoria",
    COUNT(ios.id_item) AS "Qtd Serviços",
    COALESCE(SUM(ios.subtotal), 0) AS "Faturamento",
    ROUND(AVG(ios.subtotal), 2) AS "Ticket Médio"
FROM servicos s
LEFT JOIN itens_os ios ON s.id_servico = ios.id_servico
GROUP BY s.categoria
ORDER BY COALESCE(SUM(ios.subtotal), 0) DESC;

-- OS com maior valor
SELECT 
    os.numero_os AS "Nº OS",
    v.placa AS "Placa",
    c.nome AS "Cliente",
    os.data_abertura AS "Data",
    os.valor_total AS "Valor Total",
    os.status AS "Status"
FROM ordens_servico os
JOIN veiculos v ON os.id_veiculo = v.id_veiculo
JOIN clientes c ON v.id_cliente = c.id_cliente
ORDER BY os.valor_total DESC
LIMIT 10;

-- ===================================================
-- FIM DAS CONSULTAS
-- ===================================================
