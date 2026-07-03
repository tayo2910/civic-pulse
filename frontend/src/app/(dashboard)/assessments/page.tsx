"use client";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import type { Assessment } from "@/types";

export default function AssessmentsPage() {
  const [data, setData] = useState<Assessment[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => { api.assessments.list().then(setData).finally(() => setLoading(false)); }, []);

  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-bold">Assessments</h1>
        <button className="bg-primary-600 text-white px-4 py-2 rounded-lg text-sm hover:bg-primary-700">Add Assessment</button>
      </div>
      <div className="bg-white rounded-xl border shadow-sm overflow-hidden">
        <table className="w-full text-sm">
          <thead className="bg-slate-50 text-slate-600">
            <tr>
              <th className="text-left px-4 py-3 font-medium">Type</th>
              <th className="text-left px-4 py-3 font-medium">Beneficiary</th>
              <th className="text-left px-4 py-3 font-medium">Date</th>
              <th className="text-left px-4 py-3 font-medium">Score</th>
            </tr>
          </thead>
          <tbody>
            {loading ? (
              <tr><td colSpan={4} className="text-center py-8 text-slate-400">Loading...</td></tr>
            ) : data.length === 0 ? (
              <tr><td colSpan={4} className="text-center py-8 text-slate-400">No assessments found</td></tr>
            ) : data.map((a) => (
              <tr key={a.id} className="border-t hover:bg-slate-50">
                <td className="px-4 py-3 font-medium">{a.assessment_type}</td>
                <td className="px-4 py-3 text-slate-600">{a.beneficiary_id}</td>
                <td className="px-4 py-3 text-slate-600">{a.assessment_date}</td>
                <td className="px-4 py-3 text-slate-600">{a.score || "—"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
