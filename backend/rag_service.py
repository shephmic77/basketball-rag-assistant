from sqlalchemy import text

from backend.database import engine
from backend.ollama_client import embed_text, generate_text
from backend.settings import CHAT_MODEL, EMBEDDING_MODEL, TOP_K


def retrieve(question: str, limit: int = TOP_K) -> list[dict]:
    question_vector = embed_text(EMBEDDING_MODEL, question)

    query = text(
        '''
        SELECT
            game_id,
            game_date,
            home_team,
            away_team,
            home_points,
            away_points,
            home_top_scorer,
            home_top_scorer_points,
            away_top_scorer,
            away_top_scorer_points,
            summary,
            1 - (embedding <=> (:query_vector)::vector) AS similarity
        FROM games
        WHERE embedding IS NOT NULL
        ORDER BY embedding <=> (:query_vector)::vector
        LIMIT :limit
        '''
    )

    with engine.begin() as connection:
        rows = connection.execute(
            query,
            {"query_vector": question_vector, "limit": limit},
        ).mappings().all()

    return [dict(row) for row in rows]


def answer_question(question: str) -> dict:
    evidence = retrieve(question)

    if not evidence:
        return {
            "answer": "No indexed game data is available yet.",
            "evidence": [],
        }

    context = "\n".join(
        f"[Game {row['game_id']}] {row['summary']}" for row in evidence
    )

    prompt = f'''
You are a basketball statistics assistant.
Answer the user's question using only the evidence below.

Rules:
- Do not use outside basketball knowledge.
- If the evidence does not contain enough information, say so.
- Keep the answer concise.
- Cite supporting records inline as [Game ID].
- Never invent a score, player, team, date, or statistic.

EVIDENCE:
{context}

QUESTION:
{question}

ANSWER:
'''.strip()

    response = generate_text(CHAT_MODEL, prompt)

    return {
        "answer": response,
        "evidence": [
            {
                "game_id": row["game_id"],
                "date": str(row["game_date"]),
                "matchup": f"{row['away_team']} at {row['home_team']}",
                "score": f"{row['away_points']}-{row['home_points']}",
                "similarity": round(float(row["similarity"]), 4),
            }
            for row in evidence
        ],
    }
