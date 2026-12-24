create table if not exists survey (
    survey_id int generated always as identity primary key,
    period date not null unique
);

create table if not exists response (
    response_id int generated always as identity primary key,
    survey_id int not null references survey,
    salary_usd numeric(8, 2) not null check (salary_usd > 0),
    title varchar(50),
    category varchar(100),
    position varchar(100),
    language varchar(100),
    company_type varchar(100),
    experience_years numeric(4, 2),
    english varchar(30),
    in_ukraine boolean not null
);