-- Порівнюю розробку, QA й аналітику на однакових рівнях, бо частка сеньйорів у них різна
select title, category, count(response_id) as people, percentile_cont(0.5) within group (order by salary_usd) as median_salary
from response
join survey using (survey_id)
where in_ukraine and period = '2026-06-01' and category in ('Software Engineering', 'QA', 'Analytics')
and title in ('Junior', 'Middle', 'Senior')
group by title, category
having count(response_id) >= 100
order by category, median_salary desc;