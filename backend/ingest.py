import pandas as pd
from sqlalchemy import text

from backend.database import engine, initialize_database
from backend.settings import DATA_FILE


REQUIRED_COLUMNS = {
    "game_id",
    "game_date",
    "home_team",
    "away_team",
    "home_points",
    "away_points",
    "home_top_scorer",
    "home_top_scorer_points",
    "away_top_scorer",
    "away_top_scorer_points",
}


def make_summary(row) -> str:
    winner = row.home_team if row.home_points > row.away_points else row.away_team
    loser = row.away_team if row.home_points > row.away_points else row.home_team
    return (
        f"On {row.game_date}, {row.away_team} played at {row.home_team}. "
        f"The final score was {row.home_team} {row.home_points}, "
        f"{row.away_team} {row.away_points}. {winner} defeated {loser}. "
        f"{row.home_team}'s leading scorer was {row.home_top_scorer} "
        f"with {row.home_top_scorer_points} points. "
        f"{row.away_team}'s leading scorer was {row.away_top_scorer} "
        f"with {row.away_top_scorer_points} points."
    )


def main() -> None:
    initialize_database()
    frame = pd.read_csv(DATA_FILE)

    missing = REQUIRED_COLUMNS - set(frame.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    frame["summary"] = frame.apply(make_summary, axis=1)

    with engine.begin() as connection:
        connection.execute(text("TRUNCATE TABLE games"))
        for row in frame.to_dict(orient="records"):
            connection.execute(
                text(
                    '''
                    INSERT INTO games (
                        game_id, game_date, home_team, away_team,
                        home_points, away_points,
                        home_top_scorer, home_top_scorer_points,
                        away_top_scorer, away_top_scorer_points,
                        summary
                    )
                    VALUES (
                        :game_id, :game_date, :home_team, :away_team,
                        :home_points, :away_points,
                        :home_top_scorer, :home_top_scorer_points,
                        :away_top_scorer, :away_top_scorer_points,
                        :summary
                    )
                    '''
                ),
                row,
            )

    print(f"Loaded {len(frame)} basketball games from {DATA_FILE}.")


if __name__ == "__main__":
    main()
