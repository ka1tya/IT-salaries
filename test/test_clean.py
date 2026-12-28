import pandas as pd
import pytest
from src.clean import clean, parse_experience, select_columns

def make_answer(**changes):
    answer = {
        "employment": "Працюю в ІТ сфері",
        "salary_usd": "1500",
        "title": "Junior",
        "category": "QA",
        "experience_years": "1 рік",
        "country": "В Україні",
    }
    answer.update(changes)
    return pd.DataFrame([answer])

@pytest.mark.parametrize(("text", "years"), [("3.0", 3), ("5 років", 5), ("Пів року", 0.5), ("Понад 20 років", 20), ("-99", None)],)
def test_parse_experience(text, years):
    assert parse_experience(text) == years

def test_select_columns_by_number():
    raw = pd.DataFrame({"a": ["x"], "b": [" 1500 "]})
    df = select_columns(raw, {"salary_usd": 1})
    assert df.to_dict("records") == [{"salary_usd": "1500"}]

def test_clean_keeps_working_person():
    row = clean(make_answer()).iloc[0]
    assert row["salary_usd"] == 1500
    assert row["experience_years"] == 1
    assert row["in_ukraine"]
    assert row["category"] == "QA"

def test_clean_removes_people_without_job():
    assert clean(make_answer(employment="Тимчасово не працюю")).empty

@pytest.mark.parametrize("salary", ["0", "50", "43500", "багато"])
def test_clean_removes_wrong_salary(salary):
    assert clean(make_answer(salary_usd=salary)).empty

def test_clean_reads_salary_with_comma():
    assert clean(make_answer(salary_usd="3657,5")).iloc[0]["salary_usd"] == 3657.5

def test_clean_uses_one_name_for_title():
    assert clean(make_answer(title="Lead / Team Lead")).iloc[0]["title"] == "Team Lead"

def test_clean_uses_one_name_for_category():
    assert clean(make_answer(category="SE")).iloc[0]["category"] == "Software Engineering"