SELECT
  id::text,
  project_id::text,
  name,
  activity_date,
  status,
  location,
  beneficiaries_count,
  created_at
FROM public.activities
