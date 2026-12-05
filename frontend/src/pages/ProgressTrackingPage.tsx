import React, { useEffect, useState } from 'react';
import { api } from '../services/api';
import {
  TrendingUp,
  RotateCcw,
  Sparkles,
  ArrowRight,
  TrendingDown,
  Layers,
  BarChart3
} from 'lucide-react';
import {
  ResponsiveContainer,
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  RadarChart,
  PolarGrid,
  PolarAngleAxis,
  PolarRadiusAxis,
  Radar,
  Legend
} from 'recharts';

interface ProgressTrackingPageProps {
  setActiveTab: (tab: string) => void;
}

export const ProgressTrackingPage: React.FC<ProgressTrackingPageProps> = ({ setActiveTab }) => {
  const [summary, setSummary] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadProgress();
  }, []);

  const loadProgress = async () => {
    setLoading(true);
    try {
      const res = await api.getProgressSummary();
      setSummary(res);
    } catch (e) {
      console.error('Error loading progress summary', e);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="max-w-4xl mx-auto px-4 py-16 text-center space-y-4">
        <Sparkles className="w-8 h-8 text-brand-600 animate-spin mx-auto" />
        <h2 className="text-base font-bold text-slate-900">Loading Longitudinal Tracking Metrics...</h2>
      </div>
    );
  }

  if (!summary?.total_assessments || summary.total_assessments === 0) {
    return (
      <div className="max-w-xl mx-auto px-4 py-16 text-center space-y-4 bg-white rounded-3xl p-8 border border-slate-200/80 shadow-elevated mt-8">
        <div className="w-12 h-12 rounded-2xl bg-brand-50 border border-brand-200 flex items-center justify-center text-brand-600 mx-auto">
          <TrendingUp className="w-6 h-6" />
        </div>
        <h2 className="text-lg font-bold text-slate-900">No Assessment History Available</h2>
        <p className="text-xs text-slate-600 max-w-md mx-auto leading-relaxed">
          You haven't completed any assessments yet. Complete your public speaking anxiety assessment to start tracking your reduction metrics over time.
        </p>
        <div className="flex items-center justify-center pt-2">
          <button
            onClick={() => setActiveTab('assessment')}
            className="px-6 py-2.5 bg-gradient-to-r from-brand-600 to-indigo-600 hover:from-brand-700 hover:to-indigo-700 text-white font-semibold text-xs rounded-xl shadow-xs transition-all inline-flex items-center space-x-2 cursor-pointer"
          >
            <span>Take Initial Assessment</span>
            <ArrowRight className="w-4 h-4" />
          </button>
        </div>
      </div>
    );
  }

  const radarData = summary?.radar_comparison?.map((item: any) => ({
    factor: item.factor_name.length > 15 ? item.factor_name.substring(0, 14) + '..' : item.factor_name,
    fullName: item.factor_name,
    Initial: item.initial_score,
    Latest: item.latest_score,
  })) || [];

  const timelineData = summary?.score_timeline || [];

  const hasMultipleAssessments = (summary.total_assessments || 0) >= 2;

  return (
    <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <div className="inline-flex items-center space-x-2 text-brand-600 bg-brand-50 px-3 py-1 rounded-full text-xs font-semibold mb-2">
            <TrendingUp className="w-3.5 h-3.5" />
            <span>Longitudinal Progress</span>
          </div>
          <h1 className="text-2xl sm:text-3xl font-bold text-slate-900 tracking-tight">
            Progress Tracking &amp; Reassessment
          </h1>
          <p className="text-xs sm:text-sm text-slate-600 max-w-2xl mt-1">
            Comparing pre-intervention baseline metrics against follow-up assessment scores.
          </p>
        </div>

        <button
          onClick={() => setActiveTab('assessment')}
          className="px-5 py-2.5 bg-brand-600 hover:bg-brand-700 text-white font-semibold text-xs rounded-xl shadow-xs transition-all flex items-center space-x-2 flex-shrink-0"
        >
          <RotateCcw className="w-4 h-4" />
          <span>Take Follow-Up Assessment</span>
        </button>
      </div>

      {/* Top Pre vs Post Comparison Card */}
      <div className="bg-white rounded-3xl p-6 sm:p-8 border border-slate-200 shadow-elevated">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 text-center items-center">
          <div className="p-4 rounded-2xl bg-slate-50 border border-slate-100 space-y-1">
            <span className="text-xs text-slate-600 font-semibold uppercase tracking-wider">Baseline Assessment</span>
            <div className="text-4xl font-black text-slate-800">
              {summary?.initial_score ?? '--'}
            </div>
            <span className="text-[11px] font-semibold text-amber-700 bg-amber-50 px-2.5 py-0.5 rounded-full inline-block">
              {summary?.initial_level ?? 'Recorded'} Anxiety
            </span>
          </div>

          <div className="p-4 rounded-2xl bg-emerald-50/50 border border-emerald-100 space-y-1">
            <span className="text-xs text-emerald-800 font-semibold uppercase tracking-wider">Follow-Up Assessment</span>
            <div className="text-4xl font-black text-emerald-700">
              {hasMultipleAssessments ? (summary?.latest_score ?? '--') : 'Pending'}
            </div>
            <span className="text-[11px] font-semibold text-emerald-800 bg-emerald-100 px-2.5 py-0.5 rounded-full inline-block">
              {hasMultipleAssessments ? `${summary?.latest_level || 'Moderate'} Anxiety` : 'Awaiting Reassessment'}
            </span>
          </div>

          <div className="p-4 rounded-2xl bg-indigo-50 border border-indigo-100 space-y-1">
            <span className="text-xs text-indigo-900 font-semibold uppercase tracking-wider">Quantified Change</span>
            <div className="text-4xl font-black text-brand-600">
              {hasMultipleAssessments 
                ? `${summary?.score_change > 0 ? '↓ ' : ''}${summary?.score_change} pts` 
                : '--'}
            </div>
            <span className="text-[11px] font-semibold text-brand-800 bg-white px-2.5 py-0.5 rounded-full border border-brand-200 inline-block">
              {hasMultipleAssessments ? 'Score Reduction' : 'Complete Reassessment to Measure'}
            </span>
          </div>
        </div>

        <div className="mt-6 pt-4 border-t border-slate-100 text-xs text-slate-600 leading-relaxed text-center">
          <p>
            {hasMultipleAssessments
              ? (summary?.interpretation || `Your anxiety score has reduced by ${summary?.score_change} points compared to baseline.`)
              : 'Initial baseline recorded. Complete your personalized exercises and take a follow-up assessment to track your score progression.'}
          </p>
          <p className="text-[11px] text-slate-600 mt-1 italic">{summary?.disclaimer || "Scores represent prototype psychometric estimates and do not constitute clinical diagnosis."}</p>
        </div>
      </div>

      {/* Two Responsive Charts: Line Chart + Radar Chart */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Line Chart: Anxiety Progress */}
        <div className="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200 shadow-sm space-y-4">
          <div>
            <h2 className="text-base font-bold text-slate-900 flex items-center space-x-2">
              <TrendingDown className="w-5 h-5 text-emerald-600" />
              <span>Anxiety Score Trajectory</span>
            </h2>
            <p className="text-xs text-slate-600">Timeline of assessment submissions</p>
          </div>

          <div className="h-64 w-full pt-2">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={timelineData} margin={{ top: 10, right: 20, bottom: 10, left: -10 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="#f1f5f9" />
                <XAxis dataKey="assessment_number" tick={{ fontSize: 11, fill: '#64748b' }} />
                <YAxis domain={[0, 100]} tick={{ fontSize: 11, fill: '#64748b' }} />
                <Tooltip
                  contentStyle={{
                    backgroundColor: '#ffffff',
                    borderRadius: '12px',
                    border: '1px solid #e2e8f0',
                    fontSize: '12px',
                  }}
                  formatter={(val: any) => [`${val} / 100`, 'Score']}
                />
                <Line
                  type="monotone"
                  dataKey="anxiety_score"
                  stroke="#10b981"
                  strokeWidth={3}
                  dot={{ r: 6, fill: '#10b981', strokeWidth: 2, stroke: '#fff' }}
                  activeDot={{ r: 8 }}
                />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Radar Chart: Factor Comparison (Before vs After) */}
        <div className="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200 shadow-sm space-y-4">
          <div>
            <h2 className="text-base font-bold text-slate-900 flex items-center space-x-2">
              <BarChart3 className="w-5 h-5 text-brand-600" />
              <span>Factor-Wise Radar Shift (Pre vs Post)</span>
            </h2>
            <p className="text-xs text-slate-600">Comparison of initial baseline vs follow-up across 8 dimensions</p>
          </div>

          <div className="h-64 w-full pt-2">
            <ResponsiveContainer width="100%" height="100%">
              <RadarChart outerRadius={90} data={radarData}>
                <PolarGrid stroke="#e2e8f0" />
                <PolarAngleAxis dataKey="factor" tick={{ fontSize: 9, fill: '#475569' }} />
                <PolarRadiusAxis angle={30} domain={[0, 100]} tick={{ fontSize: 9 }} />
                <Radar
                  name="Initial Baseline"
                  dataKey="Initial"
                  stroke="#f43f5e"
                  fill="#f43f5e"
                  fillOpacity={0.25}
                />
                <Radar
                  name="Latest Reassessment"
                  dataKey="Latest"
                  stroke="#4f46e5"
                  fill="#4f46e5"
                  fillOpacity={0.35}
                />
                <Legend wrapperStyle={{ fontSize: '11px', paddingTop: '10px' }} />
                <Tooltip
                  contentStyle={{
                    backgroundColor: '#ffffff',
                    borderRadius: '12px',
                    border: '1px solid #e2e8f0',
                    fontSize: '11px',
                  }}
                />
              </RadarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      {/* Practice & Cycle Summary Badges */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
        <div className="glass-card p-4 rounded-2xl border border-slate-200 text-center">
          <span className="text-xs text-slate-600 block">Total Assessments</span>
          <span className="text-2xl font-bold text-slate-900">{summary?.total_assessments ?? 2}</span>
        </div>
        <div className="glass-card p-4 rounded-2xl border border-slate-200 text-center">
          <span className="text-xs text-slate-600 block">Active Cycle</span>
          <span className="text-2xl font-bold text-brand-600">Cycle {summary?.active_cycle_number ?? 1}</span>
        </div>
        <div className="glass-card p-4 rounded-2xl border border-slate-200 text-center">
          <span className="text-xs text-slate-600 block">Cycles Completed</span>
          <span className="text-2xl font-bold text-emerald-600">{summary?.completed_cycles_count ?? 0}</span>
        </div>
        <div className="glass-card p-4 rounded-2xl border border-slate-200 text-center">
          <span className="text-xs text-slate-600 block">Practice Minutes</span>
          <span className="text-2xl font-bold text-slate-900">{summary?.total_practice_minutes ?? 0}m</span>
        </div>
      </div>

      {/* Multi-Cycle Intervention Progression History */}
      {summary?.cycles_summary && summary.cycles_summary.length > 0 && (
        <div className="bg-white rounded-3xl p-6 sm:p-8 border border-slate-200 shadow-sm space-y-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-2.5">
              <div className="w-8 h-8 rounded-xl bg-brand-50 border border-brand-200 flex items-center justify-center text-brand-600">
                <Layers className="w-4 h-4" />
              </div>
              <div>
                <h2 className="text-base font-bold text-slate-900">Adaptive Multi-Cycle Progression History</h2>
                <p className="text-xs text-slate-500">Track how your 7-day plans adaptively escalate in difficulty across cycles</p>
              </div>
            </div>

            <button
              onClick={() => setActiveTab('plan')}
              className="text-xs font-semibold text-brand-600 hover:text-brand-700 flex items-center space-x-1 cursor-pointer"
            >
              <span>View Current Plan</span>
              <ArrowRight className="w-3.5 h-3.5" />
            </button>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-3.5 pt-1">
            {summary.cycles_summary.map((cycle: any) => (
              <div
                key={cycle.id}
                className="p-4 rounded-2xl border border-slate-200 hover:border-brand-300 transition-all bg-slate-50/50 space-y-2.5"
              >
                <div className="flex items-center justify-between">
                  <div className="flex items-center space-x-2">
                    <span className="text-xs font-bold text-slate-900">Cycle {cycle.cycle_number}</span>
                    <span className={`text-[10px] font-semibold px-2 py-0.5 rounded-full ${
                      cycle.status === 'completed'
                        ? 'bg-emerald-100 text-emerald-800'
                        : 'bg-brand-100 text-brand-800'
                    }`}>
                      {cycle.status === 'completed' ? 'Completed' : 'Active (In Progress)'}
                    </span>
                  </div>
                  <span className="text-xs font-mono font-bold text-slate-700">
                    {Math.round(cycle.completion_percentage)}%
                  </span>
                </div>

                <p className="text-xs font-semibold text-slate-800">
                  {cycle.plan_title}
                </p>

                <div className="flex items-center justify-between text-[11px] text-slate-500 pt-1 border-t border-slate-100">
                  <span>Level: <strong className="text-slate-700">{cycle.difficulty_level}</strong></span>
                  <span>{cycle.completed_at ? `Done ${cycle.completed_at}` : `Started ${cycle.started_at || 'Recently'}`}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};
