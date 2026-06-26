# Parte de uma imagem oficial enxuta com Python 3.11
FROM python:3.11-slim

# Define a pasta de trabalho dentro do contêiner
WORKDIR /app

# Copia e instala as dependências primeiro (aproveita o cache do Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o código e o modelo para dentro do contêiner
COPY app.py .
COPY modelo_diamantes.joblib .

# Abre a porta 8000
EXPOSE 8000

# Comando que liga a API quando o contêiner inicia
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
