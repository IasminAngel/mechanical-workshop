-- ===================================================
-- SISTEMA DE GERENCIAMENTO DE OFICINA MECÂNICA
-- Banco de Dados: SQLite
-- Data: 10/11/2025
-- ===================================================

-- Tabela de Clientes
CREATE TABLE IF NOT EXISTS clientes (
    id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(100) NOT NULL,
    cpf VARCHAR(11) UNIQUE NOT NULL,
    telefone VARCHAR(15) NOT NULL,
    email VARCHAR(100),
    endereco TEXT,
    data_cadastro DATETIME DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_cpf CHECK (length(cpf) = 11)
);

-- Tabela de Veículos
CREATE TABLE IF NOT EXISTS veiculos (
    id_veiculo INTEGER PRIMARY KEY AUTOINCREMENT,
    placa VARCHAR(7) UNIQUE NOT NULL,
    modelo VARCHAR(50) NOT NULL,
    marca VARCHAR(50) NOT NULL,
    ano INTEGER NOT NULL,
    cor VARCHAR(20),
    id_cliente INTEGER NOT NULL,
    data_cadastro DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente) ON DELETE CASCADE,
    CONSTRAINT chk_ano CHECK (ano >= 1900 AND ano <= 2100),
    CONSTRAINT chk_placa CHECK (length(placa) = 7)
);

-- Tabela de Mecânicos
CREATE TABLE IF NOT EXISTS mecanicos (
    id_mecanico INTEGER PRIMARY KEY AUTOINCREMENT,
    nome VARCHAR(100) NOT NULL,
    especialidade VARCHAR(100),
    telefone VARCHAR(15) NOT NULL,
    cpf VARCHAR(11) UNIQUE NOT NULL,
    salario DECIMAL(10, 2),
    data_contratacao DATE DEFAULT CURRENT_DATE,
    CONSTRAINT chk_mecanico_cpf CHECK (length(cpf) = 11),
    CONSTRAINT chk_salario CHECK (salario >= 0)
);

-- Tabela de Serviços (Catálogo)
CREATE TABLE IF NOT EXISTS servicos (
    id_servico INTEGER PRIMARY KEY AUTOINCREMENT,
    descricao VARCHAR(200) NOT NULL,
    valor DECIMAL(10, 2) NOT NULL,
    tempo_estimado INTEGER, -- em minutos
    categoria VARCHAR(50),
    CONSTRAINT chk_valor_servico CHECK (valor >= 0),
    CONSTRAINT chk_tempo CHECK (tempo_estimado >= 0)
);

-- Tabela de Peças
CREATE TABLE IF NOT EXISTS pecas (
    id_peca INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo VARCHAR(50) UNIQUE NOT NULL,
    descricao VARCHAR(200) NOT NULL,
    marca VARCHAR(50),
    valor_unitario DECIMAL(10, 2) NOT NULL,
    estoque_atual INTEGER NOT NULL DEFAULT 0,
    estoque_minimo INTEGER DEFAULT 5,
    data_cadastro DATETIME DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_valor_peca CHECK (valor_unitario >= 0),
    CONSTRAINT chk_estoque CHECK (estoque_atual >= 0),
    CONSTRAINT chk_estoque_min CHECK (estoque_minimo >= 0)
);

-- Tabela de Ordens de Serviço
CREATE TABLE IF NOT EXISTS ordens_servico (
    id_os INTEGER PRIMARY KEY AUTOINCREMENT,
    numero_os VARCHAR(20) UNIQUE NOT NULL,
    data_abertura DATETIME DEFAULT CURRENT_TIMESTAMP,
    data_conclusao DATETIME,
    status VARCHAR(20) DEFAULT 'ABERTA' CHECK(status IN ('ABERTA', 'EM_ANDAMENTO', 'CONCLUIDA', 'CANCELADA')),
    id_veiculo INTEGER NOT NULL,
    id_mecanico INTEGER NOT NULL,
    valor_servicos DECIMAL(10, 2) DEFAULT 0,
    valor_pecas DECIMAL(10, 2) DEFAULT 0,
    valor_total DECIMAL(10, 2) DEFAULT 0,
    observacoes TEXT,
    FOREIGN KEY (id_veiculo) REFERENCES veiculos(id_veiculo) ON DELETE RESTRICT,
    FOREIGN KEY (id_mecanico) REFERENCES mecanicos(id_mecanico) ON DELETE RESTRICT,
    CONSTRAINT chk_valores CHECK (valor_servicos >= 0 AND valor_pecas >= 0 AND valor_total >= 0)
);

