"use client";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import type { Indicator } from "@/types";

export default function MonitoringPage() {
  const [data, setData] = useState<Indicator[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => { api.indicators.list().then(setData).finally(() => setLoading(false)); }, []);

  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-bold">M&E Indicators</h1>
        <button className="bg-primary-600 text-white px-4 py-2 rounded-lg text-sm hover:bg-primary-700">Add Indicator</button>
      </div>
      <div className="bg-white rounded-xl border shadow-sm overflow-hidden">
        <table className="w-full text-sm">
          <thead className="bg-slate-50 text-slate-600">
            <tr>
              <th className="text-left px-4 py-3 font-medium">Name</th>
              <th className="text-left px-4 py-3 font-medium">Target</th>
              <th className="text-left px-4 py-3 font-medium">Actual</th>
              <th className="text-left px-4 py-3 font-medium">Unit</th>
              <th className="text-left px-4 py-3 font-medium">Frequency</th>
            </tr>
          </thead>
          <tbody>
            {loading ? (
              <tr><td colSpan={5} className="text-center py-8 text-slate-400">Loading...</td></tr>
            ) : data.length === 0 ? (
              <tr><td colSpan={5} className="text-center py-8 text-slate-400">No indicators found</td></tr>
            ) : data.map((i) => (
              <tr key={i.id} className="border-t hover:bg-slate-50">
                <td className="px-4 py-3 font-medium">{i.name}</td>
                <td className="px-4 py-3 text-slate-600">{i.target_value ?? "—"}</td>
                <td className="px-4 py-3 text-slate-600">{i.actual_value ?? "—"}</td>
                <td className="px-4 py-3 text-slate-600">{i.unit || "—"}</td>
                <td className="px-4 py-3 text-slate-600">{i.frequency}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
