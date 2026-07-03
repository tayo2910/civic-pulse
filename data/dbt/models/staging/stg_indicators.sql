SELECT
  id::text,
  project_id::text,
  name,
  target_value,
  actual_value,
  unit,
  frequency,
  created_at
FROM public.indicators
