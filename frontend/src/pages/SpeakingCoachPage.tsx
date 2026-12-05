import React, { useState } from 'react';
import ReactMarkdown from 'react-markdown';
import { api } from '../services/api';
import {
  BotMessageSquare,
  Send,
  Sparkles,
  AlertCircle,
  User,
  ArrowRight,
  ShieldCheck,
  CheckCircle2
} from 'lucide-react';

interface SpeakingCoachPageProps {
  setActiveTab: (tab: string) => void;
}

interface Message {
  id: string;
  sender: 'user' | 'coach';
  text: string;
  factor?: string;
  activities?: string[];
  disclaimer?: string;
}

export const SpeakingCoachPage: React.FC<SpeakingCoachPageProps> = ({ setActiveTab }) => {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: '1',
      sender: 'coach',
      text: "Hello! I am your AI Speaking Coach. I am calibrated to provide practical communication strategies tailored to your identified public speaking factors (such as Fear of Negative Evaluation, Self-Confidence, or Physiological tension). What challenge can I help you tackle today?",
      disclaimer: "This AI coach provides educational guidance and practical speaking tips. It is not a substitute for professional mental-health care."
    }
  ]);
  const [inputMessage, setInputMessage] = useState('');
  const [loading, setLoading] = useState(false);

  const suggestedQuestions = [
    "How can I reduce my fear before an upcoming seminar?",
    "My hands shake and heart races right before speaking. What helps?",
    "How do I prevent my mind from going blank during slides?",
    "How can I stop worrying about whether the audience is judging me?",
    "What is a structured daily routine to build speaking confidence?"
  ];

  const handleSendMessage = async (textToSend?: string) => {
    const q = textToSend || inputMessage;
    if (!q.trim() || loading) return;

    const userMsg: Message = {
      id: Date.now().toString(),
      sender: 'user',
      text: q
    };

    setMessages((prev) => [...prev, userMsg]);
    setInputMessage('');
    setLoading(true);

    try {
      const historyPayload = messages.map((m) => ({
        sender: m.sender,
        text: m.text
      }));

      const res = await api.askCoach(q, historyPayload);
      const coachMsg: Message = {
        id: (Date.now() + 1).toString(),
        sender: 'coach',
        text: res.reply,
        factor: res.relevant_factor,
        activities: res.suggested_activities,
        disclaimer: res.disclaimer
      };
      setMessages((prev) => [...prev, coachMsg]);
    } catch (e: any) {
      const errorMsg: Message = {
        id: (Date.now() + 1).toString(),
        sender: 'coach',
        text: "AI service is currently responding with rule-based fallback guidance: Practice deep 4-7-8 breathing and review your 3 core bullet points prior to presenting."
      };
      setMessages((prev) => [...prev, errorMsg]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-6">
      {/* Header */}
      <div className="bg-white p-6 rounded-3xl border border-slate-200/80 shadow-xs flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div className="flex items-center space-x-3.5">
          <div className="w-12 h-12 rounded-2xl bg-indigo-600 text-white flex items-center justify-center flex-shrink-0 shadow-md">
            <BotMessageSquare className="w-6 h-6" />
          </div>
          <div>
            <div className="flex items-center space-x-2">
              <h1 className="text-xl font-bold text-slate-900">AI Speaking Coach</h1>
              <span className="text-[10px] font-semibold bg-indigo-50 text-indigo-700 px-2 py-0.5 rounded-full border border-indigo-200">
                Personalized
              </span>
            </div>
            <p className="text-xs text-slate-600">
              Guidance customized to your primary root causes and presentation context.
            </p>
          </div>
        </div>

        <div className="bg-slate-50 px-3 py-1.5 rounded-xl border border-slate-200/80 text-[11px] text-slate-600 flex items-center space-x-1.5">
          <ShieldCheck className="w-3.5 h-3.5 text-brand-600" />
          <span>Non-clinical coaching</span>
        </div>
      </div>

      {/* Chat Messages Log */}
      <div className="bg-white rounded-3xl border border-slate-200 shadow-elevated p-4 sm:p-6 min-h-[420px] flex flex-col justify-between space-y-4">
        <div className="space-y-4 overflow-y-auto max-h-[500px] pr-2">
          {messages.map((m) => (
            <div
              key={m.id}
              className={`flex items-start space-x-3 ${
                m.sender === 'user' ? 'flex-row-reverse space-x-reverse' : ''
              }`}
            >
              <div
                className={`w-8 h-8 rounded-full flex items-center justify-center flex-shrink-0 text-xs font-bold ${
                  m.sender === 'user'
                    ? 'bg-brand-600 text-white'
                    : 'bg-indigo-100 text-indigo-800 border border-indigo-200'
                }`}
              >
                {m.sender === 'user' ? <User className="w-4 h-4" /> : <BotMessageSquare className="w-4 h-4" />}
              </div>

              <div
                className={`p-4 rounded-2xl max-w-xl text-xs sm:text-sm leading-relaxed space-y-2 ${
                  m.sender === 'user'
                    ? 'bg-brand-600 text-white rounded-tr-none'
                    : 'bg-slate-50 border border-slate-200/90 text-slate-800 rounded-tl-none'
                }`}
              >
                {m.factor && (
                  <span className="inline-block text-[10px] font-bold text-brand-700 bg-brand-50 px-2 py-0.5 rounded border border-brand-200 mb-1">
                    Factor Context: {m.factor}
                  </span>
                )}

                <div className={`prose-sm max-w-none font-normal leading-relaxed ${
                  m.sender === 'user' ? 'text-white' : 'text-slate-800'
                }`}>
                  <ReactMarkdown
                    components={{
                      h1: ({ ...props }) => <h3 className={`text-base font-bold mt-2 mb-1 ${m.sender === 'user' ? 'text-white' : 'text-slate-900'}`} {...props} />,
                      h2: ({ ...props }) => <h3 className={`text-sm font-bold mt-2 mb-1 ${m.sender === 'user' ? 'text-white' : 'text-slate-900'}`} {...props} />,
                      h3: ({ ...props }) => <h4 className={`text-sm font-bold mt-2 mb-1 ${m.sender === 'user' ? 'text-white' : 'text-indigo-950'}`} {...props} />,
                      h4: ({ ...props }) => <h5 className={`text-xs font-bold uppercase tracking-wider mt-2.5 mb-1 ${m.sender === 'user' ? 'text-indigo-200' : 'text-indigo-700'}`} {...props} />,
                      p: ({ ...props }) => <p className="mb-2 last:mb-0" {...props} />,
                      ul: ({ ...props }) => <ul className="list-disc pl-4 mb-2 space-y-1" {...props} />,
                      ol: ({ ...props }) => <ol className="list-decimal pl-4 mb-2 space-y-1" {...props} />,
                      li: ({ ...props }) => <li className="pl-0.5" {...props} />,
                      strong: ({ ...props }) => <strong className={`font-semibold ${m.sender === 'user' ? 'text-white' : 'text-slate-900'}`} {...props} />,
                      blockquote: ({ ...props }) => (
                        <blockquote className={`border-l-2 ${m.sender === 'user' ? 'border-indigo-300 bg-indigo-700/50 text-white' : 'border-indigo-400 bg-indigo-50/50 text-slate-700'} rounded-r-lg px-3 py-1.5 my-2 italic text-xs`} {...props} />
                      ),
                      code: ({ ...props }) => (
                        <code className="bg-indigo-50 text-indigo-800 px-1 py-0.5 rounded text-[11px] font-mono border border-indigo-100" {...props} />
                      )
                    }}
                  >
                    {m.text}
                  </ReactMarkdown>
                </div>

                {m.activities && m.activities.length > 0 && (
                  <div className="pt-2 border-t border-slate-200/60 text-xs">
                    <span className="text-[11px] font-semibold text-slate-600 block mb-1">
                      Recommended Practice Drills:
                    </span>
                    <div className="flex flex-wrap gap-1.5">
                      {m.activities.map((act, idx) => (
                        <button
                          key={idx}
                          onClick={() => setActiveTab('practice')}
                          className="bg-white hover:bg-slate-50 text-indigo-700 border border-indigo-200 text-[11px] font-medium px-2 py-1 rounded-lg shadow-2xs"
                        >
                          → {act}
                        </button>
                      ))}
                    </div>
                  </div>
                )}

                {m.disclaimer && (
                  <p className="text-[10px] text-slate-600 italic pt-1 border-t border-slate-200/60">
                    {m.disclaimer}
                  </p>
                )}
              </div>
            </div>
          ))}

          {loading && (
            <div className="flex items-center space-x-2 text-xs text-slate-600 bg-slate-50 p-3 rounded-2xl w-fit">
              <Sparkles className="w-4 h-4 text-brand-600 animate-spin" />
              <span>Formulating personalized strategy based on your factors...</span>
            </div>
          )}
        </div>

        {/* Suggested Prompt Chips */}
        <div className="pt-2">
          <p className="text-[11px] font-semibold text-slate-600 uppercase tracking-wider mb-2">
            Suggested Questions:
          </p>
          <div className="flex flex-wrap gap-2">
            {suggestedQuestions.map((q, idx) => (
              <button
                key={idx}
                type="button"
                onClick={() => handleSendMessage(q)}
                className="text-xs text-slate-700 bg-slate-100 hover:bg-brand-50 hover:text-brand-700 border border-slate-200/80 px-3 py-1.5 rounded-xl transition-colors text-left"
              >
                {q}
              </button>
            ))}
          </div>
        </div>

        {/* Message Input Box */}
        <div className="pt-2 border-t border-slate-100">
          <form
            onSubmit={(e) => {
              e.preventDefault();
              handleSendMessage();
            }}
            className="flex items-center space-x-2"
          >
            <input
              type="text"
              value={inputMessage}
              onChange={(e) => setInputMessage(e.target.value)}
              placeholder="Ask for advice on presentations, nervous symptoms, or slide preparation..."
              className="flex-1 px-4 py-3 text-xs sm:text-sm rounded-2xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20 focus:border-brand-500"
            />
            <button
              type="submit"
              disabled={loading || !inputMessage.trim()}
              className="p-3 bg-brand-600 hover:bg-brand-700 disabled:opacity-50 text-white rounded-2xl shadow-sm transition-all"
            >
              <Send className="w-4 h-4" />
            </button>
          </form>
        </div>
      </div>
    </div>
  );
};
