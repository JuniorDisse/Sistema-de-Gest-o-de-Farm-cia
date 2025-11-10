import sqlite3
import hashlib
from datetime import datetime 

# --- Configurações ---
DB_FILE = "sistemaFarmacia.db"

def conectar():
    """Conecta ao banco de dados SQLite."""
    return sqlite3.connect(DB_FILE)

def criar_tabelas():
    """Cria as tabelas Usuario, Medicamento e Vendas."""
    conn = conectar()
    cursor = conn.cursor()

    # Tabela 1: USUARIO
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS usuario (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        funcao TEXT NOT NULL,
        senha TEXT NOT NULL 
    )
    ''')
    
    # Tabela 2: MEDICAMENTO
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS medicamento (
        id_medicamento INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        fornecedor TEXT NOT NULL,
        preco_compra REAL,
        preco_venda REAL,
        quantidade INTEGER,
        validade DATE,
        codbarra TEXT UNIQUE 
    )
    ''')
    
    # Tabela 3: VENDAS
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS vendas (
        id_vendas INTEGER PRIMARY KEY AUTOINCREMENT,
        quantidade INTEGER NOT NULL,
        preco_unitario REAL, 
        data_venda DATETIME NOT NULL, 
        medicamento_id INTEGER NOT NULL,
        funcionario_id INTEGER NOT NULL,
        FOREIGN KEY (medicamento_id) REFERENCES medicamento(id_medicamento)
            ON DELETE RESTRICT ON UPDATE CASCADE,
        FOREIGN KEY (funcionario_id) REFERENCES usuario(id)
            ON DELETE RESTRICT ON UPDATE CASCADE
    )
    ''')
    
    conn.commit()
    conn.close()

def inserir_usuario_padrao(nome, funcao, senha):
    """Insere um usuário padrão (admin) se a tabela estiver vazia."""
    conn = conectar()
    cursor = conn.cursor()
    
    cursor.execute("SELECT id FROM usuario LIMIT 1")
    if cursor.fetchone() is None:
        # A senha idealmente seria criptografada (hashlib.sha256(senha.encode()).hexdigest())
        print(f"Inserindo usuário padrão: {nome} (Senha: {senha})")
        cursor.execute("INSERT INTO usuario (nome, funcao, senha) VALUES (?, ?, ?)", 
                       (nome, funcao, senha))
        conn.commit()
    
    conn.close()


if __name__ == "__main__":
    try:
        criar_tabelas()
        inserir_usuario_padrao("admin", "Gerente", "123")
        print("✅ Banco de dados inicializado com sucesso!")
        print(f"Arquivo do Banco de Dados: {DB_FILE}")
        print("Usuário padrão criado: admin / 123")
    except sqlite3.Error as e:
        print(f"❌ Erro ao inicializar o banco de dados: {e}")