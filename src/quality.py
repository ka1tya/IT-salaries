import sys
import psycopg
from src.config import DATABASE_URL

CHECKS = {
    "missing surveys": "select 4 - count(*) from survey",
    "surveys with too few answers": """
        select count(*) from survey s
        where (select count(*) from response r where r.survey_id = s.survey_id) < 10000
    """,
    "impossible salaries": """
        select count(*) from response
        where salary_usd not between 100 and 20000
    """,
    "impossible experience": """
        select count(*) from response
        where experience_years not between 0 and 20
    """,
    "unknown titles": """
        select count(*) from response
        where title is null or title not in (
            'Trainee', 'Junior', 'Middle', 'Senior', 'Team Lead', 'Tech Lead', 'Staff',
            'Principal', 'Architect', 'Manager', 'Head', 'C-level', 'Consultant', 'Немає тайтлу'
        )
    """,
    "unknown english levels": """
        select count(*) from response
        where english is null or english not in (
            'Не знаю взагалі', 'Elementary', 'Pre-Intermediate',
            'Intermediate', 'Upper-Intermediate', 'Advanced'
        )
    """,
}

def main():
    has_problems = False
    with psycopg.connect(DATABASE_URL) as conn:
        for name, query in CHECKS.items():
            problems = conn.execute(query).fetchone()[0]
            if problems == 0:
                print(f"OK {name}")
            else:
                print(f"FAIL {name}: {problems}")
                has_problems = True
    if has_problems:
        sys.exit(1)

if __name__ == "__main__":
    main()