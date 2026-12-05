import React, { useEffect, useState } from 'react';
import { api } from '../services/api';
import {
  Sparkles,
  ClipboardList,
  Dumbbell,
  TrendingUp,
  RotateCcw,
  CheckCircle2,
  Clock,
  ArrowRight,
  ShieldCheck,
  AlertTriangle,
  BotMessageSquare,
  Award,
  CalendarCheck
} from 'lucide-react';
import {
  ResponsiveContainer,
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid
} from 'recharts';

interface StudentDashboardProps {
  currentUser: any;
  setActiveTab: (tab: string) => void;
}

export const StudentDashboard: React.FC<StudentDashboardProps> = ({
  currentUser,
  setActiveTab
}) => {
  const [latestAssessment, setLatestAssessment] = useState<any>(null);
  const [progressSummary, setProgressSummary] = useState<any>(null);
  const [currentPlan, setCurrentPlan] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDashboardData();
  }, []);

  const loadDashboardData = async () => {
    setLoading(true);
    try {
      const [latestRes, progRes, planRes] = await Promise.allSettled([
        api.getLatestAssessment(),
        api.getProgressSummary(),
        api.getCurrentIntervention()
      ]);

      if (latestRes.status === 'fulfilled') setLatestAssessment(latestRes.value);
      if (progRes.status === 'fulfilled') setProgressSummary(progRes.value);
      if (planRes.status === 'fulfilled') setCurrentPlan(planRes.value);
    } catch (e) {
      console.error('Error loading dashboard data', e);
    } finally {
      setLoading(false);
    }
  };

  const getLevelBadgeColor = (level: string) => {
    switch (level?.toLowerCase()) {
      case 'very high': return 'bg-rose-100 text-rose-800 border-rose-200';
      case 'high': return 'bg-amber-100 text-amber-800 border-amber-200';
      case 'moderate': return 'bg-indigo-100 text-indigo-800 border-indigo-200';
      case 'low': return 'bg-emerald-100 text-emerald-800 border-emerald-200';
      default: return 'bg-slate-100 text-slate-800 border-slate-200';
    }
  };

  const scoreTimeline = progressSummary?.score_timeline || [];

  const rawName = currentUser?.name || 'Student';
  const displayName = rawName.split('(')[0].trim();
  const planDays = currentPlan?.plan_details?.days || [];

  return (
    <div className="space-y-8 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
      {/* Welcome Banner */}
      <div className="bg-gradient-to-r from-brand-700 via-indigo-700 to-indigo-900 rounded-3xl p-6 sm:p-8 text-white shadow-elevated relative overflow-hidden">
        <div className="absolute top-0 right-0 -mt-10 -mr-10 w-64 h-64 bg-white/5 rounded-full blur-2xl pointer-events-none"></div>
        <div className="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-6">
          <div className="space-y-2">
            <div className="inline-flex items-center space-x-2 bg-white/10 backdrop-blur-md px-3 py-1 rounded-full text-xs text-indigo-200 border border-white/10">
              <span className="w-2 h-2 rounded-full bg-emerald-400"></span>
              <span>Student ID: <strong className="font-mono text-white">{currentUser?.participant_id}</strong></span>
            </div>
            <h1 className="text-2xl sm:text-3xl font-bold tracking-tight">
              Welcome back, {displayName}
            </h1>
            <p className="text-xs sm:text-sm text-indigo-200 max-w-xl">
              Monitor your progress, review assessment insights, and strengthen your public speaking confidence.
            </p>
          </div>

          <div className="flex flex-wrap gap-2.5">
            <button
              onClick={() => setActiveTab('assessment')}
              className="px-4 py-2.5 bg-white text-brand-700 hover:bg-brand-50 font-semibold text-xs rounded-xl shadow-sm transition-all flex items-center space-x-2"
            >
              <ClipboardList className="w-4 h-4 text-brand-600" />
              <span>{latestAssessment ? 'Take Reassessment' : 'Start Assessment'}</span>
            </button>
            <button
              onClick={() => setActiveTab('practice')}
              className="px-4 py-2.5 bg-indigo-600/60 hover:bg-indigo-600 text-white font-semibold text-xs rounded-xl border border-white/20 transition-all flex items-center space-x-2"
            >
              <Dumbbell className="w-4 h-4" />
              <span>Practice Lab</span>
            </button>
          </div>
        </div>
      </div>

      {/* 4 Main Summary Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {/* Card 1: Anxiety Level */}
        <div className="glass-card p-5 rounded-2xl border border-slate-200/80 space-y-2">
          <p className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Estimated Level</p>
          <div className="flex items-baseline space-x-2">
            <span className="text-2xl font-extrabold text-slate-900">
              {latestAssessment?.anxiety_level || 'Pending'}
            </span>
            <span className={`text-[11px] font-semibold px-2 py-0.5 rounded-full border ${getLevelBadgeColor(latestAssessment?.anxiety_level || 'default')}`}>
              {latestAssessment ? 'Calculated Metric' : 'Unassessed'}
            </span>
          </div>
          <p className="text-[11px] text-slate-600">Based on self-reported psychometric Likert scale.</p>
        </div>

        {/* Card 2: Anxiety Score */}
        <div className="glass-card p-5 rounded-2xl border border-slate-200/80 space-y-2">
          <p className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Anxiety Score</p>
          <div className="flex items-baseline space-x-2">
            <span className="text-3xl font-black text-brand-600">
              {latestAssessment?.anxiety_score ?? '--'}
            </span>
            <span className="text-xs text-slate-600 font-medium">/ 100</span>
            {progressSummary?.score_change > 0 && (
              <span className="text-xs font-bold text-emerald-600 ml-auto">
                ↓ {progressSummary.score_change} pts
              </span>
            )}
          </div>
          <div className="w-full bg-slate-100 rounded-full h-1.5 overflow-hidden">
            <div
              className="bg-brand-500 h-1.5 rounded-full transition-all duration-500"
              style={{ width: `${latestAssessment?.anxiety_score ?? 0}%` }}
            ></div>
          </div>
        </div>

        {/* Card 3: Dominant Root Cause */}
        <div className="glass-card p-5 rounded-2xl border border-slate-200/80 space-y-2">
          <p className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Top AI Root Cause</p>
          <div className="flex items-center space-x-2">
            <span
              className="text-sm font-bold text-slate-900 line-clamp-1"
              title={latestAssessment?.top_3_root_causes?.[0]?.factor_name || 'Pending Assessment'}
            >
              {latestAssessment?.top_3_root_causes?.[0]?.factor_name || 'Pending Assessment'}
            </span>
          </div>
          <div className="inline-flex items-center space-x-1.5 text-xs text-indigo-700 bg-indigo-50 px-2.5 py-1 rounded-lg border border-indigo-100">
            <Sparkles className="w-3.5 h-3.5 text-brand-600" />
            <span className="font-semibold">
              {latestAssessment?.top_3_root_causes?.[0]?.score
                ? `${latestAssessment.top_3_root_causes[0].score}% Factor Weight`
                : 'Awaiting Assessment'}
            </span>
          </div>
        </div>

        {/* Card 4: Plan Completion */}
        <div className="glass-card p-5 rounded-2xl border border-slate-200/80 space-y-2">
          <p className="text-xs font-semibold text-slate-500 uppercase tracking-wider">Intervention Progress</p>
          <div className="flex items-baseline justify-between">
            <span className="text-2xl font-extrabold text-slate-900">
              {currentPlan?.has_plan ? Math.round(currentPlan.completion_percentage || 0) : 0}%
            </span>
            <span className={`text-xs font-semibold flex items-center space-x-1 ${currentPlan?.has_plan ? 'text-emerald-600' : 'text-slate-400'}`}>
              <CheckCircle2 className="w-3.5 h-3.5" />
              <span>{currentPlan?.has_plan ? 'Active Plan' : 'No Plan Yet'}</span>
            </span>
          </div>
          <div className="w-full bg-slate-100 rounded-full h-1.5 overflow-hidden">
            <div
              className="bg-emerald-500 h-1.5 rounded-full transition-all duration-500"
              style={{ width: `${currentPlan?.completion_percentage ?? 0}%` }}
            ></div>
          </div>
        </div>
      </div>

      {/* Two Column Layout: Progress Chart & Quick Plan */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Progress Chart */}
        <div className="lg:col-span-2 glass-card p-6 rounded-3xl border border-slate-200/80 space-y-4">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="text-base font-bold text-slate-900 flex items-center space-x-2">
                <TrendingUp className="w-4 h-4 text-brand-600" />
                <span>Anxiety Score Trajectory Over Time</span>
              </h2>
              <p className="text-xs text-slate-600">Confidence and anxiety score progression (0–100 scale)</p>
            </div>
            <button
              onClick={() => setActiveTab('progress')}
              className="text-xs font-semibold text-brand-600 hover:text-brand-700 flex items-center space-x-1"
            >
              <span>Detailed Progress</span>
              <ArrowRight className="w-3.5 h-3.5" />
            </button>
          </div>

          {scoreTimeline.length > 0 ? (
            <>
              <div className="h-64 w-full pt-2">
                <ResponsiveContainer width="100%" height="100%">
                  <LineChart data={scoreTimeline} margin={{ top: 10, right: 20, bottom: 10, left: -10 }}>
                    <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" />
                    <XAxis dataKey="assessment_number" tick={{ fontSize: 11, fill: '#64748b' }} />
                    <YAxis domain={[0, 100]} tick={{ fontSize: 11, fill: '#64748b' }} />
                    <Tooltip
                      contentStyle={{
                        backgroundColor: '#ffffff',
                        borderRadius: '12px',
                        boxShadow: '0 4px 20px -2px rgba(0, 0, 0, 0.1)',
                        border: '1px solid #e2e8f0',
                        fontSize: '12px',
                      }}
                      formatter={(val: any) => [`${val} / 100`, 'Anxiety Score']}
                    />
                    <Line
                      type="monotone"
                      dataKey="anxiety_score"
                      stroke="#4f46e5"
                      strokeWidth={3}
                      dot={{ r: 6, fill: '#4f46e5', strokeWidth: 2, stroke: '#fff' }}
                      activeDot={{ r: 8 }}
                    />
                  </LineChart>
                </ResponsiveContainer>
              </div>

              <div className="bg-slate-50 p-3 rounded-xl border border-slate-200/60 text-xs text-slate-600 flex items-center justify-between">
                <div className="flex items-center space-x-2">
                  <Award className="w-4 h-4 text-emerald-600 flex-shrink-0" />
                  <span>
                    {progressSummary?.score_change > 0 ? (
                      <>
                        Measured change: <strong>Initial {progressSummary.initial_score} → Current {progressSummary.latest_score}</strong> (
                        <span className="text-emerald-600 font-semibold">↓ {progressSummary.score_change} pts reduction</span>)
                      </>
                    ) : (
                      <span>Baseline evaluation recorded. Complete 7-day practice to measure improvement.</span>
                    )}
                  </span>
                </div>
                <span className="text-[10px] font-mono text-slate-600 bg-white px-2 py-0.5 rounded border border-slate-200">
                  {scoreTimeline.length} Assessment{scoreTimeline.length > 1 ? 's' : ''}
                </span>
              </div>
            </>
          ) : (
            <div className="py-12 text-center space-y-3 bg-slate-50/50 rounded-2xl border border-dashed border-slate-200">
              <ClipboardList className="w-10 h-10 text-slate-400 mx-auto" />
              <p className="text-xs font-semibold text-slate-700">No Assessment Trajectory Recorded Yet</p>
              <p className="text-[11px] text-slate-500 max-w-sm mx-auto">
                Complete your initial assessment to evaluate your public speaking anxiety and plot your baseline trajectory.
              </p>
              <div className="flex items-center justify-center pt-1">
                <button
                  onClick={() => setActiveTab('assessment')}
                  className="px-4 py-2 bg-brand-600 hover:bg-brand-700 text-white font-semibold text-xs rounded-xl shadow-xs transition-all cursor-pointer"
                >
                  Take Initial Assessment
                </button>
              </div>
            </div>
          )}
        </div>

        {/* 7-Day Plan Mini-Schedule */}
        <div className="glass-card p-6 rounded-3xl border border-slate-200/80 space-y-4 flex flex-col justify-between">
          <div>
            <div className="flex items-center justify-between mb-2">
              <h2 className="text-base font-bold text-slate-900">Your 7-Day Plan</h2>
              {currentPlan?.has_plan && (
                <button
                  onClick={() => setActiveTab('plan')}
                  className="text-xs font-semibold text-brand-600 hover:text-brand-700"
                >
                  View Full
                </button>
              )}
            </div>
            <p className="text-xs text-slate-600 mb-4">
              {currentPlan?.has_plan
                ? (currentPlan.plan_title || 'Personalized Intervention')
                : 'Targeted intervention synthesized from your root causes.'}
            </p>

            {planDays.length > 0 ? (
              <div className="space-y-2.5">
                {planDays.map((item: any, idx: number) => (
                  <div
                    key={idx}
                    onClick={() => setActiveTab('plan')}
                    className={`p-2.5 rounded-xl border flex items-center justify-between cursor-pointer transition-colors text-xs ${item.completed
                        ? 'bg-emerald-50/50 border-emerald-200 text-slate-800'
                        : 'bg-white border-slate-200 hover:border-brand-300 text-slate-600'
                      }`}
                  >
                    <div className="flex items-center space-x-2.5">
                      <span className={`w-4 h-4 rounded-full flex items-center justify-center text-[10px] ${item.completed ? 'bg-emerald-500 text-white font-bold' : 'border border-slate-300'
                        }`}>
                        {item.completed ? '✓' : ''}
                      </span>
                      <span className={item.completed ? 'line-through text-slate-600' : 'font-medium'}>
                        <strong>Day {item.day_number}:</strong> {item.theme || item.objective}
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            ) : (
              <div className="py-8 text-center space-y-2 bg-slate-50/50 rounded-2xl border border-dashed border-slate-200">
                <CalendarCheck className="w-8 h-8 text-slate-400 mx-auto" />
                <p className="text-xs font-medium text-slate-600">No Active Intervention Plan</p>
                <p className="text-[11px] text-slate-400">Complete the initial assessment to generate your personalized plan.</p>
              </div>
            )}
          </div>

          <button
            onClick={() => setActiveTab(currentPlan?.has_plan ? 'plan' : 'assessment')}
            className="w-full mt-4 py-2 bg-brand-50 hover:bg-brand-100 text-brand-700 font-semibold text-xs rounded-xl border border-brand-200 transition-colors flex items-center justify-center space-x-1"
          >
            <span>{currentPlan?.has_plan ? 'Continue Plan' : 'Generate Plan via Assessment'}</span>
            <ArrowRight className="w-3.5 h-3.5" />
          </button>
        </div>
      </div>

      {/* AI Coach Banner */}
      <div className="bg-gradient-to-r from-purple-50 via-indigo-50 to-brand-50 p-6 rounded-3xl border border-indigo-100 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div className="flex items-start space-x-4">
          <div className="w-12 h-12 rounded-2xl bg-indigo-600 text-white flex items-center justify-center flex-shrink-0 shadow-md">
            <BotMessageSquare className="w-6 h-6" />
          </div>
          <div className="space-y-1">
            <h3 className="font-bold text-slate-900 text-sm">Need advice before an upcoming presentation?</h3>
            <p className="text-xs text-slate-600 max-w-xl">
              Ask our personalized AI Speaking Coach questions tailored specifically to your identified root causes.
            </p>
          </div>
        </div>
        <button
          onClick={() => setActiveTab('coach')}
          className="px-5 py-2.5 bg-indigo-600 hover:bg-indigo-700 text-white font-semibold text-xs rounded-xl shadow-xs transition-colors flex items-center justify-center space-x-2 flex-shrink-0"
        >
          <span>Chat with Speaking Coach</span>
          <ArrowRight className="w-4 h-4" />
        </button>
      </div>
    </div>
  );
};
