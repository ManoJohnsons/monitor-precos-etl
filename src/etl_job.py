import requests
from bs4 import BeautifulSoup
import psycopg2
from datetime import datetime
import os
import logging
from dotenv import load_dotenv

# --- Carregando variáveis de ambiente ---
basedir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(basedir, '.env'))

# --- Configração de Logs ---
log_path = os.path.join(basedir, 'logs', 'app.log')

logging.basicConfig(
    filename=log_path,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# --- Configurações do Banco (Docker) ---
DB_CONFIG = {
    'dbname': os.getenv('DB_NAME'),
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASSWORD'),
    'host': os.getenv('DB_HOST'),
    'port': os.getenv('DB_PORT')
}

URL = 'http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html'

def get_db_connection():
    """
    Função utilitária para se conectar ao banco.
    """
    return psycopg2.connect(**DB_CONFIG)

def verify_table_exists():
    """
    Verifica se a tabela existe, caso não exista esta função se encarrega de cria-la.
    """
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        sql_create = """
        CREATE TABLE IF NOT EXISTS historico_precos (
            id SERIAL PRIMARY KEY,
            data_coleta TIMESTAMP,
            titulo VARCHAR(255),
            preco DECIMAL(10, 2)
        );
        """
        cursor.execute(sql_create)
        
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        logging.error(f"Erro ao criar tabela: {e}")
        print(f"Erro crítico no banco: {e}")
        exit()

def job_principal():
    """
    Função principal que realiza o pipeline ETL inteiro.
    """
    logging.info("--- INICIANDO JOB ETL ---")
    
    verify_table_exists()
    
    try:
        # EXTRAÇÃO
        response = requests.get(URL)
        if response.status_code != 200:
            logging.error(f"Erro HTTP ao acessar site: {response.status_code}")
            return
    
        # TRANSFORMAÇÃO
        soup = BeautifulSoup(response.content, 'html.parser')
        title = soup.find('h1').text
        price_text = soup.find('p', class_='price_color').text
        price = float(price_text.replace('£', ''))
        
        # CARGA
        conn = get_db_connection()
        cursor = conn.cursor()
        
        sql = "INSERT INTO historico_precos (data_coleta, titulo, preco) VALUES (%s, %s, %s)"
        cursor.execute(sql, (datetime.now(), title, price))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        logging.info(f"Sucesso: {title} | Preço: {price}")
    
    except Exception as e:
        logging.error(f"Falha crítica no processo: {e}")
        print(f"Erro: {e}")
        
if __name__ == "__main__":
    job_principal()