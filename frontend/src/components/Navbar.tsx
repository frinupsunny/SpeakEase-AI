import React from 'react';
import {
  Sparkles,
  LogOut,
  User as UserIcon,
  Menu,
  X
} from 'lucide-react';

interface NavbarProps {
  currentUser: any;
  onLogout: () => void;
  activeTab: string;
  setActiveTab: (tab: string) => void;
  mobileMenuOpen: boolean;
  setMobileMenuOpen: (open: boolean) => void;
}

export const Navbar: React.FC<NavbarProps> = ({
  currentUser,
  onLogout,
  activeTab,
  setActiveTab,
  mobileMenuOpen,
  setMobileMenuOpen,
}) => {
  return (
    <header className="sticky top-0 z-40 bg-white/90 backdrop-blur-md border-b border-slate-200 shadow-sm">
      <div className="w-full px-6 sm:px-8 h-16 flex items-center justify-between">
        {/* Brand Logo */}
        <div
          onClick={() => setActiveTab(currentUser ? 'dashboard' : 'landing')}
          className="flex items-center space-x-3 cursor-pointer group"
        >
          <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-brand-600 to-indigo-500 flex items-center justify-center text-white shadow-glow group-hover:scale-105 transition-transform duration-300">
            <Sparkles className="w-5 h-5" />
          </div>
          <div>
            <div className="flex items-center space-x-2">
              <span className="font-bold text-slate-900 text-lg tracking-tight">SpeakEase AI</span>
              <span className="bg-brand-100 text-brand-700 text-[10px] font-semibold px-2 py-0.5 rounded-full border border-brand-200">
                v1.0
              </span>
            </div>
          </div>
        </div>

        {/* Desktop Nav Items if logged in */}
        {currentUser ? (
          <div className="hidden md:flex items-center space-x-4">
            <button
              onClick={() => setActiveTab('profile')}
              className={`flex items-center space-x-1.5 px-3 py-1.5 text-xs font-medium rounded-lg transition-colors ${activeTab === 'profile' ? 'bg-brand-50 text-brand-700 font-semibold' : 'text-slate-600 hover:text-slate-900 hover:bg-slate-100'
                }`}
            >
              <UserIcon className="w-4 h-4" />
              <span>{(currentUser.name || 'User').split(' ')[0]}</span>
            </button>

            <button
              onClick={onLogout}
              className="flex items-center space-x-1 px-3 py-1.5 text-xs font-medium text-rose-600 hover:bg-rose-50 rounded-lg transition-colors border border-rose-200/60"
              title="Sign Out"
            >
              <LogOut className="w-3.5 h-3.5" />
              <span className="hidden lg:inline">Sign Out</span>
            </button>
          </div>
        ) : (
          <div className="hidden md:flex items-center space-x-3">
            <button
              type="button"
              onClick={() => setActiveTab('landing')}
              className={`text-xs font-semibold px-3.5 py-2 rounded-xl transition-all ${activeTab === 'landing'
                ? 'text-brand-700 bg-brand-50/80 font-bold'
                : 'text-slate-600 hover:text-slate-900 hover:bg-slate-100/80'
                }`}
            >
              Home
            </button>
            <button
              type="button"
              onClick={() => setActiveTab('login')}
              className="text-xs font-semibold text-brand-600 hover:text-brand-700 bg-white hover:bg-brand-50/60 px-4 py-2 rounded-xl border border-brand-200 hover:border-brand-300 transition-all active:scale-95 shadow-xs"
            >
              Log In
            </button>
            <button
              type="button"
              onClick={() => setActiveTab('register')}
              className="text-xs font-semibold text-white bg-gradient-to-r from-brand-600 to-indigo-600 hover:from-brand-700 hover:to-indigo-700 px-4 py-2 rounded-xl shadow-sm hover:shadow-md hover:shadow-brand-500/20 transition-all active:scale-95"
            >
              Get Started
            </button>
          </div>
        )}

        {/* Mobile menu trigger */}
        <div className="flex md:hidden items-center space-x-2">
          <button
            onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
            className="p-2 text-slate-600 hover:text-slate-900 rounded-lg hover:bg-slate-100"
          >
            {mobileMenuOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
          </button>
        </div>
      </div>
    </header>
  );
};
