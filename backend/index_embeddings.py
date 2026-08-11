from sqlalchemy import text

from backend.database import engine, initialize_database
from backend.ollama_client import embed_text
from backend.settings import EMBEDDING_MODEL


def main() -> None:
    initialize_database()

    with engine.begin() as connection:
        rows = connection.execute(
            text("SELECT game_id, summary FROM games ORDER BY game_id")
        ).mappings().all()

        if not rows:
            raise RuntimeError("No games found. Run `python -m backend.ingest` first.")

        for number, row in enumerate(rows, start=1):
            vector = embed_text(EMBEDDING_MODEL, row["summary"])
            if len(vector) != 768:
                raise ValueError(
                    f"Expected a 768-dimensional embedding, received {len(vector)}."
                )
            connection.execute(
                text("UPDATE games SET embedding = (:embedding)::vector WHERE game_id = :game_id"),
                {"embedding": vector, "game_id": row["game_id"]},
            )
            print(f"Embedded {number}/{len(rows)} games", end="\r")

        connection.execute(
            text(
                '''
                CREATE INDEX IF NOT EXISTS games_embedding_hnsw
                ON games USING hnsw (embedding vector_cosine_ops)
                '''
            )
        )

    print(f"\nIndexed {len(rows)} game summaries.")


if __name__ == "__main__":
    main()
