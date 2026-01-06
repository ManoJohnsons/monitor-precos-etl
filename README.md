# 📈 Monitor de Preços - Pipeline ETL com Python e PostgreSQL

Este projeto é uma solução completa de **Engenharia de Dados e Automação** desenvolvida para monitorar flutuações de preços em e-commerces.

O sistema executa um pipeline ETL (Extract, Transform, Load) automatizado, persistindo dados históricos em um banco PostgreSQL containerizado e oferecendo visualização gráfica para análise de tendências.

## 🛠 Tecnologias Utilizadas

* **Linguagem:** Python 3.11+
* **Coleta de Dados:** Requests & BeautifulSoup4
* **Banco de Dados:** PostgreSQL 15 (via Docker)
* **Infraestrutura:** Docker Compose
* **Análise & Visualização:** Pandas & Matplotlib
* **Automação:** Linux Crontab (Scheduling)

## ⚙️ Arquitetura

1. **Ingestão:** O script `etl_job.py` acessa o site alvo e extrai o HTML.
2. **Processamento:** Limpeza de strings (moedas, espaços) e conversão de tipos (casting).
3. **Armazenamento:** Os dados tratados são inseridos numa tabela SQL no PostgreSQL.
4. **Agendamento:** Um Job no Crontab executa o script em intervalos definidos (ex: a cada 1 hora).

## 🚀 Como Rodar

### Pré-requisitos

* Docker e Docker Compose
* Python 3 e Virtualenv

### 1. Clonar e Configurar

#### Clone o repositório

```bash
git clone https://github.com/ManoJohnsons/monitor-precos.git
cd monitor-precos
```

#### Crie o ambiente virtual

```bash
python3 -m venv .venv
source .venv/bin/activate  # Linux/Mac
```

#### Instale as dependências

```bash
pip install -r requirements.txt
```

### 2. Configurar Variáveis de Ambiente

Copie o arquivo de exemplo e edite com suas credenciais:

```bash
cp .env.example .env
```

Edite o arquivo `.env` com suas configurações:

```env
DB_NAME=monitor_precos
DB_USER=postgres
DB_PASSWORD=sua_senha_segura
DB_HOST=localhost
DB_PORT=5432
```

### 3. Subir o Banco de Dados

Não é necessário instalar o PostgreSQL na máquina. Utilize o Docker:

```bash
docker-compose up -d
```

Isso iniciará o banco na porta 5432 com persistência de dados.

### 4. Executar o ETL (Manual)

Para testar a coleta de dados:

```bash
python3 src/etl_job.py
```

### 5. Visualizar os Dados

Para gerar o gráfico de histórico de preços:

```bash
python3 src/dashboard.py
```

## ⏰ Configuração de Automação (Cron)

Para deixar o bot rodando automaticamente no Linux:

Edite o crontab: `crontab -e`

Adicione a linha (e ajuste os caminhos de acordo com a sua máquina):

```bash
# Executa a cada 1 hora
0 * * * * /caminho/do/projeto/.venv/bin/python /caminho/do/projeto/src/etl_job.py >> /caminho/do/projeto/logs/cron.log 2>&1
```

Desenvolvido para fins de estudo em Engenharia de Dados e Backend.

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.
