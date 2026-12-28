import httpx
import pandas as pd
import psycopg
from io import BytesIO
from src import config, db
from src.clean import clean, select_columns

def download(survey):
    response = httpx.get(f"{config.DATA_URL}/{survey['file']}", timeout=60)
    response.raise_for_status()
    return pd.read_csv(BytesIO(response.content), encoding=survey["encoding"], dtype=str)

def main():
    with psycopg.connect(config.DATABASE_URL) as conn:
        db.create_tables(conn)
        for survey in config.SURVEYS:
            raw = download(survey)
            df = clean(select_columns(raw, survey["columns"]))
            db.save_survey(conn, survey["period"], df)
            print(f"{survey['period']}: {len(df)} of {len(raw)} answers saved")

if __name__ == "__main__":
    main()