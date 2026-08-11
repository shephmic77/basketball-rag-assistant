import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://basketball:basketball@localhost:5432/basketball",
)
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "nomic-embed-text")
CHAT_MODEL = os.getenv("CHAT_MODEL", "llama3.2:3b")
DATA_FILE = os.getenv("DATA_FILE", "data/games.csv")
TOP_K = int(os.getenv("TOP_K", "6"))
