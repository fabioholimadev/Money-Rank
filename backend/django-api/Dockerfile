# API Django do Money Rank (Render, serviço Docker).
#
# O Cloud SQL Auth Proxy roda dentro do contêiner e liga a API ao PostgreSQL do
# Cloud SQL sem abrir o banco para a internet: ele se autentica com a mesma
# conta de serviço do Firebase que a API usa (variáveis FIREBASE_*).
FROM gcr.io/cloud-sql-connectors/cloud-sql-proxy:2.28.1 AS proxy

FROM python:3.14-slim
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1
WORKDIR /app
RUN groupadd --system app && useradd --system --gid app --home /app app
COPY --from=proxy /cloud-sql-proxy /usr/local/bin/cloud-sql-proxy
COPY requirements.txt ./
RUN pip install -r requirements.txt
COPY --chown=app:app . ./
RUN chmod +x docker/start.sh
USER app
EXPOSE 8000
CMD ["docker/start.sh"]
