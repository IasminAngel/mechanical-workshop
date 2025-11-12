-- ===================================================
-- DADOS DE EXEMPLO - SISTEMA DE OFICINA MECÂNICA
-- ===================================================

-- ===================================================
-- INSERIR CLIENTES
-- ===================================================

INSERT INTO clientes (nome, cpf, telefone, email, endereco) VALUES
('João Silva', '12345678901', '11987654321', 'joao.silva@email.com', 'Rua das Flores, 123 - São Paulo/SP'),
('Maria Santos', '23456789012', '11976543210', 'maria.santos@email.com', 'Av. Paulista, 456 - São Paulo/SP'),
('Pedro Oliveira', '34567890123', '11965432109', 'pedro.oliveira@email.com', 'Rua Augusta, 789 - São Paulo/SP'),
('Ana Costa', '45678901234', '11954321098', 'ana.costa@email.com', 'Rua Oscar Freire, 321 - São Paulo/SP'),
('Carlos Ferreira', '56789012345', '11943210987', 'carlos.ferreira@email.com', 'Av. Faria Lima, 654 - São Paulo/SP'),
('Juliana Lima', '67890123456', '11932109876', 'juliana.lima@email.com', 'Rua Haddock Lobo, 987 - São Paulo/SP'),
('Roberto Alves', '78901234567', '11921098765', 'roberto.alves@email.com', 'Av. Rebouças, 147 - São Paulo/SP'),
('Fernanda Souza', '89012345678', '11910987654', 'fernanda.souza@email.com', 'Rua Consolação, 258 - São Paulo/SP');

-- ===================================================
-- INSERIR VEÍCULOS
-- ===================================================

INSERT INTO veiculos (placa, modelo, marca, ano, cor, id_cliente) VALUES
('ABC1D23', 'Civic', 'Honda', 2022, 'Prata', 1),
('DEF4E56', 'Corolla', 'Toyota', 2021, 'Preto', 2),
('GHI7J89', 'HB20', 'Hyundai', 2020, 'Branco', 3),
('JKL0M12', 'Onix', 'Chevrolet', 2023, 'Vermelho', 4),
('MNO3P45', 'Gol', 'Volkswagen', 2019, 'Prata', 5),
('PQR6S78', 'Kicks', 'Nissan', 2022, 'Azul', 6),
('STU9V01', 'Compass', 'Jeep', 2023, 'Branco', 7),
('VWX2Y34', 'EcoSport', 'Ford', 2020, 'Cinza', 8),
('YZA5B67', 'Argo', 'Fiat', 2021, 'Preto', 1),
('BCD8E90', 'Strada', 'Fiat', 2022, 'Branco', 3);

-- ===================================================
-- INSERIR MECÂNICOS
-- ===================================================

INSERT INTO mecanicos (nome, especialidade, telefone, cpf, salario) VALUES
('José Mecânico', 'Motor', '11998877665', '11122233344', 3500.00),
('Paulo Técnico', 'Suspensão', '11997766554', '22233344455', 3200.00),
('Marcos Especialista', 'Elétrica', '11996655443', '33344455566', 3800.00),
('Antonio Profissional', 'Freios', '11995544332', '44455566677', 3000.00),
('Ricardo Expert', 'Ar Condicionado', '11994433221', '55566677788', 3300.00);

-- ===================================================
-- INSERIR SERVIÇOS (CATÁLOGO)
-- ===================================================

INSERT INTO servicos (descricao, valor, tempo_estimado, categoria) VALUES
('Troca de Óleo', 150.00, 30, 'Manutenção Preventiva'),
('Alinhamento e Balanceamento', 120.00, 45, 'Suspensão'),
('Revisão de Freios', 200.00, 60, 'Freios'),
('Troca de Pastilhas de Freio', 280.00, 90, 'Freios'),
('Limpeza de Bicos Injetores', 350.00, 120, 'Motor'),
('Troca de Filtro de Ar', 80.00, 20, 'Manutenção Preventiva'),
('Troca de Filtro de Combustível', 90.00, 25, 'Manutenção Preventiva'),
('Regulagem de Motor', 400.00, 180, 'Motor'),
('Carga de Ar Condicionado', 250.00, 60, 'Ar Condicionado'),
('Revisão Elétrica Completa', 500.00, 240, 'Elétrica'),
('Troca de Bateria', 450.00, 30, 'Elétrica'),
('Troca de Correia Dentada', 600.00, 180, 'Motor'),
('Troca de Amortecedores', 800.00, 150, 'Suspensão'),
('Troca de Disco de Freio', 450.00, 120, 'Freios'),
('Limpeza de Radiador', 180.00, 90, 'Motor');

