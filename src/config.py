import os

DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql://salaries:salaries@localhost:55433/IT-salaries"
)

DATA_URL = (
    "https://raw.githubusercontent.com/devua/csv/5870fcfdcd25d6f23c9c00b88396a3db7643c413/salaries"
)

SURVEYS = [
    {
        "period": "2024-12-01",
        "file": "2024_dec_raw.csv",
        "encoding": "utf-8",
        "columns": {
            "employment": 1,
            "salary_usd": 2,
            "title": 3,
            "category": 4,
            "position": 5,
            "language": 7,
            "company_type": 8,
            "experience_years": 9,
            "english": 10,
            "country": 11,
        },
    },
    {
        "period": "2025-06-01",
        "file": "2025_june_raw.csv",
        "encoding": "cp1251",
        "columns": {
            "employment": 1,
            "salary_usd": 2,
            "title": 4,
            "category": 5,
            "position": 6,
            "language": 10,
            "company_type": 11,
            "experience_years": 13,
            "english": 14,
            "country": 15,
        },
    },
    {
        "period": "2025-12-01",
        "file": "2025_dec_raw.csv",
        "encoding": "utf-8",
        "columns": {
            "employment": 1,
            "salary_usd": 2,
            "title": 4,
            "category": 5,
            "position": 6,
            "language": 10,
            "company_type": 11,
            "experience_years": 13,
            "english": 14,
            "country": 17,
        },
    },
    {
        "period": "2026-06-01",
        "file": "2026_june_raw.csv",
        "encoding": "utf-8",
        "columns": {
            "employment": 1,
            "salary_usd": 2,
            "title": 6,
            "category": 5,
            "position": 7,
            "language": 9,
            "company_type": 34,
            "experience_years": 36,
            "english": 37,
            "country": 39,
        },
    },
]

MIN_SALARY = 100
MAX_SALARY = 20000

TITLES = {
    "Lead": "Team Lead",
    "Lead/Team Lead": "Team Lead",
    "Lead / Team Lead": "Team Lead",
    "Team Lead (for SE & QA: Lead + Team Lead)": "Team Lead",
    "Technical Lead": "Tech Lead",
    "CEO / C-level (Chief) / Director / VP": "C-level",
    "Intern/Trainee": "Trainee",
    "Consultant / External Expert": "Consultant",
}

EXPERIENCE = {
    "Менше як 3 місяці": 0.1,
    "3 місяці": 0.25,
    "Пів року": 0.5,
    "Півтора роки": 1.5,
    "15-20 років": 18,
    "Понад 20 років": 20,
    "-99": None,
}

CATEGORIES = {
    "SE": "Software Engineering",
    "Software Engineer / Developer (frontend, backend, mobile, gamedev, embedded etc)": "Software Engineering",
    "Software Engineering & Architecture": "Software Engineering",
    "Analyst": "Analytics",
    "DS": "DS / AI / ML / Data Engineering",
    "Data Science": "DS / AI / ML / Data Engineering",
    "DevOps": "DevOps & SRE",
    "Project Mgmt": "Project Management",
    "Product Mgmt": "Product Management",
    "Agile Mgmt": "Agile Management",
    "Other Mgmt": "Other Management",
    "Other mgmt": "Other Management",
    "UI/UX Design": "UI/UX / Product Design",
    "UI/UX, Product Design": "UI/UX / Product Design",
    "Product Design": "UI/UX / Product Design",
    "Design": "Graphic/Other Design",
    "Graphic / Motion / Web / Other Design": "Graphic/Other Design",
    "Game design": "Game Design",
    "HR": "HR, Recruiting, L&D",
    "Rcrt": "HR, Recruiting, L&D",
    "Recruitment": "HR, Recruiting, L&D",
    "LD": "HR, Recruiting, L&D",
    "Learning and Development": "HR, Recruiting, L&D",
    "Support": "Support, Customer Success",
    "Support (other)": "Support, Customer Success",
    "Customer Support": "Support, Customer Success",
    "Customer support": "Support, Customer Success",
    "Customer Success": "Support, Customer Success",
    "Technical Support": "Support, Customer Success",
    "Brand": "Brand, PR, Content",
    "Brand, PR, Communications": "Brand, PR, Content",
    "Sales": "Sales & BizDev",
    "Finance": "Finance & Accounting",
    "Finance /Accounting /Internal Audit": "Finance & Accounting",
    "Office manager / Admin / Assistant": "Office Management",
    "Tech Wr./Lclz": "Tech writer & Localization",
    "Consultant": "Other Engineering & Consulting",
    "Other Engineering": "Other Engineering & Consulting",
}