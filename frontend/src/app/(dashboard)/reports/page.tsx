"use client";
import { useEffect, useState } from "react";
import { FileText, Download } from "lucide-react";
import { api } from "@/lib/api";
import type { Report } from "@/types";

export default function ReportsPage() {
  const [data, setData] = useState<Report[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => { api.reports.list().then(setData).finally(() => setLoading(false)); }, []);

  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-bold">Reports</h1>
        <button className="bg-primary-600 text-white px-4 py-2 rounded-lg text-sm hover:bg-primary-700">Generate Report</button>
      </div>
      <div className="grid gap-4">
        {loading ? (
          <p className="text-slate-400 text-sm py-8 text-center">Loading...</p>
        ) : data.length === 0 ? (
          <p className="text-slate-400 text-sm py-8 text-center">No reports generated yet</p>
        ) : data.map((r) => (
          <div key={r.id} className="bg-white rounded-xl border p-5 flex items-center justify-between shadow-sm">
            <div className="flex items-center gap-4">
              <div className="bg-slate-100 p-2.5 rounded-lg"><FileText size={20} className="text-slate-600" /></div>
              <div>
                <p className="font-medium">{r.title}</p>
                <p className="text-xs text-slate-500">{r.type} &middot; {new Date(r.created_at).toLocaleDateString()}</p>
              </div>
            </div>
            <div className="flex items-center gap-3">
              <span className={`text-xs px-2 py-0.5 rounded-full ${r.status === "completed" ? "bg-emerald-100 text-emerald-700" : "bg-amber-100 text-amber-700"}`}>{r.status}</span>
              {r.file_url && <a href={r.file_url} target="_blank" rel="noreferrer" className="text-primary-600 hover:text-primary-700"><Download size={18} /></a>}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
