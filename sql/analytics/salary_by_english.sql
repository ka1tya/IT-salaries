select english, count(response_id) as people, percentile_cont(0.5) within group (order by salary_usd) as median_salary
from response
join survey using (survey_id)
where in_ukraine and period = '2026-06-01'
group by english
having count(response_id) >= 100
order by median_salary desc;

-- Те саме, але тільки для Middle-розробників, оскільки у першому запиті змішані всі професії й рівні, тож незрозуміло, що саме дає різницю.
-- having тут немає, бо в Advanced лише 90 анкет і ця група зникла б
select english, count(response_id) as people, percentile_cont(0.5) within group (order by salary_usd) as median_salary
from response
join survey using (survey_id)
where in_ukraine and period = '2026-06-01'
and category = 'Software Engineering' and title = 'Middle'
group by english
order by median_salary desc;