-- ===================================================
-- INSERIR PEÇAS
-- ===================================================

INSERT INTO pecas (codigo, descricao, marca, valor_unitario, estoque_atual, estoque_minimo) VALUES
('P001', 'Óleo Sintético 5W30 - 1L', 'Motul', 45.00, 50, 10),
('P002', 'Filtro de Óleo', 'Mann', 35.00, 40, 10),
('P003', 'Filtro de Ar', 'Bosch', 55.00, 30, 8),
('P004', 'Filtro de Combustível', 'Mann', 65.00, 25, 8),
('P005', 'Pastilha de Freio Dianteira', 'TRW', 180.00, 20, 5),
('P006', 'Pastilha de Freio Traseira', 'TRW', 150.00, 20, 5),
('P007', 'Disco de Freio Dianteiro', 'Fremax', 220.00, 15, 4),
('P008', 'Disco de Freio Traseiro', 'Fremax', 200.00, 15, 4),
('P009', 'Bateria 60Ah', 'Moura', 380.00, 10, 3),
('P010', 'Correia Dentada', 'Gates', 180.00, 12, 4),
('P011', 'Amortecedor Dianteiro', 'Monroe', 320.00, 8, 2),
('P012', 'Amortecedor Traseiro', 'Monroe', 300.00, 8, 2),
('P013', 'Velas de Ignição (jogo)', 'NGK', 120.00, 25, 6),
('P014', 'Líquido Arrefecimento 1L', 'Radiex', 25.00, 60, 15),
('P015', 'Gás R134a (Ar Condicionado)', 'DuPont', 80.00, 20, 5),
('P016', 'Fluido de Freio DOT4 500ml', 'TRW', 28.00, 35, 10),
('P017', 'Lâmpada H4 12V', 'Osram', 35.00, 45, 12),
('P018', 'Palheta Limpador Par', 'Bosch', 65.00, 30, 8);

-- ===================================================
-- INSERIR ORDENS DE SERVIÇO
-- ===================================================

INSERT INTO ordens_servico (numero_os, status, id_veiculo, id_mecanico, observacoes) VALUES
('OS000001', 'CONCLUIDA', 1, 1, 'Manutenção preventiva completa'),
('OS000002', 'CONCLUIDA', 2, 2, 'Cliente reclamou de ruído na suspensão'),
('OS000003', 'CONCLUIDA', 3, 4, 'Revisão de 10.000 km'),
('OS000004', 'EM_ANDAMENTO', 4, 3, 'Problemas no sistema elétrico'),
('OS000005', 'ABERTA', 5, 1, 'Troca de óleo e filtros'),
('OS000006', 'CONCLUIDA', 6, 5, 'Ar condicionado não esfria'),
('OS000007', 'CONCLUIDA', 7, 1, 'Revisão geral'),
('OS000008', 'EM_ANDAMENTO', 8, 4, 'Freios fazendo barulho');

-- ===================================================
-- INSERIR ITENS DA OS (SERVIÇOS)
-- ===================================================

-- OS 1 - Honda Civic
INSERT INTO itens_os (id_os, id_servico, quantidade, valor_unitario, subtotal) VALUES
(1, 1, 1, 150.00, 150.00),  -- Troca de Óleo
(1, 6, 1, 80.00, 80.00),    -- Troca de Filtro de Ar
(1, 7, 1, 90.00, 90.00);    -- Troca de Filtro de Combustível

-- OS 2 - Toyota Corolla
INSERT INTO itens_os (id_os, id_servico, quantidade, valor_unitario, subtotal) VALUES
(2, 2, 1, 120.00, 120.00),  -- Alinhamento e Balanceamento
(2, 13, 1, 800.00, 800.00); -- Troca de Amortecedores

-- OS 3 - Hyundai HB20
INSERT INTO itens_os (id_os, id_servico, quantidade, valor_unitario, subtotal) VALUES
(3, 1, 1, 150.00, 150.00),  -- Troca de Óleo
(3, 3, 1, 200.00, 200.00);  -- Revisão de Freios

-- OS 4 - Chevrolet Onix
INSERT INTO itens_os (id_os, id_servico, quantidade, valor_unitario, subtotal) VALUES
(4, 10, 1, 500.00, 500.00), -- Revisão Elétrica
(4, 11, 1, 450.00, 450.00); -- Troca de Bateria

-- OS 5 - VW Gol
INSERT INTO itens_os (id_os, id_servico, quantidade, valor_unitario, subtotal) VALUES
(5, 1, 1, 150.00, 150.00);  -- Troca de Óleo

-- OS 6 - Nissan Kicks
INSERT INTO itens_os (id_os, id_servico, quantidade, valor_unitario, subtotal) VALUES
(6, 9, 1, 250.00, 250.00);  -- Carga de Ar Condicionado

