import React, { useEffect, useState } from 'react';
import { api } from '../services/api';
import {
  User,
  ShieldCheck,
  Save,
  Sparkles,
  AlertCircle
} from 'lucide-react';

interface ProfilePageProps {
  currentUser: any;
}

export const ProfilePage: React.FC<ProfilePageProps> = ({ currentUser }) => {
  const [profile, setProfile] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [success, setSuccess] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadProfile();
  }, []);

  const loadProfile = async () => {
    setLoading(true);
    try {
      const res = await api.getProfile();
      setProfile(res);
    } catch (e: any) {
      setError(e.message || 'Error loading profile.');
    } finally {
      setLoading(false);
    }
  };

  const handleSave = async (e: React.FormEvent) => {
    e.preventDefault();
    setSaving(true);
    setError(null);
    setSuccess(false);
    try {
      const updated = await api.updateProfile(profile);
      setProfile(updated);
      setSuccess(true);
      setTimeout(() => setSuccess(false), 3000);
    } catch (e: any) {
      setError(e.message || 'Failed to update profile.');
    } finally {
      setSaving(false);
    }
  };

  if (loading) {
    return (
      <div className="max-w-2xl mx-auto px-4 py-16 text-center space-y-4">
        <Sparkles className="w-8 h-8 text-brand-600 animate-spin mx-auto" />
        <h2 className="text-base font-bold text-slate-900">Loading Student Profile...</h2>
      </div>
    );
  }

  return (
    <div className="max-w-2xl mx-auto px-4 sm:px-6 py-8 space-y-6">
      {/* Header */}
      <div>
        <div className="inline-flex items-center space-x-2 text-brand-600 bg-brand-50 px-3 py-1 rounded-full text-xs font-semibold mb-2">
          <User className="w-3.5 h-3.5" />
          <span>Personal Profile</span>
        </div>
        <h1 className="text-2xl font-bold text-slate-900 tracking-tight">
          Student Profile &amp; Background
        </h1>
        <p className="text-xs text-slate-600">
          Academic details and speaking history used by the AI coach to personalize your plan.
        </p>
      </div>

      <div className="bg-white rounded-3xl p-6 sm:p-8 border border-slate-200/80 shadow-elevated space-y-6">
        {/* Participant ID Badge */}
        <div className="bg-slate-50 p-4 rounded-2xl border border-slate-200/80 flex items-center justify-between">
          <div>
            <span className="text-xs text-slate-600 font-semibold block">Student ID</span>
            <span className="text-base font-mono font-bold text-brand-700">{currentUser?.participant_id}</span>
          </div>
          <div className="flex items-center space-x-1.5 bg-emerald-50 text-emerald-800 text-[11px] font-semibold px-2.5 py-1 rounded-full border border-emerald-200">
            <ShieldCheck className="w-3.5 h-3.5 text-emerald-600" />
            <span>Active Student</span>
          </div>
        </div>

        {error && (
          <div className="p-3 bg-rose-50 border border-rose-200 rounded-xl text-xs text-rose-700 flex items-center space-x-2">
            <AlertCircle className="w-4 h-4 text-rose-600 flex-shrink-0" />
            <span>{error}</span>
          </div>
        )}

        {success && (
          <div className="p-3 bg-emerald-50 border border-emerald-200 rounded-xl text-xs text-emerald-800 text-center font-medium animate-fade-in">
            ✓ Profile updated successfully!
          </div>
        )}

        <form onSubmit={handleSave} className="space-y-4">
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Course / Discipline</label>
              <input
                type="text"
                value={profile?.course || ''}
                onChange={(e) => setProfile({ ...profile, course: e.target.value })}
                className="w-full px-3 py-2 text-xs rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20 focus:border-brand-500"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Year of Study</label>
              <select
                value={profile?.year_of_study || 'Year 3'}
                onChange={(e) => setProfile({ ...profile, year_of_study: e.target.value })}
                className="w-full px-3 py-2 text-xs rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20 focus:border-brand-500 bg-white"
              >
                <option value="Year 1">Year 1</option>
                <option value="Year 2">Year 2</option>
                <option value="Year 3">Year 3</option>
                <option value="Year 4">Year 4</option>
                <option value="Postgraduate">Postgraduate</option>
              </select>
            </div>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Age Bracket</label>
              <select
                value={profile?.age_group || '18-22'}
                onChange={(e) => setProfile({ ...profile, age_group: e.target.value })}
                className="w-full px-3 py-2 text-xs rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20 focus:border-brand-500 bg-white"
              >
                <option value="18-20">18-20</option>
                <option value="21-23">21-23</option>
                <option value="24-26">24-26</option>
                <option value="27+">27+</option>
              </select>
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Gender</label>
              <select
                value={profile?.gender || 'Prefer not to say'}
                onChange={(e) => setProfile({ ...profile, gender: e.target.value })}
                className="w-full px-3 py-2 text-xs rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20 focus:border-brand-500 bg-white"
              >
                <option value="Female">Female</option>
                <option value="Male">Male</option>
                <option value="Non-binary">Non-binary</option>
                <option value="Prefer not to say">Prefer not to say</option>
              </select>
            </div>
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1">Educational Institution</label>
            <input
              type="text"
              value={profile?.institution || ''}
              onChange={(e) => setProfile({ ...profile, institution: e.target.value })}
              className="w-full px-3 py-2 text-xs rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20 focus:border-brand-500"
            />
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Presentation Frequency</label>
              <select
                value={profile?.presentation_frequency || '1-2 times per semester'}
                onChange={(e) => setProfile({ ...profile, presentation_frequency: e.target.value })}
                className="w-full px-3 py-2 text-xs rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20 focus:border-brand-500 bg-white"
              >
                <option value="Never">Never</option>
                <option value="1-2 times per semester">1-2 times per semester</option>
                <option value="3-5 times per semester">3-5 times per semester</option>
                <option value="Monthly">Monthly</option>
                <option value="Weekly">Weekly</option>
              </select>
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-700 mb-1">Prior Experience Level</label>
              <select
                value={profile?.previous_experience || 'Low'}
                onChange={(e) => setProfile({ ...profile, previous_experience: e.target.value })}
                className="w-full px-3 py-2 text-xs rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-brand-500/20 focus:border-brand-500 bg-white"
              >
                <option value="Minimal">Minimal (Avoids talks)</option>
                <option value="Low">Low (Few school presentations)</option>
                <option value="Moderate">Moderate (Average classroom experience)</option>
                <option value="Frequent">Frequent (Regular club/class speaker)</option>
                <option value="Extensive">Extensive (Debater/Presenter)</option>
              </select>
            </div>
          </div>

          <button
            type="submit"
            disabled={saving}
            className="w-full py-2.5 px-4 bg-brand-600 hover:bg-brand-700 text-white font-semibold text-xs rounded-xl shadow-xs transition-all flex items-center justify-center space-x-2 disabled:opacity-70 mt-4 cursor-pointer"
          >
            <Save className="w-4 h-4" />
            <span>{saving ? 'Saving...' : 'Save Profile'}</span>
          </button>
        </form>
      </div>
    </div>
  );
};
