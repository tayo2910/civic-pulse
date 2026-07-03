SELECT
  gender,
  location,
  status,
  COUNT(*) AS total_beneficiaries,
  MIN(registration_date) AS earliest_registration,
  MAX(registration_date) AS latest_registration
FROM {{ ref('stg_beneficiaries') }}
GROUP BY GROUPING SETS ((gender), (location), (status), ())
