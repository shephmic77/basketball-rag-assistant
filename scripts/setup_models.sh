#!/usr/bin/env sh
set -eu
docker compose up -d database ollama
echo "Waiting briefly for Ollama..."
sleep 5
docker compose exec ollama ollama pull nomic-embed-text
docker compose exec ollama ollama pull llama3.2:3b
docker compose build app
docker compose run --rm app python -m backend.ingest
docker compose run --rm app python -m backend.index_embeddings
docker compose up -d app
echo "Ready at http://localhost:8000"
