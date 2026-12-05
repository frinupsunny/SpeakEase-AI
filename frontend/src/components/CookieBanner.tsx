import React, { useState, useEffect } from 'react';
import { ChevronLeft, ChevronRight } from 'lucide-react';

export const CookieBanner: React.FC = () => {
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    // Check if the student has already accepted cookies
    const consent = localStorage.getItem('speakease_cookie_consent');
    if (!consent) {
      // Small timeout for smooth slide-in entry
      const timer = setTimeout(() => setVisible(true), 400);
      return () => clearTimeout(timer);
    }
  }, []);

  const handleAccept = () => {
    localStorage.setItem('speakease_cookie_consent', 'accepted');
    document.cookie = 'speakease_cookie_consent=accepted; path=/; max-age=31536000; SameSite=Lax';
    setVisible(false);
  };

  if (!visible) return null;

  return (
    <div
      role="region"
      aria-label="Cookie Consent Banner"
      className="fixed bottom-0 inset-x-0 z-50 bg-[#12192e] text-slate-100 border-t-2 border-[#eab308] shadow-2xl transition-all duration-300 animate-in fade-in slide-in-from-bottom-4"
    >
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-3.5 sm:py-4 flex items-center justify-between gap-4">
        {/* Left Decorative Arrow (matching screenshot) */}
        <div className="hidden sm:flex items-center justify-center w-8 h-8 rounded-full bg-white/5 border border-white/10 text-slate-400 flex-shrink-0">
          <ChevronLeft className="w-4 h-4" />
        </div>

        {/* Center Copy (matching screenshot text exactly) */}
        <p className="text-xs sm:text-sm text-slate-200 leading-relaxed max-w-4xl text-left flex-1 font-normal">
          This site uses two cookies needed to run it: one keeps you logged in to your account and remembers where you left off in the questionnaire, and one protects the forms you submit. Neither is used for tracking or advertising. Please accept to continue.
        </p>

        {/* Action Button & Right Chevron (matching screenshot) */}
        <div className="flex items-center space-x-3 flex-shrink-0">
          <button
            type="button"
            onClick={handleAccept}
            className="px-5 sm:px-6 py-2 sm:py-2.5 bg-[#f5b82e] hover:bg-[#eab308] active:scale-95 text-slate-950 font-semibold text-xs sm:text-sm rounded-full transition-all shadow-md cursor-pointer whitespace-nowrap focus:outline-none focus:ring-2 focus:ring-[#f5b82e]/50"
          >
            Accept and continue
          </button>

          <div className="hidden sm:flex items-center justify-center w-8 h-8 rounded-full bg-white/5 border border-white/10 text-slate-400 flex-shrink-0">
            <ChevronRight className="w-4 h-4" />
          </div>
        </div>
      </div>
    </div>
  );
};
