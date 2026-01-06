import pandas as pd
import matplotlib.pyplot as plt
import psycopg2
import os
from dotenv import load_dotenv

# --- Carregando variáveis de ambiente ---
basedir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(basedir, '.env'))

# --- Configurações do Banco (Docker) ---
DB_CONFIG = {
    'dbname': os.getenv('DB_NAME'),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'host': os.getenv('DB_HOST'),
    'port': os.getenv('DB_PORT')
}

def get_db_connection():
    """
    Função utilitária para se conectar ao banco.
    """
    return psycopg2.connect(**DB_CONFIG)

def generate_graph():
    """
    Função que lê os dados do banco e plota o gráfico de histórico de preços.
    """
    print("Conectando ao PostgreSQL...")
    try:
        conn = get_db_connection()
        
        query = "SELECT data_coleta, preco FROM historico_precos ORDER BY data_coleta ASC"
        df = pd.read_sql_query(query, conn)
        
        conn.close()
        
        if df.empty:
            print("O banco de dados está vazio! Rode o etl_job.py algumas vezes primeiro.")
            return
        
        # Tratamento de Tipos, só por precaução
        df['data_coleta'] = pd.to_datetime(df['data_coleta'])
    
        # Criando o gráfico
        plt.figure(figsize=(10, 6)) # Define o tamanho da imagem (10x6 polegadas)
    
        # Plotagem: Eixo X = Data, Eixo Y = Preco
        # marker='o' coloca uma bolinha em cada ponto de dados
        plt.plot(df['data_coleta'], df['preco'], marker='o', linestyle='-', color='#2c3e50')
    
        # Formatação
        plt.title('Variação de Preço: A Light in the Attic', fontsize=14)
        plt.xlabel('Data da Coleta')
        plt.ylabel('Preço (£)')
        plt.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
    
        # Exibir
        print("Abrindo janela do gráfico...")
        plt.show()

    except Exception as e:
        print(f"Erro ao gerar dashboard: {e}")
        
if __name__ == "__main__":
    generate_graph()