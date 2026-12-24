# Basketball RAG Assistant

An independent portfolio project demonstrating an end-to-end retrieval-augmented generation (RAG) application for basketball statistics.

[Portfolio project card](https://michael-shepherd.vercel.app/?project=rag)

## Important provenance note

This repository was created as a new, independent project. It intentionally does **not** contain private internship-assessment data, assessment prompts, submission materials, proprietary starter files, organization branding, or source code copied from a private assessment.

The included dataset is synthetic and uses fictional teams and players. Replace it only with data that you have the right to use and redistribute.

## What it demonstrates

- Python and FastAPI API development
- PostgreSQL with the `pgvector` extension
- Semantic retrieval with vector embeddings
- Local LLM generation through Ollama
- RAG grounding and evidence display
- Docker / Docker Compose
- A lightweight browser chat interface
- Data ingestion and transformation with pandas

## Architecture

1. `data/games.csv` contains redistributable sample basketball records.
2. `backend/ingest.py` validates and loads records into PostgreSQL.
3. `backend/index_embeddings.py` creates a natural-language summary for each game and stores a vector embedding.
4. `backend/rag_service.py` embeds a user's question, retrieves similar game records with pgvector, and sends only those records to the local LLM.
5. `backend/api.py` exposes the chat endpoint and serves the browser UI.
6. `frontend/index.html` provides the chat interface and shows retrieved evidence.

## Prerequisites

- Docker Desktop
- About 4–6 GB of free disk space for Docker images and local Ollama models
- Enough RAM to run a small local LLM

## Quick start

From the project directory:

```bash
docker compose up -d database ollama
docker compose exec ollama ollama pull nomic-embed-text
docker compose exec ollama ollama pull llama3.2:3b
docker compose build app
docker compose run --rm app python -m backend.ingest
docker compose run --rm app python -m backend.index_embeddings
docker compose up -d app
```

Then open:

`http://localhost:8000`

On macOS/Linux you can instead run:

```bash
sh scripts/setup_models.sh
```

## Example questions

- Which team scored the most points in a single game?
- What was the closest game in the sample?
- Who led Harbor City in scoring?
- What happened when Metro Stars played Lake City?
- Which games did Coastal Waves win?

## API

Health check:

```bash
curl http://localhost:8000/health
```

Chat:

```bash
curl -X POST http://localhost:8000/api/chat   -H "Content-Type: application/json"   -d '{"question":"Who led Harbor City in scoring?"}'
```

## Using your own public data

Keep the same column names as `data/games.csv`, replace the synthetic rows with a dataset you are legally allowed to use, and rerun:

```bash
docker compose run --rm app python -m backend.ingest
docker compose run --rm app python -m backend.index_embeddings
```

## Potential cloud extension

A strong next step is deploying this architecture to AWS:

- S3 for raw data
- RDS PostgreSQL for structured/vector data
- ECS/Fargate or App Runner for the containerized API
- CloudWatch for logs
- GitHub Actions for CI/CD

That extension turns the project into a cloud/data-engineering portfolio piece without changing its central RAG workflow.

## License

Code is released under the [MIT License](LICENSE). Data from outside sources keeps its original terms.
