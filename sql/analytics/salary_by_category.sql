/*
Маленькі категорії (до 100 анкет) відкинула, оскільки там кілька людей можуть змінити всю картину.
Джуніорів і сеньйорів у категоріях різна кількість, тому за рівнями порівнюю окремо в salary_by_category_and_title.sql.
*/
select category, count(response_id) as people, percentile_cont(0.5) within group (order by salary_usd) as median_salary
from response
join survey using (survey_id)
where in_ukraine and period = '2026-06-01'
group by category
having count(response_id) >= 100
order by median_salary desc;