-- Tabela de Itens da OS (Serviços realizados)
CREATE TABLE IF NOT EXISTS itens_os (
    id_item INTEGER PRIMARY KEY AUTOINCREMENT,
    id_os INTEGER NOT NULL,
    id_servico INTEGER NOT NULL,
    quantidade INTEGER DEFAULT 1,
    valor_unitario DECIMAL(10, 2) NOT NULL,
    subtotal DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (id_os) REFERENCES ordens_servico(id_os) ON DELETE CASCADE,
    FOREIGN KEY (id_servico) REFERENCES servicos(id_servico) ON DELETE RESTRICT,
    CONSTRAINT chk_quantidade_item CHECK (quantidade > 0),
    CONSTRAINT chk_valores_item CHECK (valor_unitario >= 0 AND subtotal >= 0)
);

-- Tabela de Peças Utilizadas na OS
CREATE TABLE IF NOT EXISTS pecas_utilizadas (
    id_peca_utilizada INTEGER PRIMARY KEY AUTOINCREMENT,
    id_os INTEGER NOT NULL,
    id_peca INTEGER NOT NULL,
    quantidade INTEGER NOT NULL,
    valor_unitario DECIMAL(10, 2) NOT NULL,
    subtotal DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (id_os) REFERENCES ordens_servico(id_os) ON DELETE CASCADE,
    FOREIGN KEY (id_peca) REFERENCES pecas(id_peca) ON DELETE RESTRICT,
    CONSTRAINT chk_quantidade_peca CHECK (quantidade > 0),
    CONSTRAINT chk_valores_peca CHECK (valor_unitario >= 0 AND subtotal >= 0)
);

-- ===================================================
-- ÍNDICES PARA OTIMIZAÇÃO DE CONSULTAS
-- ===================================================

CREATE INDEX IF NOT EXISTS idx_veiculos_cliente ON veiculos(id_cliente);
CREATE INDEX IF NOT EXISTS idx_veiculos_placa ON veiculos(placa);
CREATE INDEX IF NOT EXISTS idx_os_veiculo ON ordens_servico(id_veiculo);
CREATE INDEX IF NOT EXISTS idx_os_mecanico ON ordens_servico(id_mecanico);
CREATE INDEX IF NOT EXISTS idx_os_status ON ordens_servico(status);
CREATE INDEX IF NOT EXISTS idx_os_data ON ordens_servico(data_abertura);
CREATE INDEX IF NOT EXISTS idx_itens_os ON itens_os(id_os);
CREATE INDEX IF NOT EXISTS idx_pecas_os ON pecas_utilizadas(id_os);
CREATE INDEX IF NOT EXISTS idx_pecas_codigo ON pecas(codigo);

-- ===================================================
-- TRIGGERS PARA AUTOMATIZAÇÃO
-- ===================================================

-- Trigger para calcular subtotal de itens da OS
CREATE TRIGGER IF NOT EXISTS trg_calc_subtotal_item
AFTER INSERT ON itens_os
BEGIN
    UPDATE itens_os 
    SET subtotal = quantidade * valor_unitario
    WHERE id_item = NEW.id_item;
END;

