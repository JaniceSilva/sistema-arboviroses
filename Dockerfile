# Dockerfile
FROM python:3.9-slim

WORKDIR /app

# Dependências do sistema
RUN apt-get update && apt-get install -y \
    postgresql-client \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Dependências Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Código da aplicação
COPY . .

# Variáveis de ambiente
ENV PYTHONPATH=/app
ENV DATABASE_URL=postgresql://arb_user:14Px7q3HIIqfV4Zq2XCiMjiJuL4N2U0i@dpg-d1nd7nffte5s73f6o410-a.oregon-postgres.render.com/arboviroses_db_pkgd

# Porta da aplicação
EXPOSE 8000

# Script de inicialização
CMD ["python", "src/main.py"]