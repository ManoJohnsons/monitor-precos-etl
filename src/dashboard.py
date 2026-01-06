import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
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
        # Formatação
        plt.style.use('dark_background')
        
        # Cores
        background_color = '#1e1e2e'
        line_color = '#00f2ff'
        fill_color = '#00f2ff'
        mean_color = '#ff0055' 
        
        fig, ax = plt.subplots(figsize=(12, 6))
        fig.patch.set_facecolor(background_color)
        ax.set_facecolor(background_color)
        
        # Plotagem: Eixo X = Data, Eixo Y = Preco
        ax.plot(df['data_coleta'], df['preco'], color=line_color, linewidth=2, label='Preço (£)')
        ax.fill_between(df['data_coleta'], df['preco'], color=fill_color, alpha=0.1)
        
        # Títulos e Labels
        ax.set_title('Variação de Preço: A Light in the Attic', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Período', fontsize=12)
        ax.set_ylabel('Preço (£)', fontsize=12)
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%d/%m'))
        plt.xticks(rotation=0)
        
        # Linha de média
        mean = df['preco'].mean()
        ax.axhline(mean, color=mean_color, linestyle='--', linewidth=1.5, label=f'Média (£{mean:.2f})')
        
        ax.grid(True, color='#444444', linestyle=':', alpha=0.5)
        
        # Remove as bordas feias do gráfico (spines)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['bottom'].set_color('#ffffff')
        ax.spines['left'].set_color('#ffffff')
        
        ax.legend(facecolor=background_color, edgecolor='none')
        
        plt.tight_layout()
    
        # Exibir
        print("Abrindo janela do gráfico...")
        plt.show()

    except Exception as e:
        print(f"Erro ao gerar dashboard: {e}")
        
if __name__ == "__main__":
    generate_graph()