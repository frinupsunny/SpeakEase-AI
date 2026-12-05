import React from 'react';
import {
  LayoutDashboard,
  ClipboardList,
  Dumbbell,
  BotMessageSquare,
  TrendingUp
} from 'lucide-react';

interface MobileBottomNavProps {
  activeTab: string;
  setActiveTab: (tab: string) => void;
  currentUser: any;
}

export const MobileBottomNav: React.FC<MobileBottomNavProps> = ({
  activeTab,
  setActiveTab,
  currentUser
}) => {
  if (!currentUser) return null;

  const tabs = [
    { id: 'dashboard', label: 'Home', icon: LayoutDashboard },
    { id: 'assessment', label: 'Assess', icon: ClipboardList },
    { id: 'practice', label: 'Practice', icon: Dumbbell },
    { id: 'coach', label: 'Coach', icon: BotMessageSquare },
    { id: 'progress', label: 'Progress', icon: TrendingUp },
  ];

  return (
    <nav className="md:hidden fixed bottom-0 left-0 right-0 z-50 bg-white/95 backdrop-blur-lg border-t border-slate-200 px-2 py-2 flex items-center justify-around shadow-lg">
      {tabs.map((tab) => {
        const Icon = tab.icon;
        const isActive = activeTab === tab.id;
        return (
          <button
            key={tab.id}
            onClick={() => setActiveTab(tab.id)}
            className={`flex flex-col items-center justify-center flex-1 py-1 rounded-xl transition-all ${
              isActive ? 'text-brand-600 font-semibold' : 'text-slate-600 hover:text-slate-900'
            }`}
          >
            <div className={`p-1 rounded-lg ${isActive ? 'bg-brand-50' : ''}`}>
              <Icon className={`w-5 h-5 ${isActive ? 'stroke-[2.5px]' : ''}`} />
            </div>
            <span className="text-[10px] mt-0.5 tracking-tight">{tab.label}</span>
          </button>
        );
      })}
    </nav>
  );
};
