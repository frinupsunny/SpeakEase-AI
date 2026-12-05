import React from 'react';
import {
  LayoutDashboard,
  ClipboardList,
  Sparkles,
  CalendarCheck,
  Dumbbell,
  BotMessageSquare,
  TrendingUp
} from 'lucide-react';

interface SidebarProps {
  activeTab: string;
  setActiveTab: (tab: string) => void;
  currentUser: any;
}

export const Sidebar: React.FC<SidebarProps> = ({
  activeTab,
  setActiveTab,
  currentUser
}) => {
  const rawName = currentUser?.name || 'User';
  const nameParts = rawName.split('(');
  const displayName = nameParts[0].trim();

  const navItems = [
    { id: 'dashboard', label: 'Dashboard', icon: LayoutDashboard },
    { id: 'assessment', label: 'Take Assessment', icon: ClipboardList, badge: 'Step 1' },
    { id: 'result', label: 'AI Root Causes', icon: Sparkles },
    { id: 'plan', label: '7-Day Plan', icon: CalendarCheck },
    { id: 'practice', label: 'Practice Lab', icon: Dumbbell },
    { id: 'coach', label: 'AI Speaking Coach', icon: BotMessageSquare },
    { id: 'progress', label: 'Progress Tracking', icon: TrendingUp },
  ];

  return (
    <aside className="hidden md:flex flex-col w-64 bg-white border-r border-slate-200 py-6 px-4 space-y-6 flex-shrink-0 sticky top-16 h-[calc(100vh-4rem)] overflow-y-auto z-30 self-start">
      {/* Participant Card */}
      <div className="bg-gradient-to-br from-slate-50 via-white to-brand-50/40 p-3.5 rounded-2xl border border-slate-200/90 shadow-xs">
        <div className="flex items-center space-x-3">
          <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-brand-600 to-indigo-500 text-white flex items-center justify-center font-bold text-sm shadow-sm flex-shrink-0">
            {displayName ? displayName.charAt(0).toUpperCase() : 'U'}
          </div>
          <div className="min-w-0 flex-1">
            <div className="flex items-center space-x-1.5">
              <p className="text-xs font-bold text-slate-900 truncate" title={rawName}>
                {displayName}
              </p>
              {currentUser?.role && (
                <span className="text-[9px] font-semibold bg-brand-50 text-brand-700 px-1.5 py-0.5 rounded-full border border-brand-200/60 capitalize flex-shrink-0">
                  {currentUser.role}
                </span>
              )}
            </div>
            <p className="text-[11px] font-mono text-brand-600 font-medium truncate">
              {currentUser?.participant_id}
            </p>
          </div>
        </div>
      </div>

      {/* Primary Navigation */}
      <div className="space-y-1">
        <p className="px-3 text-[10px] font-bold text-slate-400 uppercase tracking-wider mb-2">
          Student Portal
        </p>
        {navItems.map((item) => {
          const Icon = item.icon;
          const isActive = activeTab === item.id;
          return (
            <button
              key={item.id}
              onClick={() => setActiveTab(item.id)}
              className={`w-full flex items-center justify-between px-3.5 py-2.5 rounded-xl text-xs transition-all duration-200 ${isActive
                  ? 'bg-gradient-to-r from-brand-600 to-indigo-600 text-white font-semibold shadow-md shadow-brand-500/25 ring-1 ring-brand-700/20'
                  : 'text-slate-600 hover:text-slate-900 hover:bg-slate-100 font-medium'
                }`}
            >
              <div className="flex items-center space-x-3">
                <Icon className={`w-4 h-4 transition-colors ${isActive ? 'text-white' : 'text-slate-500'}`} />
                <span className="tracking-tight">{item.label}</span>
              </div>
              {item.badge && (
                <span
                  className={`text-[10px] px-2 py-0.5 rounded-full font-semibold transition-all ${isActive
                      ? 'bg-white/20 text-white backdrop-blur-xs'
                      : 'bg-brand-50 text-brand-700 border border-brand-200/60'
                    }`}
                >
                  {item.badge}
                </span>
              )}
            </button>
          );
        })}
      </div>
    </aside>
  );
};