-- Trigger para calcular subtotal de peças utilizadas
CREATE TRIGGER IF NOT EXISTS trg_calc_subtotal_peca
AFTER INSERT ON pecas_utilizadas
BEGIN
    UPDATE pecas_utilizadas 
    SET subtotal = quantidade * valor_unitario
    WHERE id_peca_utilizada = NEW.id_peca_utilizada;
END;

-- Trigger para atualizar valor total da OS ao adicionar serviço
CREATE TRIGGER IF NOT EXISTS trg_atualiza_valor_servicos
AFTER INSERT ON itens_os
BEGIN
    UPDATE ordens_servico 
    SET valor_servicos = (
        SELECT COALESCE(SUM(subtotal), 0) 
        FROM itens_os 
        WHERE id_os = NEW.id_os
    ),
    valor_total = valor_servicos + valor_pecas
    WHERE id_os = NEW.id_os;
END;

-- Trigger para atualizar valor total da OS ao adicionar peça
CREATE TRIGGER IF NOT EXISTS trg_atualiza_valor_pecas
AFTER INSERT ON pecas_utilizadas
BEGIN
    UPDATE ordens_servico 
    SET valor_pecas = (
        SELECT COALESCE(SUM(subtotal), 0) 
        FROM pecas_utilizadas 
        WHERE id_os = NEW.id_os
    ),
    valor_total = valor_servicos + valor_pecas
    WHERE id_os = NEW.id_os;
END;

-- Trigger para atualizar estoque ao utilizar peça
CREATE TRIGGER IF NOT EXISTS trg_atualiza_estoque
AFTER INSERT ON pecas_utilizadas
BEGIN
    UPDATE pecas 
    SET estoque_atual = estoque_atual - NEW.quantidade
    WHERE id_peca = NEW.id_peca;
END;

-- Trigger para gerar número da OS automaticamente
CREATE TRIGGER IF NOT EXISTS trg_gera_numero_os
AFTER INSERT ON ordens_servico
WHEN NEW.numero_os = ''
BEGIN
    UPDATE ordens_servico 
    SET numero_os = 'OS' || printf('%06d', NEW.id_os)
    WHERE id_os = NEW.id_os;
END;

-- ===================================================
-- VIEWS ÚTEIS PARA RELATÓRIOS
-- ===================================================

-- View: Ordens de Serviço Completas
CREATE VIEW IF NOT EXISTS vw_os_completa AS
SELECT 
    os.id_os,
    os.numero_os,
    os.data_abertura,
    os.data_conclusao,
    os.status,
    v.placa,
    v.modelo,
    v.marca,
    v.ano,
    c.nome AS cliente,
    c.telefone AS telefone_cliente,
    m.nome AS mecanico,
    os.valor_servicos,
    os.valor_pecas,
    os.valor_total,
    os.observacoes
FROM ordens_servico os
JOIN veiculos v ON os.id_veiculo = v.id_veiculo
JOIN clientes c ON v.id_cliente = c.id_cliente
JOIN mecanicos m ON os.id_mecanico = m.id_mecanico;

-- View: Histórico de Veículos
CREATE VIEW IF NOT EXISTS vw_historico_veiculo AS
SELECT 
    v.placa,
    v.modelo,
    v.marca,
    c.nome AS proprietario,
    COUNT(os.id_os) AS total_visitas,
    SUM(os.valor_total) AS valor_total_gasto,
    MAX(os.data_abertura) AS ultima_visita
FROM veiculos v
JOIN clientes c ON v.id_cliente = c.id_cliente
LEFT JOIN ordens_servico os ON v.id_veiculo = os.id_veiculo
GROUP BY v.id_veiculo;

-- View: Estoque Baixo
CREATE VIEW IF NOT EXISTS vw_estoque_baixo AS
SELECT 
    codigo,
    descricao,
    marca,
    estoque_atual,
    estoque_minimo,
    (estoque_minimo - estoque_atual) AS quantidade_repor
FROM pecas
WHERE estoque_atual <= estoque_minimo;

-- ===================================================
-- FIM DO SCRIPT
-- ===================================================
