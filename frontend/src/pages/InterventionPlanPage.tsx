import React, { useEffect, useState } from 'react';
import { api } from '../services/api';
import {
  CalendarCheck,
  CheckCircle2,
  Clock,
  Sparkles,
  ArrowRight,
  Target,
  Award,
  TrendingDown,
  Layers,
  Zap,
  CheckCheck,
  ChevronRight,
  ChevronDown,
  ChevronUp,
  ShieldAlert,
  Flame,
  FileText,
  Play
} from 'lucide-react';
import { DailyActivityModal } from '../components/DailyActivityModal';

interface InterventionPlanPageProps {
  setActiveTab: (tab: string) => void;
}

export const InterventionPlanPage: React.FC<InterventionPlanPageProps> = ({ setActiveTab }) => {
  const [planData, setPlanData] = useState<any>(null);
  const [availableCycles, setAvailableCycles] = useState<any[]>([]);
  const [selectedCycleId, setSelectedCycleId] = useState<number | null>(null);
  const [loading, setLoading] = useState(true);
  const [updatingDay, setUpdatingDay] = useState<number | null>(null);
  const [activeModalDay, setActiveModalDay] = useState<any>(null);
  const [generatingCycle, setGeneratingCycle] = useState(false);
  const [noticeMessage, setNoticeMessage] = useState<string | null>(null);

  useEffect(() => {
    loadPlan();
  }, []);

  const loadPlan = async (cycleId?: number) => {
    setLoading(true);
    try {
      if (cycleId) {
        const res = await api.getInterventionById(cycleId);
        setPlanData(res);
        setSelectedCycleId(res.id);
        if (res.available_cycles) {
          setAvailableCycles(res.available_cycles);
        }
      } else {
        const res = await api.getCurrentIntervention();
        setPlanData(res);
        if (res.id) setSelectedCycleId(res.id);
        if (res.available_cycles) {
          setAvailableCycles(res.available_cycles);
        }
      }
    } catch (e) {
      console.error('Error loading intervention plan', e);
    } finally {
      setLoading(false);
    }
  };

  const handleToggleDay = async (dayNumber: number, currentCompleted: boolean) => {
    if (!planData?.id) return;
    setUpdatingDay(dayNumber);
    try {
      const res = await api.toggleDayTask(planData.id, dayNumber, !currentCompleted);
      setPlanData((prev: any) => ({
        ...prev,
        completion_percentage: res.completion_percentage,
        status: res.status,
        completed_at: res.completed_at,
        plan_details: {
          ...prev.plan_details,
          days: res.days
        }
      }));

      // Update in availableCycles list
      setAvailableCycles((prev) =>
        prev.map((c) =>
          c.id === planData.id
            ? { ...c, completion_percentage: res.completion_percentage, status: res.status }
            : c
        )
      );

      if (res.completion_percentage >= 100) {
        setNoticeMessage(`Congratulations! You completed all 7 days of Cycle ${planData.cycle_number || 1}. You are ready for evaluation and Cycle ${(planData.cycle_number || 1) + 1}!`);
      }
    } catch (e) {
      console.error('Error toggling day', e);
    } finally {
      setUpdatingDay(null);
    }
  };

  const handleGenerateNextCycle = async () => {
    setGeneratingCycle(true);
    try {
      const res = await api.generateNextCycle();
      setNoticeMessage(res.message);
      await loadPlan();
    } catch (e: any) {
      alert(e.message || 'Error generating next cycle. Ensure you have submitted a follow-up assessment.');
    } finally {
      setGeneratingCycle(false);
    }
  };

  const handleActivityCompleted = (updatedDay: any, newCompletionPct: number, newStatus: string) => {
    setPlanData((prev: any) => ({
      ...prev,
      completion_percentage: newCompletionPct,
      status: newStatus,
      plan_details: {
        ...prev.plan_details,
        days: prev.plan_details.days.map((d: any) =>
          d.day_number === updatedDay.day_number ? updatedDay : d
        )
      }
    }));

    setAvailableCycles((prev) =>
      prev.map((c) =>
        c.id === planData.id
          ? { ...c, completion_percentage: newCompletionPct, status: newStatus }
          : c
      )
    );

    setNoticeMessage(`Day ${updatedDay.day_number} interactive exercise completed and saved! Progress updated to ${Math.round(newCompletionPct)}%.`);
  };

  if (loading) {
    return (
      <div className="max-w-4xl mx-auto px-4 py-16 text-center space-y-4">
        <Sparkles className="w-8 h-8 text-brand-600 animate-spin mx-auto" />
        <h2 className="text-base font-bold text-slate-900">Loading Adaptive Intervention Plan...</h2>
      </div>
    );
  }

  if (!planData?.has_plan) {
    return (
      <div className="max-w-xl mx-auto px-4 py-16 text-center space-y-5 bg-white rounded-3xl p-8 border border-slate-200 shadow-sm">
        <Target className="w-12 h-12 text-brand-600 mx-auto" />
        <h2 className="text-lg font-bold text-slate-900">No Active Intervention Plan</h2>
        <p className="text-xs text-slate-600 leading-relaxed">
          Complete the public speaking anxiety assessment to let the AI synthesize your personalized 7-day schedule.
        </p>
        <div className="flex items-center justify-center pt-2">
          <button
            onClick={() => setActiveTab('assessment')}
            className="w-full sm:w-auto px-6 py-2.5 bg-brand-600 hover:bg-brand-700 text-white font-semibold text-xs rounded-xl shadow-xs transition-all cursor-pointer"
          >
            Take Initial Assessment
          </button>
        </div>
      </div>
    );
  }

  const days = planData.plan_details?.days || [];
  const pct = Math.round(planData.completion_percentage || 0);
  const cycleNumber = planData.cycle_number || 1;
  const difficultyLevel = planData.difficulty_level || 'Foundation (Tier 1)';

  // Difficulty badge styling
  const getDifficultyBadge = (diff: string) => {
    if (diff.includes('Foundation') || diff.includes('Tier 1')) {
      return {
        bg: 'bg-emerald-50 text-emerald-700 border-emerald-200',
        dot: 'bg-emerald-500',
        label: 'Tier 1: Foundation & Desensitization'
      };
    }
    if (diff.includes('Application') || diff.includes('Tier 2')) {
      return {
        bg: 'bg-indigo-50 text-indigo-700 border-indigo-200',
        dot: 'bg-indigo-500',
        label: 'Tier 2: Intermediate Application & Agility'
      };
    }
    return {
      bg: 'bg-purple-50 text-purple-700 border-purple-200',
      dot: 'bg-purple-500',
      label: 'Tier 3: Advanced Mastery & Stress Inoculation'
    };
  };

  const diffBadge = getDifficultyBadge(difficultyLevel);

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-6">
      
      {/* Top Banner Notice */}
      {noticeMessage && (
        <div className="p-4 rounded-2xl bg-indigo-50 border border-indigo-200 flex items-center justify-between text-xs text-indigo-900 font-medium">
          <div className="flex items-center space-x-2">
            <Sparkles className="w-4 h-4 text-brand-600 flex-shrink-0" />
            <span>{noticeMessage}</span>
          </div>
          <button
            onClick={() => setNoticeMessage(null)}
            className="text-indigo-600 hover:text-indigo-900 font-bold ml-3 cursor-pointer"
          >
            ✕
          </button>
        </div>
      )}

      {/* Multi-Cycle Tabs */}
      {availableCycles.length > 1 && (
        <div className="flex items-center justify-between gap-3 bg-white p-3.5 rounded-2xl border border-slate-200 shadow-xs">
          <div className="flex items-center space-x-2 overflow-x-auto pb-1 sm:pb-0">
            <span className="text-xs font-bold text-slate-700 flex items-center space-x-1 pl-1 pr-2">
              <Layers className="w-4 h-4 text-brand-600" />
              <span>Intervention Cycles:</span>
            </span>
            {availableCycles.map((c) => {
              const isSelected = c.id === planData.id;
              return (
                <button
                  key={c.id}
                  type="button"
                  onClick={() => loadPlan(c.id)}
                  className={`px-3 py-1.5 rounded-xl text-xs font-semibold flex items-center space-x-1.5 transition-all cursor-pointer flex-shrink-0 ${
                    isSelected
                      ? 'bg-brand-600 text-white shadow-xs'
                      : 'bg-slate-50 text-slate-700 hover:bg-slate-100 border border-slate-200'
                  }`}
                >
                  <span>Cycle {c.cycle_number}</span>
                  {c.status === 'completed' && <CheckCheck className="w-3.5 h-3.5 text-emerald-400" />}
                  <span className="text-[10px] opacity-80">({Math.round(c.completion_percentage)}%)</span>
                </button>
              );
            })}
          </div>
        </div>
      )}

      {/* Main Plan Hero Card */}
      <div className="bg-gradient-to-r from-brand-700 via-indigo-700 to-indigo-900 rounded-3xl p-6 sm:p-8 text-white shadow-elevated space-y-5">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div className="space-y-2">
            <div className="flex flex-wrap items-center gap-2">
              <span className="inline-flex items-center space-x-1.5 bg-white/10 px-3 py-1 rounded-full text-xs text-indigo-100 border border-white/10">
                <Sparkles className="w-3.5 h-3.5 text-brand-300" />
                <span>Cycle {cycleNumber} of Adaptive Progression</span>
              </span>
              <span className={`inline-flex items-center space-x-1.5 px-3 py-1 rounded-full text-xs font-semibold border ${diffBadge.bg}`}>
                <span className={`w-2 h-2 rounded-full ${diffBadge.dot}`}></span>
                <span>{diffBadge.label}</span>
              </span>
            </div>

            <h1 className="text-2xl sm:text-3xl font-bold tracking-tight">
              {planData.plan_title}
            </h1>
            <p className="text-xs text-indigo-100 max-w-xl leading-relaxed">
              Targeted cognitive-behavioral micro-drills dynamically escalated from your assessment results and past cycle performance.
            </p>
          </div>

          <div className="bg-white/10 p-4 rounded-2xl border border-white/15 text-center flex-shrink-0 min-w-[110px]">
            <span className="text-[10px] text-indigo-200 uppercase font-semibold block">Cycle Progress</span>
            <span className="text-3xl font-black text-white">{pct}%</span>
            <span className="text-[10px] text-indigo-200 block capitalize mt-0.5">
              {planData.status === 'completed' ? 'Completed' : 'Active'}
            </span>
          </div>
        </div>

        {/* Progress bar */}
        <div className="w-full bg-white/20 rounded-full h-2.5 overflow-hidden">
          <div
            className="bg-emerald-400 h-2.5 rounded-full transition-all duration-500"
            style={{ width: `${pct}%` }}
          ></div>
        </div>
      </div>

      {/* 7-Day Interactive Action Schedule */}
      <div className="space-y-4">
        <div className="flex items-center justify-between">
          <h2 className="text-base font-bold text-slate-900 flex items-center space-x-2">
            <CalendarCheck className="w-5 h-5 text-brand-600" />
            <span>Cycle {cycleNumber} Daily Action Schedule</span>
          </h2>
          <span className="text-xs text-slate-600">
            Click any day to open its guided interactive activity screen
          </span>
        </div>

        <div className="space-y-3">
          {days.map((day: any) => {
            const reflectionText = day.activity_data?.reflection;
            const confBefore = day.activity_data?.confidence_before;
            const confAfter = day.activity_data?.confidence_after;

            return (
              <div
                key={day.day_number}
                onClick={() => setActiveModalDay(day)}
                className={`p-5 rounded-2xl border transition-all duration-200 flex flex-col sm:flex-row sm:items-start justify-between gap-4 cursor-pointer group ${
                  day.completed
                    ? 'bg-emerald-50/40 border-emerald-200/90 shadow-2xs hover:border-emerald-400'
                    : day.is_reinforcement
                    ? 'bg-amber-50/20 border-amber-200/90 hover:border-amber-400 shadow-xs'
                    : 'bg-white border-slate-200 hover:border-brand-400 shadow-xs hover:shadow-sm'
                }`}
              >
                <div className="flex items-start space-x-3.5">
                  <div
                    className={`mt-0.5 w-6 h-6 rounded-lg flex items-center justify-center transition-colors flex-shrink-0 ${
                      day.completed
                        ? 'bg-emerald-600 text-white shadow-2xs'
                        : 'border-2 border-slate-300 group-hover:border-brand-500 bg-white text-slate-400 group-hover:text-brand-600'
                    }`}
                  >
                    {day.completed ? <CheckCircle2 className="w-4 h-4" /> : <Play className="w-3 h-3 ml-0.5" />}
                  </div>

                  <div className="space-y-1.5 min-w-0">
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="text-xs font-bold text-slate-900">{day.title}</span>
                      
                      {day.is_reinforcement && (
                        <span className="text-[10px] font-bold bg-amber-100 text-amber-800 px-2 py-0.5 rounded-full flex items-center space-x-1 border border-amber-200">
                          <Zap className="w-3 h-3 text-amber-600" />
                          <span>Reinforcement Drill</span>
                        </span>
                      )}

                      <span className="text-[10px] text-slate-600 font-mono bg-slate-100 px-2 py-0.5 rounded-full flex items-center space-x-1">
                        <Clock className="w-3 h-3 text-slate-600" />
                        <span>{day.duration_minutes} mins</span>
                      </span>

                      {day.difficulty && (
                        <span className="text-[10px] font-medium text-slate-500 bg-slate-100 px-2 py-0.5 rounded-full">
                          {day.difficulty}
                        </span>
                      )}
                    </div>

                    <p className={`text-xs font-semibold ${day.completed ? 'text-emerald-950' : 'text-slate-800'}`}>
                      {day.task}
                    </p>

                    <p className="text-xs text-slate-600 leading-relaxed font-normal">
                      {day.description}
                    </p>

                    {/* Saved reflection & confidence preview if completed */}
                    {day.completed && (
                      <div className="pt-1 flex flex-wrap items-center gap-2 text-[11px]">
                        {confBefore && confAfter && (
                          <span className="px-2 py-0.5 rounded-md bg-emerald-100/70 text-emerald-900 font-medium">
                            Confidence: {confBefore}/5 → {confAfter}/5 ({confAfter >= confBefore ? `+${confAfter - confBefore}` : confAfter - confBefore})
                          </span>
                        )}
                        {reflectionText && (
                          <span className="text-slate-600 italic line-clamp-1">
                            "{reflectionText}"
                          </span>
                        )}
                      </div>
                    )}
                  </div>
                </div>

                <div className="flex flex-row sm:flex-col items-center sm:items-end justify-between sm:justify-start gap-2 flex-shrink-0 pt-2 sm:pt-0 border-t sm:border-t-0 border-slate-100">
                  <span className={`text-[11px] font-semibold px-2.5 py-0.5 rounded-full ${
                    day.completed ? 'bg-emerald-100 text-emerald-800' : 'bg-brand-50 text-brand-700'
                  }`}>
                    {day.completed ? 'Completed' : 'Pending'}
                  </span>

                  <button
                    type="button"
                    onClick={(e) => {
                      e.stopPropagation();
                      setActiveModalDay(day);
                    }}
                    className={`text-xs font-semibold px-3 py-1.5 rounded-xl transition-all flex items-center space-x-1 cursor-pointer ${
                      day.completed
                        ? 'bg-white hover:bg-slate-100 text-slate-700 border border-slate-200'
                        : 'bg-brand-600 hover:bg-brand-700 text-white shadow-2xs'
                    }`}
                  >
                    <span>{day.completed ? 'Review' : 'Start'}</span>
                    <ArrowRight className="w-3.5 h-3.5" />
                  </button>

                  {day.day_number === 7 && (
                    <button
                      type="button"
                      onClick={(e) => {
                        e.stopPropagation();
                        setActiveTab('assessment');
                      }}
                      className="text-[11px] font-bold text-brand-600 hover:text-brand-700 flex items-center space-x-1 cursor-pointer pt-1"
                    >
                      <span>Take Reassessment</span>
                      <ArrowRight className="w-3 h-3" />
                    </button>
                  )}
                </div>
              </div>
            );
          })}
        </div>
      </div>

      {/* Cycle Completion / Advance to Next Cycle Banner */}
      {pct >= 70 && (
        <div className="p-6 rounded-3xl bg-gradient-to-r from-emerald-50 via-teal-50 to-indigo-50 border border-emerald-200 flex flex-col sm:flex-row sm:items-center justify-between gap-4 shadow-sm">
          <div className="flex items-start space-x-3.5">
            <Award className="w-8 h-8 text-emerald-600 flex-shrink-0" />
            <div className="space-y-1">
              <h3 className="font-bold text-emerald-950 text-sm">
                {pct >= 100
                  ? `Cycle ${cycleNumber} Successfully Completed!`
                  : `Terrific Progress on Cycle ${cycleNumber} (${pct}%)`}
              </h3>
              <p className="text-xs text-emerald-800 leading-relaxed max-w-xl">
                {pct >= 100
                  ? `Evaluate your progress through your follow-up assessment to generate Cycle ${cycleNumber + 1} with escalated difficulty and non-repeating drills.`
                  : 'You are close to finishing this cycle. Complete the remaining days or take a follow-up assessment to measure your anxiety reduction.'}
              </p>
            </div>
          </div>

          <div className="flex flex-col sm:flex-row items-center gap-2.5 flex-shrink-0">
            <button
              onClick={() => setActiveTab('assessment')}
              className="w-full sm:w-auto px-5 py-2.5 bg-brand-600 hover:bg-brand-700 text-white font-semibold text-xs rounded-xl shadow-xs transition-colors flex items-center justify-center space-x-1.5 cursor-pointer"
            >
              <span>Retake Assessment</span>
              <ArrowRight className="w-3.5 h-3.5" />
            </button>

            <button
              onClick={handleGenerateNextCycle}
              disabled={generatingCycle}
              className="w-full sm:w-auto px-5 py-2.5 bg-emerald-600 hover:bg-emerald-700 text-white font-semibold text-xs rounded-xl shadow-xs transition-colors flex items-center justify-center space-x-1.5 cursor-pointer"
            >
              <Sparkles className="w-3.5 h-3.5" />
              <span>{generatingCycle ? 'Evaluating...' : `Advance to Cycle ${cycleNumber + 1}`}</span>
            </button>
          </div>
        </div>
      )}

      {/* Interactive Activity Screen Modal */}
      {activeModalDay && (
        <DailyActivityModal
          isOpen={!!activeModalDay}
          onClose={() => setActiveModalDay(null)}
          day={activeModalDay}
          interventionId={planData.id}
          onActivityCompleted={handleActivityCompleted}
        />
      )}
    </div>
  );
};
