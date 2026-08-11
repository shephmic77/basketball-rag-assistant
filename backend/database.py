from sqlalchemy import create_engine, text
from backend.settings import DATABASE_URL

engine = create_engine(DATABASE_URL, pool_pre_ping=True)


def initialize_database() -> None:
    with engine.begin() as connection:
        connection.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
        connection.execute(
            text(
                '''
                CREATE TABLE IF NOT EXISTS games (
                    game_id INTEGER PRIMARY KEY,
                    game_date DATE NOT NULL,
                    home_team TEXT NOT NULL,
                    away_team TEXT NOT NULL,
                    home_points INTEGER NOT NULL,
                    away_points INTEGER NOT NULL,
                    home_top_scorer TEXT NOT NULL,
                    home_top_scorer_points INTEGER NOT NULL,
                    away_top_scorer TEXT NOT NULL,
                    away_top_scorer_points INTEGER NOT NULL,
                    summary TEXT NOT NULL,
                    embedding vector(768)
                )
                '''
            )
        )
