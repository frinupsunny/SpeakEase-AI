import React, { useState, useEffect, useRef } from 'react';
import { api } from '../services/api';
import {
  ShieldCheck,
  CheckCircle2,
  ArrowRight,
  ArrowLeft,
  Sparkles,
  Mic,
  MicOff,
  AlertCircle,
  Activity
} from 'lucide-react';

interface AssessmentPageProps {
  currentUser: any;
  onAssessmentCompleted: (result: any) => void;
  setActiveTab: (tab: string) => void;
  previousTab?: string;
}

export const AssessmentPage: React.FC<AssessmentPageProps> = ({
  currentUser,
  onAssessmentCompleted,
  setActiveTab,
  previousTab
}) => {
  // Step 0: Consent Gate, Step 1: Exp, Step 2: RootCauses 1-3, Step 3: RootCauses 4-6, Step 4: RootCauses 7-8, Step 5: Text Reflection, Step 6: Voice Analysis
  const [currentStep, setCurrentStep] = useState(0);
  const [consentAgreed, setConsentAgreed] = useState(false);
  const [questions, setQuestions] = useState<any[]>([]);
  // All questions start unanswered (empty map, no preselected 3)
  const [responses, setResponses] = useState<Record<number, number>>({});
  
  // Multimodal inputs
  const [selfReflection, setSelfReflection] = useState('');
  const [nlpThemes, setNlpThemes] = useState<any[]>([]);
  const [analyzingNlp, setAnalyzingNlp] = useState(false);
  
  // Audio state
  const [isRecording, setIsRecording] = useState(false);
  const [audioRecorded, setAudioRecorded] = useState(false);
  const [recordingSeconds, setRecordingSeconds] = useState(0);
  const [speechResult, setSpeechResult] = useState<any>(null);
  
  // Auto-save & persistence status
  const [saveStatus, setSaveStatus] = useState<'idle' | 'saving' | 'saved'>('idle');
  const saveTimeoutRef = useRef<any>(null);
  const [resumeNotice, setResumeNotice] = useState<string | null>(null);
  
  const [loading, setLoading] = useState(false);
  const [validationError, setValidationError] = useState<{ message: string; firstMissingStep: number } | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadQuestionsAndDraft();
  }, []);

  // Timer for speech recording simulation
  useEffect(() => {
    let interval: any = null;
    if (isRecording) {
      interval = setInterval(() => {
        setRecordingSeconds((prev) => {
          if (prev >= 65) {
            setIsRecording(false);
            setAudioRecorded(true);
            triggerSpeechAnalysis(65);
            return 65;
          }
          return prev + 1;
        });
      }, 1000);
    } else {
      clearInterval(interval);
    }
    return () => clearInterval(interval);
  }, [isRecording]);

  const loadQuestionsAndDraft = async () => {
    setLoading(true);
    setError(null);
    try {
      const [qList, draft] = await Promise.all([
        api.getQuestions(),
        api.getAssessmentDraft().catch(() => ({ has_draft: false }))
      ]);
      setQuestions(qList);

      // Restore previously saved draft answers if available
      if (draft && draft.has_draft && draft.responses) {
        const restored: Record<number, number> = {};
        Object.entries(draft.responses).forEach(([k, v]) => {
          restored[parseInt(k)] = Number(v);
        });
        setResponses(restored);

        if (draft.self_reflection) {
          setSelfReflection(draft.self_reflection);
        }
        if (draft.consent_agreed) {
          setConsentAgreed(true);
        }
        if (draft.current_step && draft.current_step > 0) {
          setCurrentStep(draft.current_step);
        }

        const count = Object.keys(restored).length;
        if (count > 0) {
          setResumeNotice(
            `Welcome back! We restored ${count} of your previously saved answer${count > 1 ? 's' : ''}. Resuming from Step ${draft.current_step || 1}.`
          );
          setSaveStatus('saved');
        }
      } else {
        // Start completely empty with no default answers
        setResponses({});
      }
    } catch (e: any) {
      setError('Could not load questionnaire. Ensure backend is running.');
    } finally {
      setLoading(false);
    }
  };

  // Automatic progress saver
  const autoSave = async (
    step: number,
    resp: Record<number, number>,
    reflection: string,
    agreed: boolean
  ) => {
    setSaveStatus('saving');
    try {
      await api.saveAssessmentDraft({
        current_step: step,
        responses: resp,
        self_reflection: reflection,
        consent_agreed: agreed
      });
      setSaveStatus('saved');
    } catch (e) {
      setSaveStatus('idle');
    }
  };

  // Save every answer automatically as selected
  const handleLikertSelect = (questionId: number, value: number) => {
    const updated = {
      ...responses,
      [questionId]: value
    };
    setResponses(updated);
    if (validationError) {
      setValidationError(null);
    }
    // Immediately persist to database
    autoSave(currentStep, updated, selfReflection, consentAgreed);
  };

  const handleNextStep = () => {
    const next = Math.min(6, currentStep + 1);
    setCurrentStep(next);
    autoSave(next, responses, selfReflection, consentAgreed);
  };

  const handlePrevStep = () => {
    const prev = Math.max(1, currentStep - 1);
    setCurrentStep(prev);
    autoSave(prev, responses, selfReflection, consentAgreed);
  };

  // Auto-save text reflection with debouncing
  const handleReflectionChange = (e: React.ChangeEvent<HTMLTextAreaElement>) => {
    const val = e.target.value;
    setSelfReflection(val);
    
    if (saveTimeoutRef.current) {
      clearTimeout(saveTimeoutRef.current);
    }
    saveTimeoutRef.current = setTimeout(() => {
      autoSave(currentStep, responses, val, consentAgreed);
    }, 700);

    if (val.length > 15) {
      setAnalyzingNlp(true);
      api.analyzeText(val).then((themes) => {
        setNlpThemes(themes);
      }).catch(() => {}).finally(() => {
        setAnalyzingNlp(false);
      });
    } else {
      setNlpThemes([]);
    }
  };

  const handleToggleRecording = () => {
    if (!isRecording) {
      setIsRecording(true);
      setAudioRecorded(false);
      setRecordingSeconds(0);
    } else {
      setIsRecording(false);
      setAudioRecorded(true);
      triggerSpeechAnalysis(recordingSeconds || 45);
    }
  };

  const triggerSpeechAnalysis = async (duration: number) => {
    try {
      const res = await api.analyzeSpeech(duration);
      setSpeechResult(res);
    } catch (e) {
      // fallback
    }
  };

  // Questions grouping for steps
  const step1Questions = questions.filter((q) => q.section === 'experience');
  const step2Questions = questions.filter((q) => 
    ['Fear of Negative Evaluation', 'Low Self-Confidence', 'Previous Negative Experience'].includes(q.factor)
  );
  const step3Questions = questions.filter((q) => 
    ['Lack of Preparation', 'Communication Skills', 'Physiological Symptoms'].includes(q.factor)
  );
  const step4Questions = questions.filter((q) => 
    ['Social Pressure', 'Academic Pressure'].includes(q.factor)
  );

  const handleSubmit = async () => {
    // Validation: Enforce that all required questions are answered before final submission
    const unanswered = questions.filter((q) => responses[q.id] === undefined || responses[q.id] === null);
    
    if (unanswered.length > 0) {
      let firstMissingStep = 1;
      if (step1Questions.some((q) => responses[q.id] === undefined || responses[q.id] === null)) {
        firstMissingStep = 1;
      } else if (step2Questions.some((q) => responses[q.id] === undefined || responses[q.id] === null)) {
        firstMissingStep = 2;
      } else if (step3Questions.some((q) => responses[q.id] === undefined || responses[q.id] === null)) {
        firstMissingStep = 3;
      } else if (step4Questions.some((q) => responses[q.id] === undefined || responses[q.id] === null)) {
        firstMissingStep = 4;
      }

      setValidationError({
        message: `Please complete all questions before submitting your assessment. You have ${unanswered.length} unanswered question${unanswered.length > 1 ? 's' : ''}.`,
        firstMissingStep
      });
      return;
    }

    setValidationError(null);
    setSubmitting(true);
    setError(null);
    try {
      const formattedResponses = Object.entries(responses).map(([qid, val]) => ({
        question_id: parseInt(qid),
        response_value: val
      }));

      const payload = {
        assessment_type: 'initial',
        responses: formattedResponses,
        self_reflection: selfReflection || 'I frequently worry about everyone evaluating me and fear freezing up during presentations.',
        speech_data: audioRecorded ? { duration: recordingSeconds || 65, filename: 'student_speech.wav' } : null
      };

      const result = await api.submitAssessment(payload);
      onAssessmentCompleted(result);
      setActiveTab('result');
    } catch (err: any) {
      setError(err.message || 'Submission failed. Please check inputs.');
    } finally {
      setSubmitting(false);
    }
  };

  // Render Step 0: Consent Gate
  if (currentStep === 0) {
    return (
      <div className="max-w-3xl mx-auto px-4 py-8">
        <div className="bg-white rounded-3xl p-8 border border-slate-200/80 shadow-elevated space-y-6">
          <div className="flex items-center space-x-3 pb-4 border-b border-slate-100">
            <div className="w-12 h-12 rounded-2xl bg-brand-50 border border-brand-200 flex items-center justify-center text-brand-600 flex-shrink-0">
              <ShieldCheck className="w-6 h-6" />
            </div>
            <div>
              <h2 className="text-xl font-bold text-slate-900">Assessment Agreement &amp; Privacy</h2>
              <p className="text-xs text-slate-600">Confidentiality and Personalized Coaching Guidelines</p>
            </div>
          </div>

          <div className="bg-indigo-50/50 p-4 rounded-2xl border border-indigo-100/80 text-xs text-slate-700 space-y-3 leading-relaxed">
            <p>
              <strong>Program:</strong> SpeakEase AI — Public Speaking Anxiety Identification &amp; Personalized Coaching
            </p>
            <p>
              <strong>Purpose:</strong> You are taking an evidence-based self-evaluation investigating the contributors to public speaking apprehension to build your personalized 7-day practice schedule and coach recommendations.
            </p>
            <p>
              <strong>Privacy &amp; Security:</strong> Your answers and practice drills are confidential and associated with your student ID (<span className="font-mono font-semibold text-brand-700">{currentUser?.participant_id || 'PSA-2026-XXXX'}</span>). Your data is private and never shared with course instructors.
            </p>
            <p>
              <strong>Coaching Scope:</strong> This application calculates educational confidence metrics and speech prosody insights. It does not provide medical or psychiatric diagnoses.
            </p>
          </div>

          <div className="flex items-center space-x-3 p-4 bg-slate-50 rounded-2xl border border-slate-200">
            <input
              type="checkbox"
              id="consentAgreement"
              checked={consentAgreed}
              onChange={(e) => setConsentAgreed(e.target.checked)}
              className="w-5 h-5 rounded text-brand-600 focus:ring-brand-500 cursor-pointer"
            />
            <label htmlFor="consentAgreement" className="text-xs text-slate-800 font-medium cursor-pointer">
              I understand the assessment guidelines and agree to proceed with my personalized evaluation.
            </label>
          </div>

          <div className="flex items-center justify-between pt-2">
            <button
              type="button"
              onClick={() => {
                const destination = previousTab || sessionStorage.getItem('speakease_previous_tab');
                if (destination === 'landing' || (!currentUser && destination !== 'dashboard')) {
                  setActiveTab('landing');
                } else {
                  setActiveTab(destination || 'dashboard');
                }
              }}
              className="px-4 py-2.5 text-xs font-semibold text-slate-600 hover:text-slate-900 cursor-pointer"
            >
              Cancel &amp; Return
            </button>
            <button
              type="button"
              disabled={!consentAgreed}
              onClick={() => {
                setCurrentStep(1);
                autoSave(1, responses, selfReflection, true);
              }}
              className="px-6 py-2.5 bg-brand-600 hover:bg-brand-700 disabled:opacity-50 text-white font-semibold text-xs rounded-xl shadow-sm transition-all flex items-center space-x-2 cursor-pointer"
            >
              <span>I Agree &amp; Continue</span>
              <ArrowRight className="w-4 h-4" />
            </button>
          </div>
        </div>
      </div>
    );
  }

  const renderLikertGroup = (qList: any[], groupTitle: string, groupSubtitle: string) => {
    return (
      <div className="space-y-6">
        <div>
          <h3 className="text-base font-bold text-slate-900">{groupTitle}</h3>
          <p className="text-xs text-slate-600">{groupSubtitle}</p>
        </div>

        {/* Legend */}
        <div className="hidden sm:grid grid-cols-5 gap-2 text-center text-[10px] font-semibold text-slate-600 bg-slate-50 py-2 px-3 rounded-xl border border-slate-200">
          <span>1: Strongly Disagree</span>
          <span>2: Disagree</span>
          <span>3: Neutral</span>
          <span>4: Agree</span>
          <span>5: Strongly Agree</span>
        </div>

        <div className="space-y-4">
          {qList.map((q) => {
            // No default answer: value is undefined until student manually selects
            const currentVal = responses[q.id];
            const isAnswered = currentVal !== undefined && currentVal !== null;

            return (
              <div 
                key={q.id} 
                className={`p-4 rounded-2xl bg-white border transition-all space-y-3 ${
                  isAnswered 
                    ? 'border-slate-200/90 shadow-2xs' 
                    : 'border-amber-200/60 bg-amber-50/10'
                }`}
              >
                <div className="flex items-start justify-between gap-3">
                  <div>
                    <span className="text-[10px] font-mono font-semibold text-brand-600 bg-brand-50 px-2 py-0.5 rounded mr-2">
                      {q.factor}
                    </span>
                    <p className="text-xs sm:text-sm font-medium text-slate-900 mt-1">
                      {q.question_text}
                    </p>
                  </div>

                  {/* Status Badge: Shows current selection or Unanswered */}
                  {isAnswered ? (
                    <span className="text-xs font-bold text-brand-700 bg-brand-50 border border-brand-200 px-2.5 py-0.5 rounded-full flex-shrink-0">
                      {currentVal} / 5
                    </span>
                  ) : (
                    <span className="text-[11px] font-medium text-amber-700 bg-amber-50 border border-amber-200 px-2.5 py-0.5 rounded-full flex-shrink-0">
                      Unanswered
                    </span>
                  )}
                </div>

                {/* 5-point Likert buttons without default selection */}
                <div className="grid grid-cols-5 gap-2">
                  {[1, 2, 3, 4, 5].map((val) => {
                    const isSelected = currentVal === val;
                    return (
                      <button
                        key={val}
                        type="button"
                        onClick={() => handleLikertSelect(q.id, val)}
                        className={`py-2 px-1 text-xs font-semibold rounded-xl border transition-all cursor-pointer ${
                          isSelected
                            ? 'bg-brand-600 border-brand-600 text-white shadow-xs scale-102 font-bold ring-2 ring-brand-500/20'
                            : 'bg-slate-50 border-slate-200 text-slate-700 hover:bg-slate-100 hover:border-slate-300'
                        }`}
                      >
                        {val}
                      </button>
                    );
                  })}
                </div>
              </div>
            );
          })}
        </div>
      </div>
    );
  };

  const answeredCount = Object.keys(responses).length;
  const totalQuestions = questions.length;
  const isAllAnswered = totalQuestions > 0 && answeredCount >= totalQuestions;

  return (
    <div className="max-w-4xl mx-auto px-4 py-8 space-y-6">
      
      {/* Resume Notification Banner */}
      {resumeNotice && (
        <div className="p-3.5 bg-indigo-50 border border-indigo-200 rounded-2xl text-xs sm:text-sm text-indigo-900 flex items-center justify-between shadow-2xs">
          <div className="flex items-center space-x-2.5">
            <Sparkles className="w-4 h-4 text-brand-600 flex-shrink-0" />
            <span className="leading-snug">{resumeNotice}</span>
          </div>
          <button
            type="button"
            onClick={() => setResumeNotice(null)}
            className="text-xs font-semibold text-indigo-600 hover:text-indigo-800 ml-3 cursor-pointer flex-shrink-0"
          >
            Dismiss
          </button>
        </div>
      )}

      {/* Validation Error Banner */}
      {validationError && (
        <div className="p-4 bg-rose-50 border border-rose-200 rounded-2xl text-xs text-rose-800 flex items-start justify-between gap-3 shadow-2xs">
          <div className="flex items-start space-x-2.5">
            <AlertCircle className="w-4 h-4 text-rose-600 flex-shrink-0 mt-0.5" />
            <div>
              <span className="font-bold block mb-0.5">Assessment Questions Incomplete</span>
              <span className="leading-relaxed">{validationError.message}</span>
            </div>
          </div>
          <button
            type="button"
            onClick={() => {
              setCurrentStep(validationError.firstMissingStep);
              setValidationError(null);
            }}
            className="px-3.5 py-1.5 bg-rose-600 hover:bg-rose-700 text-white font-semibold text-xs rounded-xl shadow-2xs flex-shrink-0 cursor-pointer transition-colors"
          >
            Go to Step {validationError.firstMissingStep}
          </button>
        </div>
      )}

      {/* General Error Banner */}
      {error && (
        <div className="p-4 bg-rose-50 border border-rose-200 rounded-2xl text-xs text-rose-700 flex items-start space-x-2">
          <AlertCircle className="w-4 h-4 text-rose-600 flex-shrink-0 mt-0.5" />
          <span>{error}</span>
        </div>
      )}

      {/* Progress Bar & Header Controls */}
      <div className="bg-white p-5 rounded-3xl border border-slate-200/80 shadow-xs flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <div className="flex items-center space-x-2">
            <span className="text-xs font-bold text-brand-600 uppercase tracking-wider">
              Step {currentStep} of 6
            </span>
            <span className="text-slate-300">•</span>
            <span className="text-xs text-slate-600 font-medium">
              {currentStep === 1 && 'Speaking Experience'}
              {currentStep === 2 && 'Evaluation & Self-Confidence Factors'}
              {currentStep === 3 && 'Preparation, Communication & Physical Factors'}
              {currentStep === 4 && 'Social & Academic Stakes'}
              {currentStep === 5 && 'AI Text Narrative Analysis'}
              {currentStep === 6 && 'Optional AI Voice Analysis'}
            </span>
          </div>
          <div className="w-48 sm:w-64 bg-slate-100 rounded-full h-2 mt-2 overflow-hidden">
            <div
              className="bg-brand-600 h-2 rounded-full transition-all duration-300"
              style={{ width: `${(currentStep / 6) * 100}%` }}
            ></div>
          </div>
        </div>

        {/* Status Indicator & Live Counter */}
        <div className="flex items-center space-x-3">
          
          {/* Subtle Auto-Save Status Indicator */}
          {saveStatus === 'saving' && (
            <div className="flex items-center space-x-1.5 px-2.5 py-1 bg-slate-50 border border-slate-200/80 rounded-full text-slate-600 animate-pulse">
              <svg className="animate-spin w-3 h-3 text-brand-600" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
              </svg>
              <span className="text-[11px] font-medium text-slate-600">Saving...</span>
            </div>
          )}

          {saveStatus === 'saved' && (
            <div className="flex items-center space-x-1.5 px-2.5 py-1 bg-emerald-50 border border-emerald-200/80 rounded-full text-emerald-800 transition-all">
              <CheckCircle2 className="w-3 h-3 text-emerald-600 flex-shrink-0" />
              <span className="text-[11px] font-medium text-emerald-800">Progress saved</span>
            </div>
          )}

          <div className="text-right">
            <span className="text-xs text-slate-700 font-mono font-semibold block">
              {answeredCount} / {totalQuestions} Answered
            </span>
            {isAllAnswered ? (
              <span className="text-[10px] font-semibold text-emerald-600 flex items-center justify-end space-x-1">
                <CheckCircle2 className="w-3 h-3" />
                <span>All questions completed</span>
              </span>
            ) : (
              <span className="text-[10px] text-slate-400">
                {totalQuestions - answeredCount} remaining
              </span>
            )}
          </div>
        </div>
      </div>

      {/* Steps Content Card */}
      <div className="bg-white p-6 sm:p-8 rounded-3xl border border-slate-200/80 shadow-elevated">
        {currentStep === 1 && renderLikertGroup(
          step1Questions,
          'Section A: Public Speaking Experience & Avoidance',
          'Evaluate your baseline speaking frequency, physical comfort, and anticipatory anxiety.'
        )}

        {currentStep === 2 && renderLikertGroup(
          step2Questions,
          'Section B (Part 1): Psychological & Past Experience Factors',
          'Assessing Fear of Negative Evaluation, Self-Confidence levels, and Past Distressing Encounters.'
        )}

        {currentStep === 3 && renderLikertGroup(
          step3Questions,
          'Section B (Part 2): Behavioral, Communication & Physiological Factors',
          'Assessing Slide Preparation, Voice/Eye Contact difficulty, and Physical Adrenaline/Somatic Symptoms.'
        )}

        {currentStep === 4 && renderLikertGroup(
          step4Questions,
          'Section B (Part 3): Social Context & Academic Performance Stakes',
          'Assessing Peer Scrutiny and Worries regarding Course Grades and Academic Standing.'
        )}

        {/* Step 5: Self-Reflection Text */}
        {currentStep === 5 && (
          <div className="space-y-6">
            <div>
              <div className="inline-flex items-center space-x-2 text-brand-600 bg-brand-50 px-2.5 py-1 rounded-full text-xs font-semibold mb-2">
                <Sparkles className="w-3.5 h-3.5" />
                <span>Module 6 — Natural Language Processing</span>
              </div>
              <h3 className="text-lg font-bold text-slate-900">
                Self-Reflection: What is the biggest difficulty you experience when speaking publicly?
              </h3>
              <p className="text-xs text-slate-600">
                In your own words, describe what feels most intimidating or distressing. The AI will extract underlying emotional themes to enhance factor personalization.
              </p>
            </div>

            <textarea
              rows={4}
              value={selfReflection}
              onChange={handleReflectionChange}
              placeholder="e.g. I am mainly afraid that everyone in my class will laugh or think I am stupid if I forget what I prepared and freeze up..."
              className="w-full p-4 text-xs sm:text-sm rounded-2xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20 focus:border-brand-500 leading-relaxed"
            />

            {/* AI Real-time Thematic Extraction Badge Preview */}
            <div className="bg-slate-50 p-4 rounded-2xl border border-slate-200 space-y-2">
              <div className="flex items-center justify-between">
                <span className="text-xs font-semibold text-slate-700 flex items-center space-x-1.5">
                  <Sparkles className="w-4 h-4 text-brand-600" />
                  <span>Real-Time AI Thematic Analysis Preview</span>
                </span>
                {analyzingNlp && <span className="text-[11px] text-slate-600 animate-pulse">Extracting themes...</span>}
              </div>

              {nlpThemes.length > 0 ? (
                <div className="flex flex-wrap gap-2 pt-1">
                  {nlpThemes.map((th, i) => (
                    <div key={i} className="inline-flex items-center space-x-1.5 bg-white border border-brand-200 px-3 py-1.5 rounded-xl shadow-2xs text-xs">
                      <span className="font-semibold text-brand-800">{th.factor}</span>
                      <span className="bg-brand-50 text-brand-600 px-1.5 py-0.5 rounded text-[10px] font-mono">
                        {Math.round(th.confidence * 100)}% Match
                      </span>
                    </div>
                  ))}
                </div>
              ) : (
                <p className="text-xs text-slate-600 italic">
                  Type your reflection above to trigger real-time AI thematic factor identification.
                </p>
              )}
            </div>
          </div>
        )}

        {/* Step 6: Speech Analysis Simulation */}
        {currentStep === 6 && (
          <div className="space-y-6">
            <div>
              <div className="inline-flex items-center space-x-2 text-indigo-600 bg-indigo-50 px-2.5 py-1 rounded-full text-xs font-semibold mb-2">
                <Activity className="w-3.5 h-3.5" />
                <span>Module 5 — AI Speech Prosody Analysis (Optional)</span>
              </div>
              <h3 className="text-lg font-bold text-slate-900">
                Optional Voice &amp; Cadence Analysis
              </h3>
              <p className="text-xs text-slate-600">
                Speak for 60–90 seconds about your academic project, hobby, or yourself. The system analyzes speech rate, pause frequency, and filler words.
              </p>
            </div>

            {/* Recording Controls */}
            <div className="p-6 rounded-3xl bg-slate-900 text-white flex flex-col items-center justify-center space-y-4 shadow-elevated">
              <div className={`w-20 h-20 rounded-full flex items-center justify-center text-white transition-all duration-300 ${
                isRecording ? 'bg-rose-600 animate-pulse ring-8 ring-rose-600/30' : 'bg-brand-600 hover:bg-brand-500 cursor-pointer'
              }`}
              onClick={handleToggleRecording}
              >
                {isRecording ? <MicOff className="w-8 h-8" /> : <Mic className="w-8 h-8" />}
              </div>

              <div className="text-center">
                <p className="text-sm font-semibold">
                  {isRecording ? 'Recording Speech...' : audioRecorded ? 'Speech Audio Captured' : 'Click Mic to Start Speaking'}
                </p>
                <p className="text-xs text-slate-400 font-mono mt-1">
                  Duration: {recordingSeconds}s / 90s
                </p>
              </div>

              {/* Simulated Audio Waveform */}
              {isRecording && (
                <div className="flex items-center space-x-1 h-8 pt-2">
                  {[40, 75, 90, 50, 30, 85, 95, 60, 45, 80, 65, 30, 90, 40].map((h, i) => (
                    <div
                      key={i}
                      className="w-1 bg-brand-400 rounded-full transition-all duration-150 animate-pulse"
                      style={{ height: `${(h * Math.random()) + 15}%` }}
                    ></div>
                  ))}
                </div>
              )}
            </div>

            {/* Speech Analysis Results */}
            {speechResult && (
              <div className="bg-slate-50 p-4 rounded-2xl border border-slate-200 space-y-3">
                <div className="flex items-center justify-between">
                  <span className="text-xs font-bold text-slate-800">Acoustic Prosody Features</span>
                  <span className="text-[10px] font-mono bg-white px-2 py-0.5 rounded border border-slate-200">
                    Confidence: {Math.round(speechResult.confidence_score * 100)}%
                  </span>
                </div>

                <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 text-center">
                  <div className="bg-white p-2.5 rounded-xl border border-slate-100">
                    <span className="text-xs text-slate-600">Pace</span>
                    <p className="text-sm font-bold text-slate-800">{speechResult.speech_rate_wpm} wpm</p>
                  </div>
                  <div className="bg-white p-2.5 rounded-xl border border-slate-100">
                    <span className="text-xs text-slate-600">Pauses</span>
                    <p className="text-sm font-bold text-slate-800">{speechResult.pause_count}</p>
                  </div>
                  <div className="bg-white p-2.5 rounded-xl border border-slate-100">
                    <span className="text-xs text-slate-600">Filler Words</span>
                    <p className="text-sm font-bold text-slate-800">{speechResult.filler_word_count}</p>
                  </div>
                  <div className="bg-white p-2.5 rounded-xl border border-slate-100">
                    <span className="text-xs text-slate-600">Hesitation</span>
                    <p className="text-sm font-bold text-slate-800">{speechResult.hesitation_index}</p>
                  </div>
                </div>

                <div className="text-[11px] text-slate-600 bg-white p-3 rounded-xl border border-slate-100 space-y-1">
                  {speechResult.observations.map((obs: string, idx: number) => (
                    <p key={idx}>• {obs}</p>
                  ))}
                </div>
              </div>
            )}

            <p className="text-[11px] text-slate-600 italic text-center">
              Speech analysis is optional. Ensure all questions are answered, then submit to synthesize your root causes.
            </p>
          </div>
        )}

        {/* Step Navigation Controls */}
        <div className="flex items-center justify-between pt-8 border-t border-slate-100">
          
          {/* Previous Step Button */}
          <button
            type="button"
            onClick={handlePrevStep}
            disabled={currentStep === 1}
            className="px-4 py-2.5 text-xs font-semibold text-slate-600 hover:text-slate-900 disabled:opacity-30 flex items-center justify-center space-x-1 cursor-pointer"
          >
            <ArrowLeft className="w-4 h-4" />
            <span>Previous</span>
          </button>

          {/* Next / Submit Button */}
          <div>
            {currentStep < 6 ? (
              <button
                type="button"
                onClick={handleNextStep}
                className="px-6 py-2.5 bg-brand-600 hover:bg-brand-700 text-white font-semibold text-xs rounded-xl shadow-xs transition-all flex items-center space-x-2 cursor-pointer"
              >
                <span>Next Step</span>
                <ArrowRight className="w-4 h-4" />
              </button>
            ) : (
              <button
                type="button"
                disabled={submitting}
                onClick={handleSubmit}
                className="px-7 py-3 bg-gradient-to-r from-brand-600 to-indigo-600 hover:from-brand-700 hover:to-indigo-700 text-white font-bold text-xs rounded-xl shadow-elevated transition-all flex items-center space-x-2 disabled:opacity-70 cursor-pointer"
              >
                {submitting ? (
                  <>
                    <Sparkles className="w-4 h-4 animate-spin" />
                    <span>Synthesizing AI Root Causes...</span>
                  </>
                ) : (
                  <>
                    <Sparkles className="w-4 h-4" />
                    <span>Submit Assessment &amp; Run AI Analysis</span>
                  </>
                )}
              </button>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
