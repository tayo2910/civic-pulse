"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  LayoutDashboard, Users, FolderKanban, CalendarCheck, ClipboardCheck,
  AlertTriangle, BarChart3, FileText, Upload, LogOut,
} from "lucide-react";
import { useAuth } from "@/lib/auth-context";

const navItems = [
  { href: "/", label: "Dashboard", icon: LayoutDashboard },
  { href: "/beneficiaries", label: "Beneficiaries", icon: Users },
  { href: "/projects", label: "Projects", icon: FolderKanban },
  { href: "/activities", label: "Activities", icon: CalendarCheck },
  { href: "/assessments", label: "Assessments", icon: ClipboardCheck },
  { href: "/cases", label: "Cases", icon: AlertTriangle },
  { href: "/monitoring", label: "M&E Indicators", icon: BarChart3 },
  { href: "/reports", label: "Reports", icon: FileText },
];

export function Sidebar() {
  const pathname = usePathname();
  const { logout, user } = useAuth();

  return (
    <aside className="fixed left-0 top-0 z-40 h-screen w-64 bg-slate-900 text-white flex flex-col">
      <div className="p-5 border-b border-slate-700">
        <h1 className="text-xl font-bold tracking-tight">CivicPulse</h1>
        <p className="text-xs text-slate-400 mt-1">{user?.organization || "NGO Platform"}</p>
      </div>
      <nav className="flex-1 overflow-y-auto p-3 space-y-1">
        {navItems.map((item) => {
          const Icon = item.icon;
          const active = pathname === item.href;
          return (
            <Link
              key={item.href}
              href={item.href}
              className={`flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm transition-colors ${
                active ? "bg-primary-600 text-white" : "text-slate-300 hover:bg-slate-800"
              }`}
            >
              <Icon size={18} />
              {item.label}
            </Link>
          );
        })}
      </nav>
      <div className="p-3 border-t border-slate-700">
        <div className="flex items-center gap-3 px-3 py-2 text-sm text-slate-400">
          <span className="truncate">{user?.full_name}</span>
        </div>
        <button onClick={logout} className="flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm text-slate-300 hover:bg-slate-800 w-full transition-colors">
          <LogOut size={18} /> Logout
        </button>
      </div>
    </aside>
  );
}
