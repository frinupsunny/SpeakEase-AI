import React, { useState, useEffect } from 'react';
import { api } from '../services/api';
import {
  Dumbbell,
  Play,
  Pause,
  RotateCcw,
  CheckCircle2,
  Clock,
  Sparkles
} from 'lucide-react';

export const PracticeModulePage: React.FC = () => {
  const [activities, setActivities] = useState<any[]>([]);
  const [activeActivity, setActiveActivity] = useState<any>(null);
  
  // Timer state
  const [timerSeconds, setTimerSeconds] = useState(0);
  const [isRunning, setIsRunning] = useState(false);
  
  // Random topic sprint generator
  const [randomTopic, setRandomTopic] = useState('How artificial intelligence could transform student learning');
  const topicsPool = [
    'How artificial intelligence could transform student learning',
    'A memorable failure that taught me an invaluable lesson',
    'Why public speaking is a skill that anyone can train',
    'My favorite technological innovation of the decade',
    'The most interesting book or documentary I watched recently',
    'If I could solve one global challenge, what would it be?',
    'Why hobbies are crucial for mental decompression'
  ];

  // Breathing state for 4-7-8 exercise (Inhale 4s -> Hold 7s -> Exhale 8s)
  const [breathPhase, setBreathPhase] = useState<'Inhale' | 'Hold' | 'Exhale'>('Inhale');

  const [saving, setSaving] = useState(false);
  const [successMsg, setSuccessMsg] = useState<string | null>(null);

  useEffect(() => {
    loadActivities();
  }, []);

  // Timer countdown
  useEffect(() => {
    let interval: any = null;
    if (isRunning && timerSeconds > 0) {
      interval = setInterval(() => {
        setTimerSeconds((prev) => {
          if (prev <= 1) {
            setIsRunning(false);
            return 0;
          }
          return prev - 1;
        });
      }, 1000);
    } else {
      clearInterval(interval);
    }
    return () => clearInterval(interval);
  }, [isRunning, timerSeconds]);

  // Breathing cycle animation timer if breathing exercise is active
  useEffect(() => {
    if (activeActivity?.id === 'breathing_exercise' && isRunning) {
      const breathInterval = setInterval(() => {
        setBreathPhase((prevPhase) => {
          if (prevPhase === 'Inhale') return 'Hold';
          if (prevPhase === 'Hold') return 'Exhale';
          return 'Inhale';
        });
      }, 5000);
      return () => clearInterval(breathInterval);
    }
  }, [activeActivity, isRunning]);

  const loadActivities = async () => {
    try {
      const res = await api.getPracticeActivities();
      setActivities(res);
      if (res.length > 0) {
        selectActivity(res[0]);
      }
    } catch (e) {
      console.error('Error loading practice activities', e);
    }
  };

  const selectActivity = (act: any) => {
    setActiveActivity(act);
    setTimerSeconds(act.duration_seconds || 120);
    setIsRunning(false);
    setSuccessMsg(null);
  };

  const handleStartPause = () => {
    setIsRunning(!isRunning);
  };

  const handleResetTimer = () => {
    setIsRunning(false);
    if (activeActivity) {
      setTimerSeconds(activeActivity.duration_seconds || 120);
    }
  };

  const handleCompleteSession = async () => {
    if (!activeActivity) return;
    setSaving(true);
    setSuccessMsg(null);
    try {
      await api.completePractice({
        activity_name: activeActivity.name,
        category: activeActivity.category,
        duration_seconds: activeActivity.duration_seconds || 120,
        notes: `Completed practice session for ${activeActivity.name}.`
      });
      setSuccessMsg(`Session logged successfully! Terrific work.`);
      setIsRunning(false);
    } catch (e) {
      console.error('Error recording practice', e);
    } finally {
      setSaving(false);
    }
  };

  const generateNewTopic = () => {
    const next = topicsPool[Math.floor(Math.random() * topicsPool.length)];
    setRandomTopic(next);
  };

  const formatTime = (secs: number) => {
    const m = Math.floor(secs / 60);
    const s = secs % 60;
    return `${m.toString().padStart(2, '0')}:${s.toString().padStart(2, '0')}`;
  };

  return (
    <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-8">
      {/* Header */}
      <div>
        <div className="inline-flex items-center space-x-2 text-brand-600 bg-brand-50 px-3 py-1 rounded-full text-xs font-semibold mb-2">
          <Dumbbell className="w-3.5 h-3.5" />
          <span>Interactive Communication Gym</span>
        </div>
        <h1 className="text-2xl sm:text-3xl font-bold text-slate-900 tracking-tight">
          Practice Now
        </h1>
        <p className="text-xs sm:text-sm text-slate-600 max-w-2xl mt-1">
          Low-stakes deliberate practice routines to de-escalate anxiety triggers, regulate sympathetic breathing, and build speaking stamina.
        </p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Left Column: Activity Selector */}
        <div className="space-y-3">
          <h2 className="text-xs font-bold text-slate-600 uppercase tracking-wider">
            Available Drills
          </h2>
          <div className="space-y-2">
            {activities.map((act) => {
              const isSelected = activeActivity?.id === act.id;
              return (
                <div
                  key={act.id}
                  onClick={() => selectActivity(act)}
                  className={`p-4 rounded-2xl border cursor-pointer transition-all duration-200 ${
                    isSelected
                      ? 'bg-brand-50/80 border-brand-300 shadow-sm scale-101'
                      : 'bg-white border-slate-200/80 hover:border-slate-300 hover:bg-slate-50'
                  }`}
                >
                  <div className="flex items-center justify-between mb-1">
                    <span className="text-[10px] font-semibold text-brand-700 uppercase tracking-wider bg-white px-2 py-0.5 rounded border border-brand-200">
                      {act.category}
                    </span>
                    <span className="text-[11px] text-slate-600 font-mono flex items-center space-x-1">
                      <Clock className="w-3 h-3" />
                      <span>{Math.round(act.duration_seconds / 60)} min</span>
                    </span>
                  </div>
                  <h3 className="font-bold text-slate-900 text-sm">{act.name}</h3>
                  <p className="text-xs text-slate-600 line-clamp-2 mt-1 leading-normal">
                    {act.description}
                  </p>
                </div>
              );
            })}
          </div>
        </div>

        {/* Right Column: Active Interactive Arena */}
        {activeActivity && (
          <div className="lg:col-span-2 space-y-6">
            <div className="bg-white rounded-3xl p-6 sm:p-8 border border-slate-200 shadow-elevated space-y-6">
              <div className="flex items-center justify-between pb-4 border-b border-slate-100">
                <div>
                  <span className="text-[10px] font-bold text-brand-600 uppercase tracking-wider">
                    Active Session: {activeActivity.category}
                  </span>
                  <h2 className="text-xl font-bold text-slate-900">{activeActivity.name}</h2>
                </div>
                <span className="text-xs text-slate-600 font-mono bg-slate-100 px-3 py-1 rounded-full">
                  Target: {formatTime(activeActivity.duration_seconds)}
                </span>
              </div>

              {/* Specific Interactive Drill Elements */}
              {activeActivity.id === 'breathing_exercise' && (
                <div className="p-8 rounded-3xl bg-slate-900 text-white flex flex-col items-center justify-center space-y-4 shadow-elevated">
                  <div className="relative flex items-center justify-center">
                    <div className={`w-32 h-32 rounded-full border-4 border-brand-400/40 flex items-center justify-center transition-all duration-1000 ${
                      isRunning ? 'animate-breathe' : ''
                    }`}>
                      <div className="text-center">
                        <span className="text-sm uppercase tracking-widest text-brand-300 font-bold block">
                          {isRunning ? breathPhase : 'Ready'}
                        </span>
                        <span className="text-xs text-slate-400">
                          {breathPhase === 'Inhale' ? '4s (Inhale)' : breathPhase === 'Hold' ? '7s (Hold)' : '8s (Slow Exhale)'}
                        </span>
                      </div>
                    </div>
                  </div>
                  <p className="text-xs text-slate-300 text-center max-w-xs">
                    Parasympathetic reset: slow prolonged exhalation signals safety to your cardiovascular vagus nerve.
                  </p>
                </div>
              )}

              {activeActivity.id === 'one_minute_speech' && (
                <div className="p-5 rounded-2xl bg-amber-50/70 border border-amber-200 space-y-3">
                  <div className="flex items-center justify-between">
                    <span className="text-xs font-bold text-amber-800 uppercase tracking-wider flex items-center space-x-1">
                      <Sparkles className="w-3.5 h-3.5" />
                      <span>Random Prompt Sprint</span>
                    </span>
                    <button
                      type="button"
                      onClick={generateNewTopic}
                      className="text-xs font-semibold text-brand-700 hover:text-brand-800 underline"
                    >
                      New Topic
                    </button>
                  </div>
                  <p className="text-sm font-bold text-slate-900 italic">
                    "{randomTopic}"
                  </p>
                  <p className="text-[11px] text-slate-600">
                    Rule: Speak immediately for 60 seconds without saying "sorry" or pausing longer than 3 seconds!
                  </p>
                </div>
              )}

              {/* Instructions and Benefits */}
              <div className="space-y-3 text-xs text-slate-700">
                <div>
                  <strong className="text-slate-900 block mb-1">Session Instructions:</strong>
                  <p className="leading-relaxed text-slate-600">{activeActivity.description}</p>
                </div>
                {activeActivity.benefits && (
                  <div className="bg-slate-50 p-3 rounded-xl border border-slate-100">
                    <strong className="text-slate-900 block mb-0.5">Psychological Benefits:</strong>
                    <p className="leading-relaxed text-slate-600">{activeActivity.benefits}</p>
                  </div>
                )}
              </div>

              {/* Big Digital Countdown Clock */}
              <div className="text-center py-4 bg-slate-50 rounded-2xl border border-slate-100 space-y-1">
                <span className="text-xs text-slate-600 font-semibold uppercase tracking-wider">Remaining Time</span>
                <div className="text-4xl sm:text-5xl font-black font-mono text-slate-900">
                  {formatTime(timerSeconds)}
                </div>
              </div>

              {/* Action Buttons */}
              <div className="flex flex-wrap items-center justify-center gap-3 pt-2">
                <button
                  type="button"
                  onClick={handleStartPause}
                  className={`px-6 py-3 text-white font-bold text-xs rounded-xl shadow-xs transition-all flex items-center space-x-2 ${
                    isRunning ? 'bg-amber-600 hover:bg-amber-700' : 'bg-brand-600 hover:bg-brand-700'
                  }`}
                >
                  {isRunning ? (
                    <>
                      <Pause className="w-4 h-4" />
                      <span>Pause Drill</span>
                    </>
                  ) : (
                    <>
                      <Play className="w-4 h-4" />
                      <span>Start Drill</span>
                    </>
                  )}
                </button>

                <button
                  type="button"
                  onClick={handleResetTimer}
                  className="px-4 py-3 bg-slate-100 hover:bg-slate-200 text-slate-700 font-semibold text-xs rounded-xl transition-all flex items-center space-x-1.5"
                >
                  <RotateCcw className="w-4 h-4" />
                  <span>Reset</span>
                </button>

                <button
                  type="button"
                  disabled={saving}
                  onClick={handleCompleteSession}
                  className="px-6 py-3 bg-emerald-600 hover:bg-emerald-700 disabled:opacity-50 text-white font-bold text-xs rounded-xl shadow-xs transition-all flex items-center space-x-2 ml-auto"
                >
                  <CheckCircle2 className="w-4 h-4" />
                  <span>{saving ? 'Logging...' : 'Mark Completed'}</span>
                </button>
              </div>

              {successMsg && (
                <div className="p-3 bg-emerald-50 border border-emerald-200 rounded-xl text-xs text-emerald-800 text-center font-medium animate-fade-in">
                  ✓ {successMsg}
                </div>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
};
