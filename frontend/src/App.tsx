import React, { useState, useEffect, useRef } from 'react';
import { getCurrentUser, removeAuthToken, isSessionExpired, api } from './services/api';
import { Navbar } from './components/Navbar';
import { Sidebar } from './components/Sidebar';
import { MobileBottomNav } from './components/MobileBottomNav';
import { CookieBanner } from './components/CookieBanner';

// Pages
import { LandingPage } from './pages/LandingPage';
import { AuthPage } from './pages/AuthPage';
import { StudentDashboard } from './pages/StudentDashboard';
import { AssessmentPage } from './pages/AssessmentPage';
import { AssessmentResultPage } from './pages/AssessmentResultPage';
import { InterventionPlanPage } from './pages/InterventionPlanPage';
import { PracticeModulePage } from './pages/PracticeModulePage';
import { SpeakingCoachPage } from './pages/SpeakingCoachPage';
import { ProgressTrackingPage } from './pages/ProgressTrackingPage';
import { ProfilePage } from './pages/ProfilePage';

export function App() {
  const [currentUser, setCurrentUser] = useState<any>(getCurrentUser());
  const [activeTab, setActiveTabState] = useState<string>(
    currentUser ? 'dashboard' : 'landing'
  );
  const [previousTab, setPreviousTab] = useState<string>(() => {
    return sessionStorage.getItem('speakease_previous_tab') || (currentUser ? 'dashboard' : 'landing');
  });
  const activeTabRef = useRef<string>(currentUser ? 'dashboard' : 'landing');

  const setActiveTab = (tab: string) => {
    const current = activeTabRef.current;
    if (current !== tab) {
      setPreviousTab(current);
      sessionStorage.setItem('speakease_previous_tab', current);
      activeTabRef.current = tab;
      setActiveTabState(tab);
    }
  };

  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [latestAssessmentResult, setLatestAssessmentResult] = useState<any>(null);
  const [sessionExpiredNotice, setSessionExpiredNotice] = useState<string | null>(null);

  useEffect(() => {
    // Check session validity & active 2-hour timeout
    const checkExpiry = () => {
      if (currentUser && isSessionExpired()) {
        removeAuthToken();
        setCurrentUser(null);
        setActiveTab('login');
        setSessionExpiredNotice('Your session has expired (2-hour limit). Please sign in again to continue.');
      }
    };

    const handleExpiredEvent = () => {
      removeAuthToken();
      setCurrentUser(null);
      setActiveTab('login');
      setSessionExpiredNotice('Your session has expired (2-hour limit). Please sign in again to continue.');
    };

    window.addEventListener('speakease_session_expired', handleExpiredEvent);
    const interval = setInterval(checkExpiry, 15000); // Check every 15s

    if (currentUser) {
      if (isSessionExpired()) {
        checkExpiry();
      } else {
        api.getMe().catch(() => {
          handleLogout();
        });
      }
    }

    return () => {
      window.removeEventListener('speakease_session_expired', handleExpiredEvent);
      clearInterval(interval);
    };
  }, [currentUser]);

  const handleLogout = () => {
    api.logout().catch(() => {});
    removeAuthToken();
    setCurrentUser(null);
    setActiveTab('landing');
    setMobileMenuOpen(false);
    setSessionExpiredNotice(null);
  };

  const handleAuthSuccess = (userData: any) => {
    setCurrentUser(userData);
    setActiveTab('dashboard');
    setMobileMenuOpen(false);
    setSessionExpiredNotice(null);
  };

  const handleAssessmentCompleted = (result: any) => {
    setLatestAssessmentResult(result);
    setActiveTab('result');
  };

  return (
    <div className="min-h-screen flex flex-col bg-slate-50 text-slate-800 font-sans">
      {/* Top Navbar */}
      <Navbar
        currentUser={currentUser}
        onLogout={handleLogout}
        activeTab={activeTab}
        setActiveTab={(tab) => {
          setActiveTab(tab);
          setMobileMenuOpen(false);
        }}
        mobileMenuOpen={mobileMenuOpen}
        setMobileMenuOpen={setMobileMenuOpen}
      />

      {/* 2-Hour Session Expiration Notification Banner */}
      {sessionExpiredNotice && (
        <div className="bg-amber-400 text-slate-950 px-4 py-2.5 text-center text-xs sm:text-sm font-semibold flex items-center justify-center space-x-2 shadow-sm border-b border-amber-500 z-40">
          <span>{sessionExpiredNotice}</span>
          <button
            onClick={() => setSessionExpiredNotice(null)}
            className="ml-3 font-bold text-slate-900 hover:text-black cursor-pointer text-sm"
          >
            ✕
          </button>
        </div>
      )}

      {/* Mobile Drawer Menu */}
      {mobileMenuOpen && (
        <div className="md:hidden bg-white border-b border-slate-200 px-4 py-4 space-y-2 shadow-lg z-30">
          {currentUser ? (
            <>
              <button
                onClick={() => { setActiveTab('dashboard'); setMobileMenuOpen(false); }}
                className="w-full text-left py-2 px-3 text-xs font-semibold rounded-lg hover:bg-slate-100"
              >
                Dashboard
              </button>
              <button
                onClick={() => { setActiveTab('assessment'); setMobileMenuOpen(false); }}
                className="w-full text-left py-2 px-3 text-xs font-semibold rounded-lg hover:bg-slate-100"
              >
                Take Assessment
              </button>
              <button
                onClick={() => { setActiveTab('result'); setMobileMenuOpen(false); }}
                className="w-full text-left py-2 px-3 text-xs font-semibold rounded-lg hover:bg-slate-100"
              >
                AI Root Causes
              </button>
              <button
                onClick={() => { setActiveTab('plan'); setMobileMenuOpen(false); }}
                className="w-full text-left py-2 px-3 text-xs font-semibold rounded-lg hover:bg-slate-100"
              >
                7-Day Intervention Plan
              </button>
              <button
                onClick={() => { setActiveTab('practice'); setMobileMenuOpen(false); }}
                className="w-full text-left py-2 px-3 text-xs font-semibold rounded-lg hover:bg-slate-100"
              >
                Practice Lab
              </button>
              <button
                onClick={() => { setActiveTab('coach'); setMobileMenuOpen(false); }}
                className="w-full text-left py-2 px-3 text-xs font-semibold rounded-lg hover:bg-slate-100"
              >
                AI Speaking Coach
              </button>
              <button
                onClick={() => { setActiveTab('progress'); setMobileMenuOpen(false); }}
                className="w-full text-left py-2 px-3 text-xs font-semibold rounded-lg hover:bg-slate-100"
              >
                Progress Tracking
              </button>
              <button
                onClick={() => { setActiveTab('profile'); setMobileMenuOpen(false); }}
                className="w-full text-left py-2 px-3 text-xs font-semibold rounded-lg hover:bg-slate-100"
              >
                Profile &amp; Background
              </button>
              <button
                onClick={handleLogout}
                className="w-full text-left py-2 px-3 text-xs font-semibold rounded-lg text-rose-600 hover:bg-rose-50"
              >
                Sign Out
              </button>
            </>
          ) : (
            <div className="space-y-2">
              <button
                onClick={() => { setActiveTab('landing'); setMobileMenuOpen(false); }}
                className={`w-full text-left py-2 px-3 text-xs font-semibold rounded-lg transition-colors ${
                  activeTab === 'landing' ? 'text-brand-700 bg-brand-50 font-bold' : 'text-slate-700 hover:bg-slate-100'
                }`}
              >
                Home
              </button>
              <button
                onClick={() => { setActiveTab('login'); setMobileMenuOpen(false); }}
                className="w-full text-left py-2 px-3 text-xs font-semibold rounded-lg text-brand-600 hover:bg-brand-50/60 border border-brand-200"
              >
                Log In
              </button>
              <button
                onClick={() => { setActiveTab('register'); setMobileMenuOpen(false); }}
                className="w-full text-left py-2 px-3 text-xs font-semibold rounded-lg bg-gradient-to-r from-brand-600 to-indigo-600 text-white shadow-xs"
              >
                Get Started
              </button>
            </div>
          )}
        </div>
      )}

      {/* Main Container */}
      <div className="flex-1 flex w-full">
        {/* Desktop Sidebar (Only when logged in and not on landing) */}
        {currentUser && activeTab !== 'landing' && (
          <Sidebar
            activeTab={activeTab}
            setActiveTab={setActiveTab}
            currentUser={currentUser}
          />
        )}

        {/* Dynamic Page Router */}
        <main className="flex-1 min-w-0 pb-20 md:pb-10">
          {activeTab === 'landing' && (
            <LandingPage
              onStartAssessment={() => {
                setActiveTab('assessment');
              }}
            />
          )}

          {activeTab === 'login' && (
            <AuthPage key="login" initialMode="login" onAuthSuccess={handleAuthSuccess} />
          )}

          {activeTab === 'register' && (
            <AuthPage key="register" initialMode="register" onAuthSuccess={handleAuthSuccess} />
          )}

          {activeTab === 'dashboard' && (
            <StudentDashboard
              currentUser={currentUser}
              setActiveTab={setActiveTab}
            />
          )}

          {activeTab === 'assessment' && (
            <AssessmentPage
              currentUser={currentUser}
              onAssessmentCompleted={handleAssessmentCompleted}
              setActiveTab={setActiveTab}
              previousTab={previousTab}
            />
          )}

          {activeTab === 'result' && (
            <AssessmentResultPage
              resultData={latestAssessmentResult}
              setActiveTab={setActiveTab}
            />
          )}

          {activeTab === 'plan' && (
            <InterventionPlanPage setActiveTab={setActiveTab} />
          )}

          {activeTab === 'practice' && (
            <PracticeModulePage />
          )}

          {activeTab === 'coach' && (
            <SpeakingCoachPage setActiveTab={setActiveTab} />
          )}

          {activeTab === 'progress' && (
            <ProgressTrackingPage setActiveTab={setActiveTab} />
          )}

          {activeTab === 'profile' && (
            <ProfilePage currentUser={currentUser} />
          )}
        </main>
      </div>

      {/* Mobile Bottom Navigation Bar */}
      <MobileBottomNav
        activeTab={activeTab}
        setActiveTab={setActiveTab}
        currentUser={currentUser}
      />

      {/* Cookie Consent Banner */}
      <CookieBanner />
    </div>
  );
}

export default App;
