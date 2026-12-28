from pathlib import Path

SCHEMA_FILE = Path(__file__).parents[1] / "sql" / "001_schema.sql"

SAVE_SURVEY = "insert into survey (period) values (%s) on conflict (period) do nothing"
GET_SURVEY_ID = "select survey_id from survey where period = %s"
DELETE_RESPONSES = "delete from response where survey_id = %s"

SAVE_RESPONSE = """
    insert into response (
        survey_id, salary_usd, title, category, position, language,
        company_type, experience_years, english, in_ukraine
    )
    values (
        %(survey_id)s, %(salary_usd)s, %(title)s, %(category)s, %(position)s, %(language)s,
        %(company_type)s, %(experience_years)s, %(english)s, %(in_ukraine)s
    )
"""

def create_tables(conn):
    conn.execute(SCHEMA_FILE.read_text(encoding="utf-8"))
    conn.commit()

def save_survey(conn, period, df):
    conn.execute(SAVE_SURVEY, [period])
    survey_id = conn.execute(GET_SURVEY_ID, [period]).fetchone()[0]

    df = df.astype(object).where(df.notna(), None)
    df["survey_id"] = survey_id

    conn.execute(DELETE_RESPONSES, [survey_id])
    with conn.cursor() as cur: 
        cur.executemany(SAVE_RESPONSE, df.to_dict("records"))
    conn.commit()