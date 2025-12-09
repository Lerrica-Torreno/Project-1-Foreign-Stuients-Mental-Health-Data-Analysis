CREATE SCHEMA project1; 
SELECT 
	stay_cate AS stay, 
    stay AS count_int,
    ROUND(AVG(todep), 2) AS average_phq,
    ROUND(AVG(tosc), 2) AS average_scs,
    ROUND(AVG(toas), 2) AS average_as
FROM project1.`cleaned_dataset`
GROUP BY stay_cate, stay 
ORDER BY count_int DESC; 