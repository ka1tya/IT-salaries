select period, count(response_id) as people, percentile_cont(0.5) within group (order by salary_usd) as median_salary
from response
join survey using (survey_id)
where in_ukraine
group by period
order by period;

/*
Загальна медіана зросла, але джуніорів серед відповідей поменшало.
Щоб побачити, чи змінилася сама зарплатня, дивлюся на кожен рівень окремо.
*/
select title, period, count(response_id) as people, percentile_cont(0.5) within group (order by salary_usd) as median_salary
from response
join survey using (survey_id)
where in_ukraine and title in ('Junior', 'Middle', 'Senior' )
group by title, period
having count(response_id) >= 100
order by title, period;