WITH project_activities AS (
  SELECT
    p.id AS project_id,
    p.name AS project_name,
    p.status,
    p.budget,
    p.donor,
    p.sector,
    COUNT(DISTINCT a.id) AS total_activities,
    SUM(a.beneficiaries_count) AS total_beneficiaries_reached,
    COUNT(DISTINCT i.id) AS total_indicators,
    AVG(i.actual_value / NULLIF(i.target_value, 0)) * 100 AS avg_achievement_pct
  FROM {{ ref('stg_projects') }} p
  LEFT JOIN {{ ref('stg_activities') }} a ON a.project_id = p.id
  LEFT JOIN {{ ref('stg_indicators') }} i ON i.project_id = p.id
  GROUP BY 1, 2, 3, 4, 5, 6
)
SELECT * FROM project_activities
