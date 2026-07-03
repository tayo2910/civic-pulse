"use client";
import { Users, FolderKanban, CalendarCheck, BarChart3, AlertTriangle, FileText } from "lucide-react";
import { useAuth } from "@/lib/auth-context";

const stats = [
  { label: "Beneficiaries", value: "—", icon: Users, color: "bg-blue-500" },
  { label: "Projects", value: "—", icon: FolderKanban, color: "bg-emerald-500" },
  { label: "Activities", value: "—", icon: CalendarCheck, color: "bg-amber-500" },
  { label: "Indicators", value: "—", icon: BarChart3, color: "bg-violet-500" },
  { label: "Open Cases", value: "—", icon: AlertTriangle, color: "bg-rose-500" },
  { label: "Reports", value: "—", icon: FileText, color: "bg-cyan-500" },
];

export default function DashboardPage() {
  const { user } = useAuth();

  return (
    <div>
      <h1 className="text-2xl font-bold mb-1">Dashboard</h1>
      <p className="text-sm text-slate-500 mb-8">Welcome back, {user?.full_name}</p>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
        {stats.map((stat) => {
          const Icon = stat.icon;
          return (
            <div key={stat.label} className="bg-white rounded-xl border p-6 flex items-center gap-4 shadow-sm">
              <div className={`${stat.color} p-3 rounded-lg`}>
                <Icon size={24} className="text-white" />
              </div>
              <div>
                <p className="text-2xl font-bold">{stat.value}</p>
                <p className="text-sm text-slate-500">{stat.label}</p>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
