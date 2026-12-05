import React, { useEffect, useState } from 'react';
import { api } from '../services/api';
import {
  Sparkles,
  Award,
  CheckCircle2,
  AlertTriangle,
  ArrowRight,
  TrendingDown,
  Info,
  CalendarCheck,
  Dumbbell,
  HelpCircle,
  Activity,
  Layers,
  BarChart2
} from 'lucide-react';
import {
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  Cell
} from 'recharts';

interface AssessmentResultPageProps {
  resultData?: any;
  setActiveTab: (tab: string) => void;
}

export const AssessmentResultPage: React.FC<AssessmentResultPageProps> = ({
  resultData,
  setActiveTab
}) => {
  const [result, setResult] = useState<any>(resultData || null);
  const [loading, setLoading] = useState(!resultData);

  useEffect(() => {
    if (!resultData) {
      loadLatestResult();
    }
  }, [resultData]);

  const loadLatestResult = async () => {
    setLoading(true);
    try {
      const res = await api.getLatestAssessment();
      setResult(res);
    } catch (e) {
      console.error('Error loading latest assessment', e);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="max-w-4xl mx-auto px-4 py-16 text-center space-y-4">
        <Sparkles className="w-8 h-8 text-brand-600 animate-spin mx-auto" />
        <h2 className="text-base font-bold text-slate-900">Loading AI Root-Cause Assessment...</h2>
      </div>
    );
  }

  if (!result) {
    return (
      <div className="max-w-xl mx-auto px-4 py-16 text-center space-y-4">
        <AlertTriangle className="w-10 h-10 text-amber-500 mx-auto" />
        <h2 className="text-lg font-bold text-slate-900">No Assessment Found</h2>
        <p className="text-xs text-slate-600">Please complete the initial questionnaire to view your personalized results.</p>
        <button
          onClick={() => setActiveTab('assessment')}
          className="px-5 py-2.5 bg-brand-600 text-white font-semibold text-xs rounded-xl shadow-sm"
        >
          Start Assessment Now
        </button>
      </div>
    );
  }

  const factorChartData = result.factor_scores?.map((f: any) => ({
    name: f.factor_name.length > 18 ? f.factor_name.substring(0, 16) + '...' : f.factor_name,
    fullName: f.factor_name,
    score: f.score,
    rank: f.rank
  })) || [];

  return (
    <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8">
      {/* Top Banner: Assessment Completed Notice */}
      <div className="bg-indigo-50 border border-indigo-200/80 p-4 rounded-2xl flex items-center justify-between text-xs text-indigo-900">
        <div className="flex items-center space-x-2">
          <Info className="w-4 h-4 text-brand-600 flex-shrink-0" />
          <span>
            <strong>Assessment Completed:</strong> Here are your personalized public speaking apprehension metrics and tailored coaching strategies.
          </span>
        </div>
        <span className="text-[10px] font-mono bg-white px-2 py-1 rounded border border-indigo-200 text-indigo-700 flex-shrink-0 ml-2">
          Student ID: {result.participant_id}
        </span>
      </div>

      {/* Main Score Hero Card */}
      <div className="bg-white rounded-3xl p-6 sm:p-8 border border-slate-200 shadow-elevated grid grid-cols-1 md:grid-cols-3 gap-6 items-center">
        {/* Score Dial */}
        <div className="text-center md:border-r md:border-slate-100 pr-0 md:pr-6 space-y-2">
          <span className="text-xs font-semibold text-slate-600 uppercase tracking-wider">
            Overall Anxiety Score
          </span>
          <div className="flex items-baseline justify-center space-x-1">
            <span className="text-5xl font-black text-brand-600">
              {result.anxiety_score}
            </span>
            <span className="text-sm font-medium text-slate-600">/ 100</span>
          </div>
          <div>
            <span className="inline-block bg-amber-100 text-amber-800 text-xs font-bold px-3 py-1 rounded-full border border-amber-200">
              {result.anxiety_level} Anxiety Level
            </span>
          </div>
          <p className="text-[11px] text-slate-600 pt-1">
            Calculated statistically from multi-factor responses.
          </p>
        </div>

        {/* Statistical Descriptive Summary */}
        <div className="space-y-3">
          <div className="flex items-center space-x-2">
            <BarChart2 className="w-4 h-4 text-slate-700" />
            <span className="text-xs font-bold text-slate-900 uppercase tracking-wider">
              Statistical Indicators
            </span>
          </div>
          <div className="grid grid-cols-3 gap-2 text-center text-xs">
            <div className="bg-slate-50 p-2.5 rounded-xl border border-slate-100">
              <span className="text-slate-600 block text-[10px]">Factor Mean</span>
              <strong className="text-slate-800 text-sm">{result.stat_mean}%</strong>
            </div>
            <div className="bg-slate-50 p-2.5 rounded-xl border border-slate-100">
              <span className="text-slate-600 block text-[10px]">Std Deviation</span>
              <strong className="text-slate-800 text-sm">±{result.stat_std}</strong>
            </div>
            <div className="bg-slate-50 p-2.5 rounded-xl border border-slate-100">
              <span className="text-slate-600 block text-[10px]">Median</span>
              <strong className="text-slate-800 text-sm">{result.stat_median}%</strong>
            </div>
          </div>
          <p className="text-[11px] text-slate-600 leading-normal">
            Reflects the distribution spread across 8 psychological and behavioral dimensions.
          </p>
        </div>

        {/* AI Confidence & Action */}
        <div className="bg-gradient-to-br from-indigo-50/70 to-brand-50/50 p-5 rounded-2xl border border-indigo-100 space-y-3">
          <div className="flex items-center justify-between text-xs">
            <span className="font-semibold text-brand-900 flex items-center space-x-1">
              <Sparkles className="w-3.5 h-3.5 text-brand-600" />
              <span>AI Classifier Fusion</span>
            </span>
            <span className="bg-white font-mono text-[10px] text-brand-700 font-bold px-2 py-0.5 rounded border border-brand-200">
              {Math.round(result.ai_confidence * 100)}% Confidence
            </span>
          </div>
          <p className="text-[11px] text-slate-700 leading-relaxed">
            Multi-modal synthesis generated tailored interventions targeting your highest contributing factors.
          </p>
          <button
            onClick={() => setActiveTab('plan')}
            className="w-full py-2 bg-brand-600 hover:bg-brand-700 text-white font-semibold text-xs rounded-xl shadow-xs transition-colors flex items-center justify-center space-x-1.5"
          >
            <span>Start 7-Day Improvement Plan</span>
            <ArrowRight className="w-3.5 h-3.5" />
          </button>
        </div>
      </div>

      {/* Top 3 AI-Identified Contributing Factors (Podium Cards) */}
      <div className="space-y-4">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-lg font-bold text-slate-900 flex items-center space-x-2">
              <Sparkles className="w-5 h-5 text-brand-600" />
              <span>AI-Identified Primary Root Causes</span>
            </h2>
            <p className="text-xs text-slate-600">
              Ranked factors contributing most significantly to your public speaking apprehension
            </p>
          </div>
          <span className="text-[11px] font-semibold text-indigo-700 bg-indigo-50 px-2.5 py-1 rounded-lg border border-indigo-100">
            AI / ML Generated
          </span>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          {result.top_3_root_causes?.map((item: any, idx: number) => {
            const medals = ['🥇 1st Primary', '🥈 2nd Secondary', '🥉 3rd Secondary'];
            const colors = [
              'border-amber-300 bg-gradient-to-b from-amber-50/50 to-white',
              'border-slate-300 bg-gradient-to-b from-slate-50/50 to-white',
              'border-orange-200 bg-gradient-to-b from-orange-50/30 to-white'
            ];
            return (
              <div
                key={idx}
                className={`p-5 rounded-2xl border ${colors[idx]} shadow-xs space-y-3 relative overflow-hidden`}
              >
                <div className="flex items-center justify-between">
                  <span className="text-xs font-bold text-slate-700">{medals[idx]}</span>
                  <span className="text-sm font-black text-brand-700 font-mono">
                    {item.score}%
                  </span>
                </div>
                <h3 className="font-bold text-slate-900 text-sm">{item.factor_name}</h3>
                <div className="w-full bg-slate-100 rounded-full h-1.5 overflow-hidden">
                  <div
                    className="bg-brand-600 h-1.5 rounded-full"
                    style={{ width: `${item.score}%` }}
                  ></div>
                </div>
              </div>
            );
          })}
        </div>
      </div>

      {/* AI Interpretation Box */}
      <div className="p-6 rounded-3xl bg-slate-900 text-white shadow-elevated space-y-3">
        <div className="flex items-center space-x-2 text-brand-400 text-xs font-bold uppercase tracking-wider">
          <Sparkles className="w-4 h-4" />
          <span>AI Interpretation &amp; Diagnostic Synthesis</span>
        </div>
        <p className="text-xs sm:text-sm text-slate-200 leading-relaxed font-normal">
          {result.ai_interpretation}
        </p>
      </div>

      {/* Explainable AI: "Why did the AI identify this factor?" */}
      <div className="bg-white rounded-3xl p-6 sm:p-8 border border-slate-200 shadow-sm space-y-6">
        <div className="flex items-center justify-between pb-2 border-b border-slate-100">
          <div>
            <h2 className="text-base font-bold text-slate-900 flex items-center space-x-2">
              <HelpCircle className="w-4 h-4 text-brand-600" />
              <span>Explainable AI: Why did the AI identify these factors?</span>
            </h2>
            <p className="text-xs text-slate-600">
              Transparent, evidence-based reasoning correlating your quantitative survey items with qualitative cues.
            </p>
          </div>
          <span className="text-[10px] font-mono text-emerald-700 bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200">
            Transparent XAI
          </span>
        </div>

        <div className="space-y-4">
          {result.explainable_ai?.map((exp: any, idx: number) => (
            <div key={idx} className="p-4 rounded-2xl bg-slate-50 border border-slate-200/80 space-y-2.5">
              <div className="flex items-center justify-between">
                <h4 className="font-bold text-slate-900 text-xs sm:text-sm flex items-center space-x-2">
                  <span className="w-5 h-5 rounded-full bg-brand-100 text-brand-700 text-[11px] font-bold flex items-center justify-center">
                    {exp.rank}
                  </span>
                  <span>{exp.factor_name}</span>
                </h4>
                <span className="text-xs font-bold text-brand-600 font-mono">
                  {exp.score_percentage}% Score Weight
                </span>
              </div>

              <p className="text-xs text-slate-700 leading-relaxed font-normal">
                {exp.rationale}
              </p>

              <div className="space-y-1 pt-1">
                <span className="text-[11px] font-semibold text-slate-500 uppercase tracking-wider block">
                  Identified Evidence Signals:
                </span>
                <ul className="text-xs text-slate-600 space-y-1 list-disc list-inside">
                  {exp.key_signals?.map((sig: string, sIdx: number) => (
                    <li key={sIdx} className="leading-snug">{sig}</li>
                  ))}
                </ul>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Full 8-Factor Distribution Bar Chart */}
      <div className="bg-white rounded-3xl p-6 sm:p-8 border border-slate-200 shadow-sm space-y-4">
        <div>
          <h2 className="text-base font-bold text-slate-900 flex items-center space-x-2">
            <BarChart2 className="w-4 h-4 text-brand-600" />
            <span>Complete 8-Factor Profile Breakdown</span>
          </h2>
          <p className="text-xs text-slate-600">Percentage score across all evaluated speaking dimensions</p>
        </div>

        <div className="h-64 w-full pt-2">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={factorChartData} layout="vertical" margin={{ top: 5, right: 30, left: 40, bottom: 5 }}>
              <XAxis type="number" domain={[0, 100]} tick={{ fontSize: 11, fill: '#64748b' }} />
              <YAxis dataKey="name" type="category" tick={{ fontSize: 11, fill: '#334155' }} width={120} />
              <Tooltip
                contentStyle={{
                  backgroundColor: '#ffffff',
                  borderRadius: '12px',
                  boxShadow: '0 4px 20px -2px rgba(0, 0, 0, 0.1)',
                  border: '1px solid #e2e8f0',
                  fontSize: '12px',
                }}
                formatter={(val: any, name: any, item: any) => [`${val}%`, item.payload.fullName]}
              />
              <Bar dataKey="score" radius={[0, 6, 6, 0]}>
                {factorChartData.map((entry: any, index: number) => (
                  <Cell
                    key={`cell-${index}`}
                    fill={entry.rank <= 3 ? '#4f46e5' : '#94a3b8'}
                  />
                ))}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Recommended Interventions CTA */}
      <div className="bg-gradient-to-r from-brand-600 via-indigo-600 to-indigo-800 rounded-3xl p-6 sm:p-8 text-white shadow-elevated flex flex-col md:flex-row md:items-center justify-between gap-6">
        <div className="space-y-2">
          <h3 className="text-xl font-bold">Ready to address your identified factors?</h3>
          <p className="text-xs text-indigo-100 max-w-lg leading-relaxed">
            Your personalized 7-day speaking improvement plan has been automatically generated based on these root causes.
          </p>
        </div>
        <div className="flex flex-wrap gap-3">
          <button
            onClick={() => setActiveTab('plan')}
            className="px-5 py-3 bg-white text-brand-700 hover:bg-brand-50 font-bold text-xs rounded-xl shadow-sm transition-all flex items-center space-x-2"
          >
            <CalendarCheck className="w-4 h-4" />
            <span>Open 7-Day Plan</span>
          </button>
          <button
            onClick={() => setActiveTab('practice')}
            className="px-5 py-3 bg-indigo-500/50 hover:bg-indigo-500 text-white font-semibold text-xs rounded-xl border border-white/20 transition-all flex items-center space-x-2"
          >
            <Dumbbell className="w-4 h-4" />
            <span>Practice Drills</span>
          </button>
        </div>
      </div>
    </div>
  );
};
