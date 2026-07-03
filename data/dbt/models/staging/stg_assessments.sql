SELECT
  id::text,
  beneficiary_id::text,
  assessment_type,
  assessment_date,
  score,
  created_at
FROM public.assessments
