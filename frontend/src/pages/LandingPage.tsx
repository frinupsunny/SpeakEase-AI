import React from 'react';
import heroLeft from '../assets/speakease-hero-left.png';
import heroRight from '../assets/speakease-hero-right.png';
import {
  Sparkles,
  ArrowRight,
  ShieldCheck,
  BrainCircuit,
  Target,
  LineChart,
  BookOpen,
  Activity
} from 'lucide-react';

interface LandingPageProps {
  onStartAssessment: () => void;
}

export const LandingPage: React.FC<LandingPageProps> = ({
  onStartAssessment
}) => {
  return (
    <div className="space-y-16 pb-16">
      {/* Hero Section with enlarged character illustrations flanking the central content */}
      <section className="relative overflow-hidden pt-16 pb-20 sm:pt-20 sm:pb-24 bg-gradient-to-b from-indigo-50/70 via-white to-slate-50 border-b border-slate-200/60 min-h-[580px] lg:min-h-[620px] flex items-center justify-center">
        
        {/* Left Side: Anxious Student Character (Enlarged ~1.8–2x, translucent lavender) */}
        <div 
          className="absolute -left-16 sm:-left-12 md:-left-6 lg:left-2 xl:left-8 top-1/2 -translate-y-1/2 w-[280px] sm:w-[360px] md:w-[440px] lg:w-[500px] xl:w-[560px] max-w-none pointer-events-none select-none opacity-[0.25] sm:opacity-[0.28] lg:opacity-[0.34] transition-all duration-500 z-0 mix-blend-multiply flex items-center justify-start"
          aria-hidden="true"
        >
          <img 
            src={heroLeft} 
            alt="Student experiencing public speaking anxiety" 
            className="w-full h-auto object-contain filter drop-shadow-xs" 
          />
        </div>

        {/* Right Side: Confident Speaker Character (Enlarged ~1.8–2x, translucent lavender) */}
        <div 
          className="absolute -right-16 sm:-right-12 md:-right-6 lg:right-2 xl:right-8 top-1/2 -translate-y-1/2 w-[260px] sm:w-[330px] md:w-[400px] lg:w-[460px] xl:w-[520px] max-w-none pointer-events-none select-none opacity-[0.25] sm:opacity-[0.28] lg:opacity-[0.34] transition-all duration-500 z-0 mix-blend-multiply flex items-center justify-end"
          aria-hidden="true"
        >
          <img 
            src={heroRight} 
            alt="Confident student speaking at podium" 
            className="w-full h-auto object-contain filter drop-shadow-xs" 
          />
        </div>

        {/* Central Content (Positioned cleanly between the two characters) */}
        <div className="relative z-10 max-w-3xl lg:max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center flex flex-col items-center">
          {/* Top Badge */}
          <div className="inline-flex items-center space-x-2 bg-brand-50 border border-brand-200/80 px-4 py-1.5 rounded-full text-brand-700 text-xs font-semibold shadow-xs mb-6">
            <Sparkles className="w-3.5 h-3.5 text-brand-600" />
            <span>Personalized Student Support &amp; AI Speaking Coach</span>
          </div>

          {/* Main Heading */}
          <h1 className="text-3xl sm:text-4xl md:text-5xl lg:text-6xl font-extrabold text-slate-900 tracking-tight leading-[1.15] max-w-3xl mx-auto mb-6">
            AI-Driven Identification of Root Causes of{' '}
            <span className="text-transparent bg-clip-text bg-gradient-to-r from-brand-600 via-indigo-600 to-indigo-800">
              Public Speaking Anxiety
            </span>{' '}
            among Students
          </h1>

          {/* Subtitle Description */}
          <p className="max-w-2xl mx-auto text-base sm:text-lg text-slate-600 leading-relaxed font-normal mb-8">
            An intelligent student assessment and personalized intervention platform designed to identify factors associated with public speaking anxiety and provide targeted, individualized support.
          </p>

          {/* Centered Single Primary Call-to-Action */}
          <div className="flex justify-center items-center w-full">
            <button
              type="button"
              onClick={onStartAssessment}
              className="group inline-flex items-center justify-center space-x-2.5 px-8 py-4 bg-gradient-to-r from-brand-600 via-indigo-600 to-indigo-700 hover:from-brand-700 hover:via-indigo-700 hover:to-indigo-800 text-white font-semibold text-base rounded-2xl shadow-elevated hover:shadow-glow hover:-translate-y-0.5 active:translate-y-0 active:scale-[0.99] transition-all duration-300 ease-out cursor-pointer focus:outline-none focus:ring-4 focus:ring-brand-500/20"
            >
              <span>Start Assessment</span>
              <ArrowRight className="w-5 h-5 transition-transform duration-300 ease-out group-hover:translate-x-1" />
            </button>
          </div>
        </div>
      </section>

      {/* 5 Core Feature Cards */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center space-y-2 mb-10">
          <h2 className="text-2xl font-bold text-slate-900">Key Scientific Modules</h2>
          <p className="text-sm text-slate-600 max-w-xl mx-auto">
            Combining rigorous statistical psychometrics with explainable machine learning.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          <div className="glass-card p-6 rounded-2xl border border-slate-200/80 hover:shadow-elevated transition-all duration-300">
            <div className="w-12 h-12 rounded-xl bg-brand-50 border border-brand-200 flex items-center justify-center text-brand-600 mb-4">
              <BookOpen className="w-6 h-6" />
            </div>
            <h3 className="font-bold text-slate-900 text-base mb-2">1. AI-Based Assessment</h3>
            <p className="text-xs text-slate-600 leading-relaxed">
              Standardized Likert psychometric scale measuring public speaking experiences and 8 distinct psychological, behavioral, and academic dimensions.
            </p>
          </div>

          <div className="glass-card p-6 rounded-2xl border border-slate-200/80 hover:shadow-elevated transition-all duration-300">
            <div className="w-12 h-12 rounded-xl bg-purple-50 border border-purple-200 flex items-center justify-center text-purple-600 mb-4">
              <BrainCircuit className="w-6 h-6" />
            </div>
            <h3 className="font-bold text-slate-900 text-base mb-2">2. Root Cause Identification</h3>
            <p className="text-xs text-slate-600 leading-relaxed">
              Differentiates between fear of evaluation, self-efficacy deficits, past negative experiences, lack of preparation, communication issues, and physiological arousal.
            </p>
          </div>

          <div className="glass-card p-6 rounded-2xl border border-slate-200/80 hover:shadow-elevated transition-all duration-300">
            <div className="w-12 h-12 rounded-xl bg-emerald-50 border border-emerald-200 flex items-center justify-center text-emerald-600 mb-4">
              <Target className="w-6 h-6" />
            </div>
            <h3 className="font-bold text-slate-900 text-base mb-2">3. Personalized Intervention</h3>
            <p className="text-xs text-slate-600 leading-relaxed">
              Dynamically synthesized 7-day speaking improvement plan targeting the student's highest-risk factors through gradual exposure and breathing routines.
            </p>
          </div>

          <div className="glass-card p-6 rounded-2xl border border-slate-200/80 hover:shadow-elevated transition-all duration-300">
            <div className="w-12 h-12 rounded-xl bg-blue-50 border border-blue-200 flex items-center justify-center text-blue-600 mb-4">
              <LineChart className="w-6 h-6" />
            </div>
            <h3 className="font-bold text-slate-900 text-base mb-2">4. Longitudinal Tracking</h3>
            <p className="text-xs text-slate-600 leading-relaxed">
              Compare baseline vs. follow-up anxiety scores over time using radar profiles and timeline charts to quantify self-reported progress.
            </p>
          </div>

          <div className="glass-card p-6 rounded-2xl border border-slate-200/80 hover:shadow-elevated transition-all duration-300">
            <div className="w-12 h-12 rounded-xl bg-amber-50 border border-amber-200 flex items-center justify-center text-amber-600 mb-4">
              <Activity className="w-6 h-6" />
            </div>
            <h3 className="font-bold text-slate-900 text-base mb-2">5. Personalized Insights</h3>
            <p className="text-xs text-slate-600 leading-relaxed">
              Evidence-based feedback, root-cause prioritization, speech pace and prosody analysis to build presentation mastery.
            </p>
          </div>

          <div className="glass-card p-6 rounded-2xl border border-slate-200/80 hover:shadow-elevated transition-all duration-300">
            <div className="w-12 h-12 rounded-xl bg-rose-50 border border-rose-200 flex items-center justify-center text-rose-600 mb-4">
              <ShieldCheck className="w-6 h-6" />
            </div>
            <h3 className="font-bold text-slate-900 text-base mb-2">6. Privacy &amp; Confidentiality</h3>
            <p className="text-xs text-slate-600 leading-relaxed">
              Strict student privacy safeguards, secure encrypted storage, and a supportive, non-judgmental environment.
            </p>
          </div>
        </div>
      </section>

      {/* How It Works - 6-Step Workflow */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 bg-slate-900 text-white rounded-3xl py-12 px-6 sm:px-12 shadow-elevated">
        <div className="text-center space-y-2 mb-12">
          <span className="text-brand-400 text-xs font-semibold uppercase tracking-wider">Methodology</span>
          <h2 className="text-2xl sm:text-3xl font-bold">How the Platform Works</h2>
          <p className="text-xs sm:text-sm text-slate-400 max-w-xl mx-auto">
            From comprehensive data collection to AI root-cause synthesis and measurable confidence gains.
          </p>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-6 gap-4">
          {[
            { step: '1', title: 'Assess', desc: 'Complete multi-factor questionnaire & self-reflection.' },
            { step: '2', title: 'Analyze', desc: 'Statistical scoring separates raw metrics from AI inference.' },
            { step: '3', title: 'Identify', desc: 'AI fusion isolates top 3 root-cause factors with explainable signals.' },
            { step: '4', title: 'Intervene', desc: 'Receive dynamic 7-day tailored speaking improvement schedule.' },
            { step: '5', title: 'Track', desc: 'Perform guided practice drills & measure physiological calming.' },
            { step: '6', title: 'Improve', desc: 'Take follow-up reassessment & observe verified score reduction.' },
          ].map((item, idx) => (
            <div key={idx} className="bg-slate-800/80 border border-slate-700/60 p-5 rounded-2xl flex flex-col justify-between space-y-3">
              <div>
                <span className="inline-block w-8 h-8 rounded-full bg-brand-500/20 text-brand-400 border border-brand-500/40 text-xs font-bold flex items-center justify-center mb-2">
                  {item.step}
                </span>
                <h4 className="font-bold text-white text-sm">{item.title}</h4>
              </div>
              <p className="text-[11px] text-slate-400 leading-relaxed">{item.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* Support & Privacy Notice Footer Card */}
      <section className="max-w-4xl mx-auto px-4 text-center">
        <div className="p-6 rounded-2xl bg-indigo-50/60 border border-indigo-100 text-xs text-slate-600 leading-relaxed space-y-2">
          <p className="font-semibold text-slate-800">Supportive Learning &amp; Privacy Notice</p>
          <p>
            This application is created to support students with speech practice, self-reflection, and personalized confidence-building routines. All responses and practice recordings are kept confidential.
          </p>
        </div>
      </section>
    </div>
  );
};
