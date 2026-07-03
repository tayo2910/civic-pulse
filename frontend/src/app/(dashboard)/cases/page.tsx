"use client";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import type { Case } from "@/types";

export default function CasesPage() {
  const [data, setData] = useState<Case[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => { api.cases.list().then(setData).finally(() => setLoading(false)); }, []);

  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-bold">Cases</h1>
        <button className="bg-primary-600 text-white px-4 py-2 rounded-lg text-sm hover:bg-primary-700">Add Case</button>
      </div>
      <div className="bg-white rounded-xl border shadow-sm overflow-hidden">
        <table className="w-full text-sm">
          <thead className="bg-slate-50 text-slate-600">
            <tr>
              <th className="text-left px-4 py-3 font-medium">Type</th>
              <th className="text-left px-4 py-3 font-medium">Priority</th>
              <th className="text-left px-4 py-3 font-medium">Status</th>
              <th className="text-left px-4 py-3 font-medium">Assigned To</th>
            </tr>
          </thead>
          <tbody>
            {loading ? (
              <tr><td colSpan={4} className="text-center py-8 text-slate-400">Loading...</td></tr>
            ) : data.length === 0 ? (
              <tr><td colSpan={4} className="text-center py-8 text-slate-400">No cases found</td></tr>
            ) : data.map((c) => (
              <tr key={c.id} className="border-t hover:bg-slate-50">
                <td className="px-4 py-3 font-medium">{c.case_type}</td>
                <td className="px-4 py-3">
                  <span className={`inline-block px-2 py-0.5 rounded-full text-xs font-medium ${
                    c.priority === "high" ? "bg-red-100 text-red-700" : c.priority === "medium" ? "bg-amber-100 text-amber-700" : "bg-slate-100 text-slate-600"
                  }`}>{c.priority}</span>
                </td>
                <td className="px-4 py-3 text-slate-600">{c.status}</td>
                <td className="px-4 py-3 text-slate-600">{c.assigned_to ? c.assigned_to.slice(0, 8) : "—"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
