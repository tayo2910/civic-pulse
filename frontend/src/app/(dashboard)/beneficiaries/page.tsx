"use client";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";
import type { Beneficiary } from "@/types";

export default function BeneficiariesPage() {
  const [data, setData] = useState<Beneficiary[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => { api.beneficiaries.list().then(setData).finally(() => setLoading(false)); }, []);

  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-bold">Beneficiaries</h1>
        <button className="bg-primary-600 text-white px-4 py-2 rounded-lg text-sm hover:bg-primary-700">Add Beneficiary</button>
      </div>
      <div className="bg-white rounded-xl border shadow-sm overflow-hidden">
        <table className="w-full text-sm">
          <thead className="bg-slate-50 text-slate-600">
            <tr>
              <th className="text-left px-4 py-3 font-medium">Name</th>
              <th className="text-left px-4 py-3 font-medium">Gender</th>
              <th className="text-left px-4 py-3 font-medium">Location</th>
              <th className="text-left px-4 py-3 font-medium">Status</th>
            </tr>
          </thead>
          <tbody>
            {loading ? (
              <tr><td colSpan={4} className="text-center py-8 text-slate-400">Loading...</td></tr>
            ) : data.length === 0 ? (
              <tr><td colSpan={4} className="text-center py-8 text-slate-400">No beneficiaries found</td></tr>
            ) : data.map((b) => (
              <tr key={b.id} className="border-t hover:bg-slate-50">
                <td className="px-4 py-3 font-medium">{b.full_name}</td>
                <td className="px-4 py-3 text-slate-600">{b.gender || "—"}</td>
                <td className="px-4 py-3 text-slate-600">{b.location || "—"}</td>
                <td className="px-4 py-3">
                  <span className={`inline-block px-2 py-0.5 rounded-full text-xs font-medium ${b.status === "active" ? "bg-emerald-100 text-emerald-700" : "bg-slate-100 text-slate-600"}`}>{b.status}</span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
