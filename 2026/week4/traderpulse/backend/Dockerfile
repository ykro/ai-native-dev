# Etapa 1: instala las dependencias en un prefijo aparte
FROM python:3.12-slim AS builder
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends build-essential \
    && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# Etapa 2: imagen final, sin compilador y sin root
FROM python:3.12-slim
WORKDIR /app
COPY --from=builder /install /usr/local
COPY . backend/
RUN useradd -m appuser && chown -R appuser /app
USER appuser
# Cloud Run usa el puerto 8080
EXPOSE 8080
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8080"]
