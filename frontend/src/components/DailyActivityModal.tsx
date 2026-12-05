import React, { useState, useEffect, useRef } from 'react';
import { api } from '../services/api';
import {
  X,
  Sparkles,
  Clock,
  CheckCircle2,
  AlertCircle,
  Play,
  Square,
  Mic,
  Award,
  Zap,
  BookOpen,
  Star,
  Check
} from 'lucide-react';

interface DailyActivityModalProps {
  isOpen: boolean;
  onClose: () => void;
  day: any;
  interventionId: number;
  onActivityCompleted: (updatedDay: any, newCompletionPct: number, newStatus: string) => void;
}

export const DailyActivityModal: React.FC<DailyActivityModalProps> = ({
  isOpen,
  onClose,
  day,
  interventionId,
  onActivityCompleted
}) => {
  const isAlreadyCompleted = !!day?.completed;
  const savedData = day?.activity_data || {};

  // Activity interaction state
  const [hasStarted, setHasStarted] = useState(isAlreadyCompleted);
  const [submitting, setSubmitting] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  // Confidence Reflection state
  const [confidenceBefore, setConfidenceBefore] = useState<number>(
    savedData.confidence_before || 2
  );
  const [confidenceAfter, setConfidenceAfter] = useState<number>(
    savedData.confidence_after || 4
  );
  const [reflection, setReflection] = useState<string>(
    savedData.reflection || ''
  );

  // Determine Activity Type
  const getActivityType = () => {
    const task = (day?.task || '').toLowerCase();
    const target = (day?.target_factor || '').toLowerCase();

    if (day?.day_number === 7) return 'reassessment_bridge';
    if (day?.day_number === 6 || task.includes('review') || task.includes('audit')) return 'video_rubric';
    if (task.includes('breathing') || task.includes('vagal') || target.includes('physiological') || task.includes('somatic')) return 'breathing_chamber';
    if (task.includes('outline') || task.includes('chunking') || task.includes('prep') || task.includes('blueprint')) return 'outline_builder';
    if (task.includes('rubric') || task.includes('deconstruct') || task.includes('quiz') || task.includes('q&a')) return 'interactive_quiz';
    if (task.includes('reframing') || task.includes('discomfort') || task.includes('narrative') || task.includes('mind-blank')) return 'thought_worksheet';
    return 'speech_practice';
  };

  const activityType = getActivityType();

  // --- Sub-Activity States ---

  // 1. Breathing Chamber state
  const [breathingPhase, setBreathingPhase] = useState<'idle' | 'inhale' | 'hold' | 'exhale'>('idle');
  const [breathingSeconds, setBreathingSeconds] = useState(0);
  const [breathingCycle, setBreathingCycle] = useState(1);
  const breathingTimerRef = useRef<any>(null);

  // 2. Speech Practice state (Audio Recording)
  const [isRecording, setIsRecording] = useState(false);
  const [recordingSeconds, setRecordingSeconds] = useState(savedData.responses?.duration_seconds || 0);
  const [audioBlobUrl, setAudioBlobUrl] = useState<string | null>(null);
  const mediaRecorderRef = useRef<MediaRecorder | null>(null);
  const audioChunksRef = useRef<Blob[]>([]);
  const recordIntervalRef = useRef<any>(null);

  // 3. Thought Worksheet state
  const [worksheetInputs, setWorksheetInputs] = useState<Record<string, string>>(
    savedData.responses?.worksheet_inputs || {
      trigger: '',
      automaticThought: '',
      objectiveTruth: '',
      actionablePivot: ''
    }
  );

  // 4. Outline Builder state
  const [outlineInputs, setOutlineInputs] = useState<Record<string, string>>(
    savedData.responses?.outline_inputs || {
      hook: '',
      keyPoint1: '',
      keyPoint2: '',
      keyPoint3: '',
      takeaway: ''
    }
  );

  // 5. Interactive Quiz state
  const [quizSelection, setQuizSelection] = useState<number | null>(
    savedData.responses?.quiz_selection ?? null
  );

  // 6. Rubric Scores (5-star ratings)
  const [rubricScores, setRubricScores] = useState<Record<string, number>>(
    savedData.responses?.rubric_scores || {
      projection: 4,
      posture: 4,
      structure: 3,
      composure: 4,
      impact: 4
    }
  );
  const [strengthNotes, setStrengthNotes] = useState<string>(
    savedData.responses?.strength_notes || ''
  );

  // Cleanup timers on unmount
  useEffect(() => {
    return () => {
      if (breathingTimerRef.current) clearInterval(breathingTimerRef.current);
      if (recordIntervalRef.current) clearInterval(recordIntervalRef.current);
    };
  }, []);

  // --- Breathing Chamber Handlers ---
  const startBreathingSession = () => {
    setBreathingPhase('inhale');
    setBreathingSeconds(4);
    setBreathingCycle(1);

    if (breathingTimerRef.current) clearInterval(breathingTimerRef.current);

    let phase: 'inhale' | 'hold' | 'exhale' = 'inhale';
    let timeLeft = 4;
    let cycle = 1;

    breathingTimerRef.current = setInterval(() => {
      timeLeft -= 1;
      setBreathingSeconds(timeLeft);

      if (timeLeft <= 0) {
        if (phase === 'inhale') {
          phase = 'hold';
          timeLeft = 7;
          setBreathingPhase('hold');
          setBreathingSeconds(7);
        } else if (phase === 'hold') {
          phase = 'exhale';
          timeLeft = 8;
          setBreathingPhase('exhale');
          setBreathingSeconds(8);
        } else if (phase === 'exhale') {
          if (cycle >= 4) {
            clearInterval(breathingTimerRef.current);
            setBreathingPhase('idle');
            setBreathingSeconds(0);
            return;
          }
          cycle += 1;
          phase = 'inhale';
          timeLeft = 4;
          setBreathingCycle(cycle);
          setBreathingPhase('inhale');
          setBreathingSeconds(4);
        }
      }
    }, 1000);
  };

  const stopBreathingSession = () => {
    if (breathingTimerRef.current) clearInterval(breathingTimerRef.current);
    setBreathingPhase('idle');
    setBreathingSeconds(0);
  };

  // --- Speech Practice Handlers ---
  const startSpeechRecording = async () => {
    setErrorMsg(null);
    try {
      if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia) {
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        mediaRecorderRef.current = new MediaRecorder(stream);
        audioChunksRef.current = [];

        mediaRecorderRef.current.ondataavailable = (event) => {
          if (event.data.size > 0) audioChunksRef.current.push(event.data);
        };

        mediaRecorderRef.current.onstop = () => {
          const audioBlob = new Blob(audioChunksRef.current, { type: 'audio/webm' });
          const url = URL.createObjectURL(audioBlob);
          setAudioBlobUrl(url);
          // Stop stream tracks
          stream.getTracks().forEach((track) => track.stop());
        };

        mediaRecorderRef.current.start();
        setIsRecording(true);
        setRecordingSeconds(0);

        if (recordIntervalRef.current) clearInterval(recordIntervalRef.current);
        recordIntervalRef.current = setInterval(() => {
          setRecordingSeconds((prev: number) => prev + 1);
        }, 1000);
      } else {
        // Fallback simulation timer
        setIsRecording(true);
        setRecordingSeconds(0);
        if (recordIntervalRef.current) clearInterval(recordIntervalRef.current);
        recordIntervalRef.current = setInterval(() => {
          setRecordingSeconds((prev: number) => prev + 1);
        }, 1000);
      }
    } catch (err: any) {
      console.warn('Microphone access denied or unavailable; using practice rehearsal timer.', err);
      // Fallback rehearsal timer
      setIsRecording(true);
      setRecordingSeconds(0);
      if (recordIntervalRef.current) clearInterval(recordIntervalRef.current);
      recordIntervalRef.current = setInterval(() => {
        setRecordingSeconds((prev: number) => prev + 1);
      }, 1000);
    }
  };

  const stopSpeechRecording = () => {
    if (recordIntervalRef.current) clearInterval(recordIntervalRef.current);
    if (mediaRecorderRef.current && mediaRecorderRef.current.state !== 'inactive') {
      mediaRecorderRef.current.stop();
    }
    setIsRecording(false);
  };

  // --- Complete Activity Handler ---
  const handleCompleteActivity = async () => {
    setErrorMsg(null);
    if (!reflection.trim()) {
      setErrorMsg('Please write a brief takeaway note in the confidence reflection box before completing.');
      return;
    }

    setSubmitting(true);
    try {
      let responsesPayload: any = {};

      if (activityType === 'breathing_chamber') {
        responsesPayload = { completed_cycles: 4, method: '4-7-8 Parasympathetic Vagal Reset' };
      } else if (activityType === 'speech_practice') {
        responsesPayload = { duration_seconds: recordingSeconds, recorded: !!audioBlobUrl };
      } else if (activityType === 'thought_worksheet') {
        responsesPayload = { worksheet_inputs: worksheetInputs };
      } else if (activityType === 'outline_builder') {
        responsesPayload = { outline_inputs: outlineInputs };
      } else if (activityType === 'interactive_quiz') {
        responsesPayload = { quiz_selection: quizSelection };
      } else if (activityType === 'video_rubric') {
        responsesPayload = { rubric_scores: rubricScores, strength_notes: strengthNotes };
      }

      const res = await api.completeDailyActivity(interventionId, {
        day_number: day.day_number,
        activity_type: activityType,
        responses: responsesPayload,
        confidence_before: confidenceBefore,
        confidence_after: confidenceAfter,
        reflection: reflection.trim(),
        duration_seconds: (day.duration_minutes || 5) * 60
      });

      onActivityCompleted(res.day, res.completion_percentage, res.status);
      onClose();
    } catch (err: any) {
      setErrorMsg(err.message || 'Failed to complete activity. Please try again.');
    } finally {
      setSubmitting(false);
    }
  };

  if (!isOpen || !day) return null;

  return (
    <div className="fixed inset-0 z-50 overflow-y-auto bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-3 sm:p-4 animate-in fade-in duration-200">
      <div className="bg-white w-full max-w-2xl rounded-3xl shadow-2xl border border-slate-200/90 overflow-hidden my-6 max-h-[92vh] flex flex-col">
        
        {/* Modal Header */}
        <div className="bg-gradient-to-r from-brand-700 via-indigo-700 to-indigo-900 p-5 sm:p-6 text-white relative flex-shrink-0">
          <button
            onClick={onClose}
            className="absolute top-4 right-4 p-2 rounded-xl bg-white/10 hover:bg-white/20 text-white/80 hover:text-white transition-colors cursor-pointer"
            title="Close"
          >
            <X className="w-5 h-5" />
          </button>

          <div className="space-y-1.5 pr-8">
            <div className="flex flex-wrap items-center gap-2">
              <span className="text-[10px] font-bold uppercase tracking-wider bg-white/15 px-2.5 py-0.5 rounded-full border border-white/10">
                Day {day.day_number} Daily Activity
              </span>

              {day.is_reinforcement && (
                <span className="text-[10px] font-bold bg-amber-400 text-amber-950 px-2.5 py-0.5 rounded-full flex items-center space-x-1">
                  <Zap className="w-3 h-3 text-amber-900" />
                  <span>Targeted Reinforcement</span>
                </span>
              )}

              <span className="text-[10px] font-mono text-indigo-100 bg-white/10 px-2 py-0.5 rounded-full flex items-center space-x-1">
                <Clock className="w-3 h-3 text-indigo-200" />
                <span>{day.duration_minutes || 5} mins</span>
              </span>
            </div>

            <h2 className="text-xl sm:text-2xl font-bold tracking-tight">
              {day.task}
            </h2>
            <p className="text-xs text-indigo-100 leading-relaxed font-normal">
              {day.description}
            </p>
          </div>
        </div>

        {/* Modal Body: Scrollable Content */}
        <div className="p-5 sm:p-6 overflow-y-auto space-y-6 flex-1 text-slate-800 text-xs">

          {/* Error Banner */}
          {errorMsg && (
            <div className="p-3.5 rounded-xl bg-rose-50 border border-rose-200 text-rose-700 text-xs flex items-center space-x-2">
              <AlertCircle className="w-4 h-4 flex-shrink-0" />
              <span>{errorMsg}</span>
            </div>
          )}

          {/* Already Completed Status Banner */}
          {isAlreadyCompleted && (
            <div className="p-4 rounded-2xl bg-emerald-50 border border-emerald-200 flex items-center justify-between text-emerald-900">
              <div className="flex items-center space-x-2.5">
                <CheckCircle2 className="w-5 h-5 text-emerald-600 flex-shrink-0" />
                <div>
                  <p className="font-bold text-xs">Activity Completed &amp; Verified</p>
                  <p className="text-[11px] text-emerald-700">
                    Completed on {day.completed_at || 'Recently'}. You can review your saved responses below or practice again.
                  </p>
                </div>
              </div>
              <span className="text-[11px] font-bold bg-white text-emerald-700 px-3 py-1 rounded-xl border border-emerald-200 shadow-2xs">
                Verified
              </span>
            </div>
          )}

          {/* Step-by-Step Exercise Instructions */}
          <div className="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
            <span className="font-bold text-xs text-slate-900 flex items-center space-x-1.5">
              <BookOpen className="w-4 h-4 text-brand-600" />
              <span>Exercise Guidelines &amp; Steps</span>
            </span>
            <div className="space-y-1.5 text-slate-600 pl-1">
              <p><strong>Step 1:</strong> Find a quiet, distraction-free environment and take a slow diaphragmatic breath.</p>
              <p><strong>Step 2:</strong> Click <em>Start Activity</em> below to activate your guided task and interactive tools.</p>
              <p><strong>Step 3:</strong> Complete the prompt, log your confidence shift, and click <em>Complete Activity</em> to register your progress.</p>
            </div>
          </div>

          {/* --- INTERACTIVE TASK WORKSPACE --- */}
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <span className="font-bold text-slate-900 text-xs uppercase tracking-wider flex items-center space-x-1.5">
                <Sparkles className="w-3.5 h-3.5 text-brand-600" />
                <span>Interactive Practice Workspace</span>
              </span>
              <span className="text-[10px] text-brand-700 bg-brand-50 px-2 py-0.5 rounded-full font-semibold">
                {activityType.replace('_', ' ').toUpperCase()}
              </span>
            </div>

            {/* TYPE 1: Breathing Chamber */}
            {activityType === 'breathing_chamber' && (
              <div className="p-6 rounded-3xl bg-gradient-to-b from-indigo-50/70 to-slate-50 border border-indigo-200 text-center space-y-5">
                <div className="space-y-1">
                  <h4 className="font-bold text-sm text-slate-900">4-7-8 Parasympathetic Vagal Reset Chamber</h4>
                  <p className="text-[11px] text-slate-600">
                    Cycle through 4 paced rounds: Inhale 4s through nose, hold calmly 7s, exhale slowly 8s through pursed lips.
                  </p>
                </div>

                {/* Animated Breathing Orb */}
                <div className="relative w-40 h-40 mx-auto flex items-center justify-center">
                  <div
                    className={`w-32 h-32 rounded-full border-4 flex items-center justify-center transition-all duration-1000 shadow-lg ${
                      breathingPhase === 'inhale'
                        ? 'scale-125 bg-indigo-500/20 border-indigo-500 text-indigo-900 shadow-indigo-300'
                        : breathingPhase === 'hold'
                        ? 'scale-125 bg-purple-500/25 border-purple-500 text-purple-900 shadow-purple-300'
                        : breathingPhase === 'exhale'
                        ? 'scale-90 bg-emerald-500/20 border-emerald-500 text-emerald-900 shadow-emerald-200'
                        : 'scale-100 bg-white border-slate-300 text-slate-700'
                    }`}
                  >
                    <div className="text-center">
                      <span className="text-xs uppercase font-bold block tracking-wider">
                        {breathingPhase === 'idle' ? 'Ready' : breathingPhase}
                      </span>
                      {breathingPhase !== 'idle' && (
                        <span className="text-2xl font-black">{breathingSeconds}s</span>
                      )}
                    </div>
                  </div>
                </div>

                <div className="flex items-center justify-center space-x-3">
                  <span className="text-xs font-semibold text-slate-600">Round {breathingCycle} of 4</span>
                </div>

                <div className="flex items-center justify-center gap-3">
                  {breathingPhase === 'idle' ? (
                    <button
                      type="button"
                      onClick={startBreathingSession}
                      className="px-5 py-2.5 bg-brand-600 hover:bg-brand-700 text-white font-bold text-xs rounded-xl shadow-xs transition-all flex items-center space-x-1.5 cursor-pointer"
                    >
                      <Play className="w-3.5 h-3.5" />
                      <span>Start 4-7-8 Guided Breathing</span>
                    </button>
                  ) : (
                    <button
                      type="button"
                      onClick={stopBreathingSession}
                      className="px-4 py-2 bg-slate-200 hover:bg-slate-300 text-slate-800 font-semibold text-xs rounded-xl transition-all flex items-center space-x-1.5 cursor-pointer"
                    >
                      <Square className="w-3.5 h-3.5" />
                      <span>Reset Breathing</span>
                    </button>
                  )}
                </div>
              </div>
            )}

            {/* TYPE 2: Speech Practice / Audio Recorder */}
            {activityType === 'speech_practice' && (
              <div className="p-6 rounded-3xl bg-slate-50 border border-slate-200 space-y-4">
                <div className="text-center space-y-1">
                  <h4 className="font-bold text-sm text-slate-900">Audio Rehearsal &amp; Pacing Recorder</h4>
                  <p className="text-[11px] text-slate-600">
                    Deliver your talk aloud. Use the microphone recorder below to record and play back your pacing.
                  </p>
                </div>

                {/* Recorder Box */}
                <div className="p-4 bg-white rounded-2xl border border-slate-200 flex flex-col items-center justify-center space-y-3">
                  <div className="flex items-center space-x-2">
                    <span className={`w-3 h-3 rounded-full ${isRecording ? 'bg-rose-500 animate-ping' : 'bg-slate-300'}`}></span>
                    <span className="text-sm font-mono font-bold text-slate-800">
                      {Math.floor(recordingSeconds / 60)}:{(recordingSeconds % 60).toString().padStart(2, '0')}
                    </span>
                    <span className="text-xs text-slate-400">/ {day.duration_minutes || 2}:00 target</span>
                  </div>

                  <div className="flex items-center gap-3">
                    {!isRecording ? (
                      <button
                        type="button"
                        onClick={startSpeechRecording}
                        className="px-5 py-2.5 bg-rose-600 hover:bg-rose-700 text-white font-bold text-xs rounded-xl shadow-xs transition-all flex items-center space-x-2 cursor-pointer"
                      >
                        <Mic className="w-4 h-4" />
                        <span>{recordingSeconds > 0 ? 'Record Again' : 'Start Speech Recording'}</span>
                      </button>
                    ) : (
                      <button
                        type="button"
                        onClick={stopSpeechRecording}
                        className="px-5 py-2.5 bg-slate-900 hover:bg-black text-white font-bold text-xs rounded-xl shadow-xs transition-all flex items-center space-x-2 cursor-pointer"
                      >
                        <Square className="w-4 h-4" />
                        <span>Stop &amp; Review Audio</span>
                      </button>
                    )}
                  </div>

                  {audioBlobUrl && (
                    <div className="w-full pt-2">
                      <span className="text-[11px] font-semibold text-slate-700 block mb-1">Recorded Speech Playback:</span>
                      <audio controls src={audioBlobUrl} className="w-full h-9 rounded-lg" />
                    </div>
                  )}
                </div>
              </div>
            )}

            {/* TYPE 3: Thought Restructuring Worksheet */}
            {activityType === 'thought_worksheet' && (
              <div className="p-5 rounded-3xl bg-slate-50 border border-slate-200 space-y-3.5">
                <div className="space-y-1">
                  <h4 className="font-bold text-sm text-slate-900">Cognitive Narrative &amp; Reframing Worksheet</h4>
                  <p className="text-[11px] text-slate-600">
                    Identify the specific automatic thought that triggers anxiety and reconstruct an evidence-based truth.
                  </p>
                </div>

                <div className="space-y-3 bg-white p-4 rounded-2xl border border-slate-200">
                  <div>
                    <label className="font-semibold text-slate-800 block mb-1">
                      1. Automatic Anxious Assumption ("What is my mind predicting will go wrong?"):
                    </label>
                    <input
                      type="text"
                      value={worksheetInputs.automaticThought}
                      onChange={(e) => setWorksheetInputs({ ...worksheetInputs, automaticThought: e.target.value })}
                      placeholder="e.g. Everyone will notice my vocal tremor and conclude I don't know the material."
                      className="w-full px-3 py-2 text-xs rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20"
                    />
                  </div>

                  <div>
                    <label className="font-semibold text-slate-800 block mb-1">
                      2. Objective Reality Check ("What evidence contradicts this catastrophizing?"):
                    </label>
                    <input
                      type="text"
                      value={worksheetInputs.objectiveTruth}
                      onChange={(e) => setWorksheetInputs({ ...worksheetInputs, objectiveTruth: e.target.value })}
                      placeholder="e.g. Listeners focus on my ideas, not minor adrenaline fluctuations; I have prepared thoroughly."
                      className="w-full px-3 py-2 text-xs rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20"
                    />
                  </div>

                  <div>
                    <label className="font-semibold text-slate-800 block mb-1">
                      3. Empowering Verbal Pivot ("My constructive truth for today's presentation"):
                    </label>
                    <input
                      type="text"
                      value={worksheetInputs.actionablePivot}
                      onChange={(e) => setWorksheetInputs({ ...worksheetInputs, actionablePivot: e.target.value })}
                      placeholder="e.g. I am here to share valuable knowledge; minor pauses only add poise and weight."
                      className="w-full px-3 py-2 text-xs rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20"
                    />
                  </div>
                </div>
              </div>
            )}

            {/* TYPE 4: Outline Builder / PREP Speech Structuring */}
            {activityType === 'outline_builder' && (
              <div className="p-5 rounded-3xl bg-slate-50 border border-slate-200 space-y-3.5">
                <div className="space-y-1">
                  <h4 className="font-bold text-sm text-slate-900">3-Point Narrative &amp; PREP Speech Architect</h4>
                  <p className="text-[11px] text-slate-600">
                    Structure your thoughts using modular anchors so you converse naturally without memorizing scripts.
                  </p>
                </div>

                <div className="space-y-2.5 bg-white p-4 rounded-2xl border border-slate-200">
                  <div>
                    <label className="font-semibold text-slate-800 block mb-1">
                      Hook / Point (First 15 seconds):
                    </label>
                    <input
                      type="text"
                      value={outlineInputs.hook}
                      onChange={(e) => setOutlineInputs({ ...outlineInputs, hook: e.target.value })}
                      placeholder="e.g. A question, surprising statistic, or compelling problem statement..."
                      className="w-full px-3 py-2 text-xs rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20"
                    />
                  </div>

                  <div className="grid grid-cols-1 sm:grid-cols-3 gap-2">
                    <div>
                      <label className="font-medium text-slate-700 block mb-1">Key Insight 1:</label>
                      <input
                        type="text"
                        value={outlineInputs.keyPoint1}
                        onChange={(e) => setOutlineInputs({ ...outlineInputs, keyPoint1: e.target.value })}
                        placeholder="Core thesis..."
                        className="w-full px-2.5 py-1.5 text-xs rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20"
                      />
                    </div>
                    <div>
                      <label className="font-medium text-slate-700 block mb-1">Key Insight 2 (Example):</label>
                      <input
                        type="text"
                        value={outlineInputs.keyPoint2}
                        onChange={(e) => setOutlineInputs({ ...outlineInputs, keyPoint2: e.target.value })}
                        placeholder="Concrete data/case..."
                        className="w-full px-2.5 py-1.5 text-xs rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20"
                      />
                    </div>
                    <div>
                      <label className="font-medium text-slate-700 block mb-1">Key Insight 3 (Value):</label>
                      <input
                        type="text"
                        value={outlineInputs.keyPoint3}
                        onChange={(e) => setOutlineInputs({ ...outlineInputs, keyPoint3: e.target.value })}
                        placeholder="Audience impact..."
                        className="w-full px-2.5 py-1.5 text-xs rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20"
                      />
                    </div>
                  </div>

                  <div>
                    <label className="font-semibold text-slate-800 block mb-1">
                      Actionable Takeaway / Clincher:
                    </label>
                    <input
                      type="text"
                      value={outlineInputs.takeaway}
                      onChange={(e) => setOutlineInputs({ ...outlineInputs, takeaway: e.target.value })}
                      placeholder="e.g. By applying X, we achieve Y; thank you for your attention."
                      className="w-full px-3 py-2 text-xs rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20"
                    />
                  </div>
                </div>
              </div>
            )}

            {/* TYPE 5: Interactive Quiz / Situational Challenge */}
            {activityType === 'interactive_quiz' && (
              <div className="p-5 rounded-3xl bg-slate-50 border border-slate-200 space-y-3.5">
                <div className="space-y-1">
                  <h4 className="font-bold text-sm text-slate-900">Situational Public Speaking Drill</h4>
                  <p className="text-[11px] text-slate-600">
                    Select the optimal cognitive and physiological response to manage this common high-pressure scenario:
                  </p>
                </div>

                <div className="bg-white p-4 rounded-2xl border border-slate-200 space-y-3">
                  <p className="font-semibold text-slate-900 text-xs">
                    Scenario: You step up to speak, and you notice an audience member or professor with a neutral, unsmiling expression looking intently at you. What is the most adaptive response?
                  </p>

                  <div className="space-y-2">
                    {[
                      { id: 0, text: "A. Assume they disapprove of your topic and rush through your slides quickly." },
                      { id: 1, text: "B. Realize that neutral facial expressions reflect cognitive concentration, take a diaphragmatic breath, and continue with steady pacing." },
                      { id: 2, text: "C. Avoid making eye contact with that side of the room entirely." }
                    ].map((opt) => (
                      <button
                        key={opt.id}
                        type="button"
                        onClick={() => setQuizSelection(opt.id)}
                        className={`w-full text-left p-3 rounded-xl border transition-all text-xs font-medium cursor-pointer ${
                          quizSelection === opt.id
                            ? opt.id === 1
                              ? 'bg-emerald-50 border-emerald-300 text-emerald-950 font-bold'
                              : 'bg-rose-50 border-rose-300 text-rose-950 font-bold'
                            : 'bg-slate-50/60 border-slate-200 text-slate-700 hover:bg-slate-100'
                        }`}
                      >
                        {opt.text}
                      </button>
                    ))}
                  </div>

                  {quizSelection !== null && (
                    <div className={`p-3 rounded-xl text-[11px] leading-relaxed ${
                      quizSelection === 1 ? 'bg-emerald-50 text-emerald-900 border border-emerald-200' : 'bg-amber-50 text-amber-900 border border-amber-200'
                    }`}>
                      <strong>Pedagogical Insight:</strong> {quizSelection === 1
                        ? "Correct! In communication psychology, audiences exhibit neutral 'listening faces' when processing complex content. Decoupling their expression from your self-worth preserves autonomic composure."
                        : "Notice how that choice amplifies anticipatory anxiety! The evidence-based reaction is option B: interpret neutral faces as active concentration."}
                    </div>
                  )}
                </div>
              </div>
            )}

            {/* TYPE 6: Video/Audio Review Rubric */}
            {activityType === 'video_rubric' && (
              <div className="p-5 rounded-3xl bg-slate-50 border border-slate-200 space-y-3.5">
                <div className="space-y-1">
                  <h4 className="font-bold text-sm text-slate-900">Objective Performance Audit Rubric</h4>
                  <p className="text-[11px] text-slate-600">
                    Score your rehearsal on the 5 validated communication dimensions (1 to 5 stars):
                  </p>
                </div>

                <div className="bg-white p-4 rounded-2xl border border-slate-200 space-y-3">
                  {[
                    { key: 'projection', label: 'Vocal Projection & Clear Articulation' },
                    { key: 'posture', label: 'Physical Posture & Open Nonverbal Stance' },
                    { key: 'structure', label: 'Logical Transitions & Point Clarity' },
                    { key: 'composure', label: 'Autonomic Composure & Calm Pauses' },
                    { key: 'impact', label: 'Clear Audience Takeaway & Value' }
                  ].map((dim) => (
                    <div key={dim.key} className="flex items-center justify-between py-1 border-b border-slate-100 last:border-none">
                      <span className="font-medium text-slate-700 text-xs">{dim.label}</span>
                      <div className="flex items-center space-x-1">
                        {[1, 2, 3, 4, 5].map((star) => (
                          <button
                            key={star}
                            type="button"
                            onClick={() => setRubricScores({ ...rubricScores, [dim.key]: star })}
                            className="p-1 text-amber-400 hover:scale-110 transition-transform cursor-pointer"
                          >
                            <Star
                              className={`w-4 h-4 ${
                                (rubricScores[dim.key] || 0) >= star
                                  ? 'fill-amber-400 text-amber-400'
                                  : 'text-slate-300'
                              }`}
                            />
                          </button>
                        ))}
                      </div>
                    </div>
                  ))}

                  <div className="pt-2">
                    <label className="font-semibold text-slate-800 block mb-1">
                      Top 2 Strengths Observed in Today's Rehearsal:
                    </label>
                    <input
                      type="text"
                      value={strengthNotes}
                      onChange={(e) => setStrengthNotes(e.target.value)}
                      placeholder="e.g. Confident downward pitch inflection on slide 3; zero filler words during transition."
                      className="w-full px-3 py-2 text-xs rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20"
                    />
                  </div>
                </div>
              </div>
            )}

            {/* TYPE 7: Reassessment Bridge */}
            {activityType === 'reassessment_bridge' && (
              <div className="p-6 rounded-3xl bg-gradient-to-r from-brand-50 to-indigo-50 border border-brand-200 text-center space-y-4">
                <Award className="w-10 h-10 text-brand-600 mx-auto" />
                <div className="space-y-1">
                  <h4 className="font-bold text-base text-slate-900">Milestone Reassessment Bridge</h4>
                  <p className="text-xs text-slate-600 max-w-md mx-auto">
                    You have arrived at Day 7! Retake your follow-up assessment to compare against your baseline radar chart and unlock your next adaptive cycle.
                  </p>
                </div>
              </div>
            )}
          </div>

          {/* Short Confidence Reflection (On Every Activity) */}
          <div className="p-4 rounded-2xl bg-indigo-50/50 border border-indigo-100 space-y-3.5">
            <span className="font-bold text-indigo-950 text-xs flex items-center space-x-1.5">
              <Award className="w-4 h-4 text-brand-600" />
              <span>Personal Confidence Reflection</span>
            </span>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div className="bg-white p-3 rounded-xl border border-indigo-100/80 space-y-1.5">
                <div className="flex items-center justify-between">
                  <span className="text-slate-700 font-medium text-[11px]">Confidence Before Exercise:</span>
                  <span className="font-bold text-brand-700">{confidenceBefore} / 5</span>
                </div>
                <input
                  type="range"
                  min="1"
                  max="5"
                  value={confidenceBefore}
                  onChange={(e) => setConfidenceBefore(parseInt(e.target.value))}
                  className="w-full accent-brand-600 cursor-pointer"
                />
              </div>

              <div className="bg-white p-3 rounded-xl border border-indigo-100/80 space-y-1.5">
                <div className="flex items-center justify-between">
                  <span className="text-slate-700 font-medium text-[11px]">Confidence After Exercise:</span>
                  <span className="font-bold text-emerald-700">{confidenceAfter} / 5</span>
                </div>
                <input
                  type="range"
                  min="1"
                  max="5"
                  value={confidenceAfter}
                  onChange={(e) => setConfidenceAfter(parseInt(e.target.value))}
                  className="w-full accent-emerald-600 cursor-pointer"
                />
              </div>
            </div>

            <div>
              <label className="font-semibold text-slate-800 block mb-1">
                Key takeaway or observation from today's practice:
              </label>
              <textarea
                rows={2}
                value={reflection}
                onChange={(e) => setReflection(e.target.value)}
                placeholder="Write 1-2 sentences about how this exercise felt and what you noticed about your confidence..."
                className="w-full px-3 py-2 text-xs rounded-xl border border-slate-200 bg-white focus:outline-none focus:ring-2 focus:ring-brand-500/20"
              />
            </div>
          </div>
        </div>

        {/* Modal Footer Controls */}
        <div className="p-4 sm:p-5 bg-slate-50 border-t border-slate-200 flex items-center justify-between flex-shrink-0">
          <button
            type="button"
            onClick={onClose}
            className="px-4 py-2.5 text-xs font-semibold text-slate-600 hover:text-slate-900 cursor-pointer"
          >
            Back to Schedule
          </button>

          <div className="flex items-center space-x-2">
            {!hasStarted && (
              <button
                type="button"
                onClick={() => setHasStarted(true)}
                className="px-5 py-2.5 bg-slate-800 hover:bg-slate-900 text-white font-bold text-xs rounded-xl shadow-xs transition-all flex items-center space-x-1.5 cursor-pointer"
              >
                <Play className="w-3.5 h-3.5" />
                <span>Start Activity</span>
              </button>
            )}

            <button
              type="button"
              disabled={submitting}
              onClick={handleCompleteActivity}
              className="px-6 py-2.5 bg-emerald-600 hover:bg-emerald-700 disabled:opacity-50 text-white font-bold text-xs rounded-xl shadow-xs transition-all flex items-center space-x-1.5 cursor-pointer"
            >
              <Check className="w-4 h-4" />
              <span>{submitting ? 'Saving Activity...' : isAlreadyCompleted ? 'Update Activity' : 'Complete Activity'}</span>
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};
