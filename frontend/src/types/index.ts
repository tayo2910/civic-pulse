export interface User {
  id: string;
  email: string;
  full_name: string;
  role: string;
  is_active: boolean;
  organization: string | null;
}

export interface Beneficiary {
  id: string;
  external_id: string | null;
  full_name: string;
  date_of_birth: string | null;
  gender: string | null;
  phone: string | null;
  email: string | null;
  address: string | null;
  location: string | null;
  registration_date: string | null;
  status: string;
  notes: string | null;
  created_at: string;
  updated_at: string;
}

export interface Project {
  id: string;
  name: string;
  description: string | null;
  code: string | null;
  status: string;
  start_date: string | null;
  end_date: string | null;
  budget: number | null;
  donor: string | null;
  sector: string | null;
  location: string | null;
  manager_id: string | null;
  created_at: string;
  updated_at: string;
}

export interface Activity {
  id: string;
  project_id: string;
  name: string;
  description: string | null;
  activity_date: string | null;
  status: string;
  location: string | null;
  beneficiaries_count: number;
  conducted_by: string | null;
  notes: string | null;
  created_at: string;
  updated_at: string;
}

export interface Assessment {
  id: string;
  beneficiary_id: string;
  assessment_type: string;
  assessment_date: string;
  responses: Record<string, unknown>;
  score: string | null;
  conducted_by: string | null;
  notes: string | null;
  created_at: string;
  updated_at: string;
}

export interface Case {
  id: string;
  beneficiary_id: string;
  case_type: string;
  priority: string;
  status: string;
  description: string | null;
  assigned_to: string | null;
  resolution: string | null;
  created_at: string;
  updated_at: string;
}

export interface Indicator {
  id: string;
  project_id: string;
  name: string;
  description: string | null;
  target_value: number | null;
  actual_value: number | null;
  unit: string | null;
  frequency: string;
  data_source: string | null;
  disaggregation: Record<string, unknown>;
  created_at: string;
  updated_at: string;
}

export interface Report {
  id: string;
  title: string;
  type: string;
  project_id: string | null;
  parameters: Record<string, unknown>;
  file_url: string | null;
  status: string;
  generated_by: string | null;
  created_at: string;
  updated_at: string;
}
