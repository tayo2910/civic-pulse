const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1";

async function request<T>(path: string, options: RequestInit = {}): Promise<T> {
  const token = typeof window !== "undefined" ? localStorage.getItem("token") : null;
  const headers: Record<string, string> = { ...(options.headers as Record<string, string>) };
  if (token) headers["Authorization"] = `Bearer ${token}`;
  if (!(options.body instanceof FormData)) headers["Content-Type"] = "application/json";
  const res = await fetch(`${API_BASE}${path}`, { ...options, headers });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(err.detail || "Request failed");
  }
  return res.json();
}

export const api = {
  auth: {
    login: (data: { email: string; password: string }) =>
      request<{ access_token: string; user: import("@/types").User }>("/auth/login", { method: "POST", body: JSON.stringify(data) }),
    register: (data: { email: string; password: string; full_name: string; role?: string }) =>
      request<import("@/types").User>("/auth/register", { method: "POST", body: JSON.stringify(data) }),
    me: () => request<import("@/types").User>("/auth/me"),
  },
  beneficiaries: {
    list: (params?: string) => request<import("@/types").Beneficiary[]>(`/beneficiaries?${params || ""}`),
    get: (id: string) => request<import("@/types").Beneficiary>(`/beneficiaries/${id}`),
    create: (data: Partial<import("@/types").Beneficiary>) => request<import("@/types").Beneficiary>("/beneficiaries", { method: "POST", body: JSON.stringify(data) }),
    update: (id: string, data: Partial<import("@/types").Beneficiary>) => request<import("@/types").Beneficiary>(`/beneficiaries/${id}`, { method: "PUT", body: JSON.stringify(data) }),
    delete: (id: string) => request<{ ok: boolean }>(`/beneficiaries/${id}`, { method: "DELETE" }),
  },
  projects: {
    list: (params?: string) => request<import("@/types").Project[]>(`/projects?${params || ""}`),
    get: (id: string) => request<import("@/types").Project>(`/projects/${id}`),
    create: (data: Partial<import("@/types").Project>) => request<import("@/types").Project>("/projects", { method: "POST", body: JSON.stringify(data) }),
    update: (id: string, data: Partial<import("@/types").Project>) => request<import("@/types").Project>(`/projects/${id}`, { method: "PUT", body: JSON.stringify(data) }),
    delete: (id: string) => request<{ ok: boolean }>(`/projects/${id}`, { method: "DELETE" }),
  },
  activities: {
    list: (params?: string) => request<import("@/types").Activity[]>(`/activities?${params || ""}`),
    get: (id: string) => request<import("@/types").Activity>(`/activities/${id}`),
    create: (data: Partial<import("@/types").Activity>) => request<import("@/types").Activity>("/activities", { method: "POST", body: JSON.stringify(data) }),
    update: (id: string, data: Partial<import("@/types").Activity>) => request<import("@/types").Activity>(`/activities/${id}`, { method: "PUT", body: JSON.stringify(data) }),
    delete: (id: string) => request<{ ok: boolean }>(`/activities/${id}`, { method: "DELETE" }),
  },
  assessments: {
    list: (params?: string) => request<import("@/types").Assessment[]>(`/assessments?${params || ""}`),
    get: (id: string) => request<import("@/types").Assessment>(`/assessments/${id}`),
    create: (data: Partial<import("@/types").Assessment>) => request<import("@/types").Assessment>("/assessments", { method: "POST", body: JSON.stringify(data) }),
    update: (id: string, data: Partial<import("@/types").Assessment>) => request<import("@/types").Assessment>(`/assessments/${id}`, { method: "PUT", body: JSON.stringify(data) }),
    delete: (id: string) => request<{ ok: boolean }>(`/assessments/${id}`, { method: "DELETE" }),
  },
  cases: {
    list: (params?: string) => request<import("@/types").Case[]>(`/cases?${params || ""}`),
    get: (id: string) => request<import("@/types").Case>(`/cases/${id}`),
    create: (data: Partial<import("@/types").Case>) => request<import("@/types").Case>("/cases", { method: "POST", body: JSON.stringify(data) }),
    update: (id: string, data: Partial<import("@/types").Case>) => request<import("@/types").Case>(`/cases/${id}`, { method: "PUT", body: JSON.stringify(data) }),
    delete: (id: string) => request<{ ok: boolean }>(`/cases/${id}`, { method: "DELETE" }),
  },
  indicators: {
    list: (params?: string) => request<import("@/types").Indicator[]>(`/indicators?${params || ""}`),
    get: (id: string) => request<import("@/types").Indicator>(`/indicators/${id}`),
    create: (data: Partial<import("@/types").Indicator>) => request<import("@/types").Indicator>("/indicators", { method: "POST", body: JSON.stringify(data) }),
    update: (id: string, data: Partial<import("@/types").Indicator>) => request<import("@/types").Indicator>(`/indicators/${id}`, { method: "PUT", body: JSON.stringify(data) }),
    delete: (id: string) => request<{ ok: boolean }>(`/indicators/${id}`, { method: "DELETE" }),
  },
  reports: {
    list: (params?: string) => request<import("@/types").Report[]>(`/reports?${params || ""}`),
    get: (id: string) => request<import("@/types").Report>(`/reports/${id}`),
    create: (data: Partial<import("@/types").Report>) => request<import("@/types").Report>("/reports", { method: "POST", body: JSON.stringify(data) }),
    update: (id: string, data: Partial<import("@/types").Report>) => request<import("@/types").Report>(`/reports/${id}`, { method: "PUT", body: JSON.stringify(data) }),
    delete: (id: string) => request<{ ok: boolean }>(`/reports/${id}`, { method: "DELETE" }),
  },
  uploads: {
    upload: (file: File) => {
      const form = new FormData();
      form.append("file", file);
      return request<{ url: string; key: string; filename: string }>("/uploads", { method: "POST", body: form });
    },
  },
};
