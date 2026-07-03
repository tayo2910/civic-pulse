SELECT
  id::text,
  name,
  code,
  status,
  start_date,
  end_date,
  budget,
  donor,
  sector,
  location,
  created_at
FROM public.projects