-- OS 7 - Jeep Compass
INSERT INTO itens_os (id_os, id_servico, quantidade, valor_unitario, subtotal) VALUES
(7, 1, 1, 150.00, 150.00),  -- Troca de Óleo
(7, 8, 1, 400.00, 400.00);  -- Regulagem de Motor

-- OS 8 - Ford EcoSport
INSERT INTO itens_os (id_os, id_servico, quantidade, valor_unitario, subtotal) VALUES
(8, 4, 1, 280.00, 280.00),  -- Troca de Pastilhas
(8, 14, 1, 450.00, 450.00); -- Troca de Disco de Freio

-- ===================================================
-- INSERIR PEÇAS UTILIZADAS
-- ===================================================

-- OS 1 - Honda Civic (Troca de óleo e filtros)
INSERT INTO pecas_utilizadas (id_os, id_peca, quantidade, valor_unitario, subtotal) VALUES
(1, 1, 4, 45.00, 180.00),   -- Óleo Sintético (4L)
(1, 2, 1, 35.00, 35.00),    -- Filtro de Óleo
(1, 3, 1, 55.00, 55.00),    -- Filtro de Ar
(1, 4, 1, 65.00, 65.00);    -- Filtro de Combustível

-- OS 2 - Toyota Corolla (Amortecedores)
INSERT INTO pecas_utilizadas (id_os, id_peca, quantidade, valor_unitario, subtotal) VALUES
(2, 11, 2, 320.00, 640.00), -- Amortecedor Dianteiro
(2, 12, 2, 300.00, 600.00); -- Amortecedor Traseiro

-- OS 3 - Hyundai HB20 (Óleo e revisão freios)
INSERT INTO pecas_utilizadas (id_os, id_peca, quantidade, valor_unitario, subtotal) VALUES
(3, 1, 4, 45.00, 180.00),   -- Óleo Sintético
(3, 2, 1, 35.00, 35.00),    -- Filtro de Óleo
(3, 16, 1, 28.00, 28.00);   -- Fluido de Freio

-- OS 4 - Chevrolet Onix (Elétrica)
INSERT INTO pecas_utilizadas (id_os, id_peca, quantidade, valor_unitario, subtotal) VALUES
(4, 9, 1, 380.00, 380.00),  -- Bateria
(4, 17, 2, 35.00, 70.00);   -- Lâmpadas

-- OS 5 - VW Gol (Óleo)
INSERT INTO pecas_utilizadas (id_os, id_peca, quantidade, valor_unitario, subtotal) VALUES
(5, 1, 4, 45.00, 180.00),   -- Óleo Sintético
(5, 2, 1, 35.00, 35.00);    -- Filtro de Óleo

-- OS 6 - Nissan Kicks (Ar Condicionado)
INSERT INTO pecas_utilizadas (id_os, id_peca, quantidade, valor_unitario, subtotal) VALUES
(6, 15, 3, 80.00, 240.00);  -- Gás R134a

-- OS 7 - Jeep Compass (Óleo e regulagem)
INSERT INTO pecas_utilizadas (id_os, id_peca, quantidade, valor_unitario, subtotal) VALUES
(7, 1, 5, 45.00, 225.00),   -- Óleo Sintético (5L)
(7, 2, 1, 35.00, 35.00),    -- Filtro de Óleo
(7, 13, 1, 120.00, 120.00); -- Velas de Ignição

-- OS 8 - Ford EcoSport (Freios)
INSERT INTO pecas_utilizadas (id_os, id_peca, quantidade, valor_unitario, subtotal) VALUES
(8, 5, 1, 180.00, 180.00),  -- Pastilha Dianteira
(8, 7, 2, 220.00, 440.00),  -- Disco Dianteiro
(8, 16, 1, 28.00, 28.00);   -- Fluido de Freio

-- ===================================================
-- ATUALIZAR DATAS DE CONCLUSÃO DAS OS FINALIZADAS
-- ===================================================

UPDATE ordens_servico SET data_conclusao = datetime('now', '-5 days') WHERE id_os = 1;
UPDATE ordens_servico SET data_conclusao = datetime('now', '-3 days') WHERE id_os = 2;
UPDATE ordens_servico SET data_conclusao = datetime('now', '-2 days') WHERE id_os = 3;
UPDATE ordens_servico SET data_conclusao = datetime('now', '-1 days') WHERE id_os = 6;
UPDATE ordens_servico SET data_conclusao = datetime('now') WHERE id_os = 7;

-- ===================================================
-- FIM DOS DADOS DE EXEMPLO
-- ===================================================
