import pandas as pd
from src.config import CATEGORIES, EXPERIENCE, MAX_SALARY, MIN_SALARY, TITLES

def parse_experience(text):
    if pd.isna(text):
        return None
    if text in EXPERIENCE:
        return EXPERIENCE[text]
    return float(text.split()[0])

def select_columns(raw, columns):
    df = pd.DataFrame()
    for name, number in columns.items():
        df[name] = raw.iloc[:, number].str.strip()
    return df

def clean(df):
    working = df["employment"].str.startswith(("Працюю", "Я контрактор", "Я фрилансер"))
    df = df[working].copy()

    df["salary_usd"] = pd.to_numeric(df["salary_usd"].str.replace(",", "."), errors="coerce")
    df = df[df["salary_usd"].between(MIN_SALARY, MAX_SALARY)].copy()

    df["title"] = df["title"].replace(TITLES)
    df["category"] = df["category"].replace(CATEGORIES)
    df["experience_years"] = df["experience_years"].map(parse_experience)
    df["in_ukraine"] = df["country"] == "В Україні"
    return df.drop(columns=["employment", "country"])