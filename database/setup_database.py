"""
Script para criar e popular o banco de dados SQLite da Oficina Mecânica
"""

import sqlite3
import os

# Caminho para o diretório do banco de dados
DB_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(DB_DIR, 'oficina.db')
CREATE_SQL = os.path.join(DB_DIR, 'create_database.sql')
INSERT_SQL = os.path.join(DB_DIR, 'insert_sample_data.sql')

def criar_banco():
    """Cria o banco de dados e executa os scripts SQL"""
    
    # Remove banco anterior se existir
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
        print(f"✓ Banco de dados anterior removido")
    
    # Conecta ao banco (cria se não existir)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    print(f"\n📊 Criando banco de dados em: {DB_PATH}")
    
    # Executa script de criação
    print("\n1️⃣ Executando script de criação das tabelas...")
    with open(CREATE_SQL, 'r', encoding='utf-8') as f:
        sql_script = f.read()
        cursor.executescript(sql_script)
    print("✓ Tabelas criadas com sucesso!")
    
    # Executa script de inserção de dados
    print("\n2️⃣ Inserindo dados de exemplo...")
    with open(INSERT_SQL, 'r', encoding='utf-8') as f:
        sql_script = f.read()
        cursor.executescript(sql_script)
    print("✓ Dados inseridos com sucesso!")
    
    # Confirma transações
    conn.commit()
    
    # Verifica as tabelas criadas
    print("\n3️⃣ Verificando estrutura do banco...")
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
    tabelas = cursor.fetchall()
    
    print(f"\n📋 Tabelas criadas ({len(tabelas)}):")
    for tabela in tabelas:
        cursor.execute(f"SELECT COUNT(*) FROM {tabela[0]}")
        count = cursor.fetchone()[0]
        print(f"   • {tabela[0]:25s} - {count:3d} registros")
    
    # Verifica as views
    cursor.execute("SELECT name FROM sqlite_master WHERE type='view' ORDER BY name")
    views = cursor.fetchall()
    
    if views:
        print(f"\n👁️  Views criadas ({len(views)}):")
        for view in views:
            print(f"   • {view[0]}")
    
    # Verifica os triggers
    cursor.execute("SELECT name FROM sqlite_master WHERE type='trigger' ORDER BY name")
    triggers = cursor.fetchall()
    
    if triggers:
        print(f"\n⚡ Triggers criados ({len(triggers)}):")
        for trigger in triggers:
            print(f"   • {trigger[0]}")
    
    conn.close()
    
    print("\n" + "="*60)
    print("✅ BANCO DE DADOS CRIADO COM SUCESSO!")
    print("="*60)
    print(f"\n📂 Localização: {DB_PATH}\n")

if __name__ == "__main__":
    try:
        criar_banco()
    except Exception as e:
        print(f"\n❌ Erro ao criar banco de dados: {e}")
        import traceback
        traceback.print_exc()
