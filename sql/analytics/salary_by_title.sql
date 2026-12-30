-- Рахую медіану, бо середнє сильно тягнуть угору кілька дуже високих зарплат
select title, count(response_id) as people, percentile_cont(0.5) within group (order by salary_usd) as median_salary
from response
join survey using (survey_id)
where in_ukraine and period = '2026-06-01'
group by title
order by median_salary asc;