const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || '/api';
const SESSION_TTL_SECONDS = 2 * 60 * 60; // 2 hours = 7200 seconds

export const isSessionExpired = (): boolean => {
  const expiry = localStorage.getItem('speakease_session_expiry');
  if (!expiry) return false;
  return Date.now() > parseInt(expiry, 10);
};

export const getAuthToken = (): string | null => {
  if (isSessionExpired()) {
    removeAuthToken();
    return null;
  }
  return localStorage.getItem('psa_token');
};

export const setAuthToken = (token: string, user?: any) => {
  const expiryTime = Date.now() + (SESSION_TTL_SECONDS * 1000);
  localStorage.setItem('psa_token', token);
  localStorage.setItem('speakease_session_expiry', expiryTime.toString());
  sessionStorage.setItem('speakease_session_active', 'true');
  sessionStorage.setItem('speakease_session_started', new Date().toISOString());

  // Set browser cookies with 2-hour max-age
  document.cookie = `access_token=${encodeURIComponent('Bearer ' + token)}; path=/; max-age=${SESSION_TTL_SECONDS}; SameSite=Lax`;
  document.cookie = `speakease_session_id=${encodeURIComponent('sess_' + (user?.id || 'student'))}; path=/; max-age=${SESSION_TTL_SECONDS}; SameSite=Lax`;
};

export const removeAuthToken = () => {
  localStorage.removeItem('psa_token');
  localStorage.removeItem('psa_user');
  localStorage.removeItem('speakease_session_expiry');
  sessionStorage.removeItem('speakease_session_active');
  sessionStorage.removeItem('speakease_session_started');

  // Expire cookies
  document.cookie = 'access_token=; path=/; max-age=0; SameSite=Lax';
  document.cookie = 'speakease_session_id=; path=/; max-age=0; SameSite=Lax';
};

export const getCurrentUser = () => {
  if (isSessionExpired()) {
    removeAuthToken();
    return null;
  }
  const u = localStorage.getItem('psa_user');
  return u ? JSON.parse(u) : null;
};

export const setCurrentUser = (user: any) => {
  localStorage.setItem('psa_user', JSON.stringify(user));
  if (user) {
    document.cookie = `speakease_session_id=${encodeURIComponent('sess_' + (user.id || 'student'))}; path=/; max-age=${SESSION_TTL_SECONDS}; SameSite=Lax`;
  }
};

async function request<T>(endpoint: string, options: RequestInit = {}): Promise<T> {
  if (isSessionExpired()) {
    removeAuthToken();
    window.dispatchEvent(new Event('speakease_session_expired'));
    throw new Error('Your session has expired (2-hour limit). Please log in again.');
  }

  const token = getAuthToken();
  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
    ...(options.headers as Record<string, string>),
  };

  if (token) {
    headers['Authorization'] = `Bearer ${token}`;
  }

  let response: Response;
  try {
    response = await fetch(`${API_BASE_URL}${endpoint}`, {
      ...options,
      headers,
      credentials: 'include', // Includes HTTP session cookies
    });
  } catch (err: any) {
    throw new Error('Unable to connect to the backend server. Please make sure the FastAPI server is running on http://127.0.0.1:8000.');
  }

  if (!response.ok) {
    if (response.status === 401) {
      removeAuthToken();
      window.dispatchEvent(new Event('speakease_session_expired'));
    }

    let errorMsg = `Error ${response.status}: ${response.statusText}`;
    try {
      const errorData = await response.json();
      if (typeof errorData.detail === 'string') {
        errorMsg = errorData.detail;
      } else if (Array.isArray(errorData.detail)) {
        errorMsg = errorData.detail.map((d: any) => d.msg || JSON.stringify(d)).join(', ');
      } else if (errorData.detail) {
        errorMsg = JSON.stringify(errorData.detail);
      } else if (errorData.error) {
        errorMsg = errorData.error;
      }
    } catch (e) {
      // fallback
    }
    throw new Error(errorMsg);
  }

  return response.json();
}

export const api = {
  // Auth
  register: (data: any) => request<any>('/auth/register', { method: 'POST', body: JSON.stringify(data) }),
  login: (data: any) => request<any>('/auth/login', { method: 'POST', body: JSON.stringify(data) }),
  logout: () => request<any>('/auth/logout', { method: 'POST' }),
  getSessionInfo: () => request<any>('/auth/session'),
  resetPassword: (data: any) => request<any>('/auth/reset-password', { method: 'POST', body: JSON.stringify(data) }),
  getMe: () => request<any>('/auth/me'),

  // Student Profile
  getProfile: () => request<any>('/student/profile'),
  updateProfile: (data: any) => request<any>('/student/profile', { method: 'PUT', body: JSON.stringify(data) }),
  recordConsent: () => request<any>('/student/consent', { method: 'POST' }),

  // Assessment
  getQuestions: () => request<any[]>('/assessment/questions'),
  getAssessmentDraft: () => request<any>('/assessment/draft'),
  saveAssessmentDraft: (data: any) => request<any>('/assessment/draft', { method: 'POST', body: JSON.stringify(data) }),
  submitAssessment: (data: any) => request<any>('/assessment/submit', { method: 'POST', body: JSON.stringify(data) }),
  getLatestAssessment: () => request<any>('/assessment/latest'),
  getAssessmentById: (id: number) => request<any>(`/assessment/${id}`),
  getAssessmentHistory: () => request<any[]>('/assessment/history/list'),

  // AI & Speech
  analyzeText: (text: string) => request<any[]>('/ai/text-analysis', { method: 'POST', body: JSON.stringify({ text }) }),
  analyzeSpeech: (duration: number = 65) => request<any>('/ai/speech-analysis', { method: 'POST', body: JSON.stringify({ duration }) }),
  askCoach: (message: string, history?: any[]) => request<any>('/ai/coach', { method: 'POST', body: JSON.stringify({ message, history }) }),
  getMLModels: () => request<any[]>('/ai/models'),

  // Interventions & Practice
  getCurrentIntervention: () => request<any>('/interventions/current'),
  getInterventionCycles: () => request<any[]>('/interventions/cycles'),
  getInterventionById: (interventionId: number) => request<any>(`/interventions/${interventionId}`),
  generateNextCycle: () => request<any>('/interventions/generate-next-cycle', { method: 'POST' }),
  seedDemoCycles: () => request<any>('/interventions/seed-demo-cycles', { method: 'POST' }),
  completeDailyActivity: (interventionId: number, data: any) =>
    request<any>(`/interventions/${interventionId}/complete-activity`, {
      method: 'POST',
      body: JSON.stringify(data),
    }),
  toggleDayTask: (interventionId: number, dayNumber: number, completed: boolean) =>
    request<any>(`/interventions/${interventionId}/toggle-day`, {
      method: 'PUT',
      body: JSON.stringify({ day_number: dayNumber, completed }),
    }),
  getPracticeActivities: () => request<any[]>('/practice/activities'),
  completePractice: (data: any) => request<any>('/practice/complete', { method: 'POST', body: JSON.stringify(data) }),
  getPracticeHistory: () => request<any[]>('/practice/history'),

  // Progress
  getProgressSummary: () => request<any>('/progress/summary'),
};
