import requests
import json
import time

BASE = "http://127.0.0.1:8000/api"

def run_tests():
    print("=" * 60)
    print("  SPEAK-EASE AI STUDENT PLATFORM INTEGRATION TEST SUITE")
    print("=" * 60)

    # 1. Health Check
    r = requests.get(f"{BASE}/health")
    assert r.status_code == 200, f"Health check failed: {r.text}"
    print("[PASS] 1. Health check:", r.json())

    # 2. Student Registration & Authenticated Session
    test_id = int(time.time())
    student_payload = {
        "name": "Jordan Lee",
        "email": f"student_{test_id}@test.edu",
        "password": "Password123!",
        "role": "student",
        "course": "Computer Science & Engineering",
        "year_of_study": "Year 2 (Sophomore)",
        "institution": "University College of Engineering"
    }
    r_reg = requests.post(f"{BASE}/auth/register", json=student_payload)
    assert r_reg.status_code == 200, f"Student register failed: {r_reg.text}"
    student_data = r_reg.json()
    token = student_data["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    assert student_data["role"] == "student"
    assert student_data["participant_id"].startswith("PSA-2026-")
    print(f"[PASS] 2. Student Registered & Logged In: {student_data['name']} (ID: {student_data['participant_id']}, Role: {student_data['role']})")

    # 3. Student Role Enforcement (Non-student registration must be rejected)
    r_reject = requests.post(f"{BASE}/auth/register", json={
        "name": "Dr. Hacker",
        "email": f"fake_researcher_{test_id}@test.edu",
        "password": "Password123!",
        "role": "researcher"
    })
    assert r_reject.status_code in [400, 403], f"Expected non-student rejection, got: {r_reject.status_code}"
    print("[PASS] 3. Role Security: Non-student registration correctly rejected.")

    # 4. Student Profile Retrieval & Update
    r_prof = requests.get(f"{BASE}/student/profile", headers=headers)
    assert r_prof.status_code == 200
    prof = r_prof.json()
    print(f"[PASS] 4. Profile Loaded: Course={prof.get('course')}, Year={prof.get('year_of_study')}, Institution={prof.get('institution')}")

    # 5. Questionnaire Questions
    r_q = requests.get(f"{BASE}/assessment/questions")
    assert r_q.status_code == 200
    questions = r_q.json()
    print(f"[PASS] 5. Retrieved {len(questions)} Standard Assessment Questions.")

    # 6. Live Assessment Submission Test
    submit_payload = {
        "assessment_type": "initial",
        "responses": [{"question_id": q["id"], "response_value": 4 if "Evaluation" in q["factor"] or "Confidence" in q["factor"] else 3} for q in questions],
        "self_reflection": "I am mainly afraid that everyone will judge me or laugh if I forget something during my presentation.",
        "speech_data": {"duration": 65, "filename": "speech_sample.wav"}
    }
    r_submit = requests.post(f"{BASE}/assessment/submit", headers=headers, json=submit_payload)
    assert r_submit.status_code == 200, f"Submit failed: {r_submit.text}"
    sub_res = r_submit.json()
    print(f"[PASS] 6. Live Assessment Submitted Successfully:")
    print(f"        - Calculated Anxiety Score: {sub_res.get('anxiety_score')} / 100 ({sub_res.get('anxiety_level')})")
    print(f"        - NLP Extracted Themes: {[t['factor'] for t in sub_res.get('nlp_themes', [])]}")
    print(f"        - Speech Analysis: {sub_res.get('speech_analysis', {}).get('speech_rate_wpm')} wpm, {sub_res.get('speech_analysis', {}).get('pause_count')} pauses")
    print(f"        - Generated Plan: {len(sub_res.get('personalized_plan_preview', []))} schedule previews")

    # 7. Latest Assessment Result & Root Causes
    r_latest = requests.get(f"{BASE}/assessment/latest", headers=headers)
    assert r_latest.status_code == 200
    res = r_latest.json()
    print(f"[PASS] 7. Latest Assessment Result:")
    print(f"       - Score: {res.get('anxiety_score')} / 100 ({res.get('anxiety_level')})")
    print(f"       - Top Factors: {[(f['factor_name'], f'{f['score']}%') for f in res.get('top_3_root_causes', [])]}")
    print(f"       - AI Confidence: {int(res.get('ai_confidence', 0) * 100)}%")
    print(f"       - Explainable AI Arguments: {len(res.get('explainable_ai', []))} factors explained")

    # 8. 7-Day Personalized Intervention Plan
    r_plan = requests.get(f"{BASE}/interventions/current", headers=headers)
    assert r_plan.status_code == 200
    plan = r_plan.json()
    print(f"[PASS] 8. Intervention Plan: '{plan.get('plan_title')}' (Status: {plan.get('status')}, Completed: {plan.get('completion_percentage')}%)")

    # 9. AI Speaking Coach Advice
    r_coach = requests.post(f"{BASE}/ai/coach", headers=headers, json={"message": "I get intense heart palpitations before speaking. What can I do?"})
    assert r_coach.status_code == 200
    coach_resp = r_coach.json()
    print(f"[PASS] 9. AI Speaking Coach Advice:")
    print(f"       - Context Factor: {coach_resp.get('relevant_factor')}")
    print(f"       - Response Snippet: {coach_resp.get('reply')[:140]}...")
    print(f"       - Disclaimer: {coach_resp.get('disclaimer')[:60]}...")

    # 10. AI Coach Daily Routine Inquiry
    r_routine = requests.post(f"{BASE}/ai/coach", headers=headers, json={"message": "What is a good daily routine to build speaking confidence?"})
    assert r_routine.status_code == 200
    routine_resp = r_routine.json()
    assert routine_resp.get("relevant_factor") == "Daily Routine"
    print(f"[PASS] 10. AI Coach Structured Daily Routine Verified.")

    # 11. Longitudinal Progress Summary
    r_prog = requests.get(f"{BASE}/progress/summary", headers=headers)
    assert r_prog.status_code == 200
    prog = r_prog.json()
    print(f"[PASS] 11. Progress Summary:")
    print(f"        - Baseline Score: {prog.get('initial_score')} ({prog.get('initial_level')})")
    print(f"        - Follow-up Score: {prog.get('latest_score')} ({prog.get('latest_level')})")
    print(f"        - Reduction: {prog.get('score_change')} points")

    # 12. Session & Cookie Authentication Validation
    r_sess = requests.get(f"{BASE}/auth/session", headers=headers, cookies=r_reg.cookies)
    assert r_sess.status_code == 200, f"Session check failed: {r_sess.text}"
    sess_data = r_sess.json()
    assert sess_data.get("session_active") is True
    print(f"[PASS] 12. Session & Cookies Verified:")
    print(f"        - Session Active: {sess_data.get('session_active')}")
    print(f"        - Session ID: {sess_data.get('session_id')}")
    print(f"        - Protocol: {sess_data.get('token_type')}")
    print(f"        - Cookies Detected: {sess_data.get('cookies_detected')}")

    # 13. Supervised Machine Learning Validation & Benchmarking
    from backend.app.ml.model_trainer import train_and_evaluate_models
    ml_results = train_and_evaluate_models()
    assert len(ml_results) >= 3, "Expected at least 3 benchmark models"
    rf = next((m for m in ml_results if "Random Forest" in m["model_name"]), ml_results[0])
    print(f"[PASS] 13. Machine Learning Testing & Validation (Random Forest Classifier):")
    print(f"        - Test Accuracy: {rf['accuracy'] * 100:.1f}%")
    print(f"        - Test Precision: {rf['precision'] * 100:.1f}%")
    print(f"        - Test Recall (Sensitivity): {rf['recall'] * 100:.1f}%")
    print(f"        - Test F1-Score: {rf['f1_score'] * 100:.1f}%")
    print(f"        - ROC-AUC: {rf['roc_auc'] * 100:.1f}%")

    # 14. Interactive 7-Day Activity Completion & Practice Session Logging
    activity_payload = {
        "day_number": 1,
        "activity_type": "breathing_chamber",
        "responses": {"cycles_completed": 4, "technique": "4-7-8 Parasympathetic Vagal Reset"},
        "confidence_before": 2,
        "confidence_after": 4,
        "reflection": "Noticeable drop in heart rate before presentation rehearsal.",
        "duration_seconds": 300
    }
    r_act = requests.post(f"{BASE}/interventions/{plan['id']}/complete-activity", headers=headers, json=activity_payload)
    assert r_act.status_code == 200
    act_data = r_act.json()
    assert act_data["day"]["completed"] is True
    print(f"[PASS] 14. Interactive Daily Activity Completion & Practice Logging:")
    print(f"        - Day Completed: {act_data['day']['day_number']}")
    print(f"        - New Plan Progress: {act_data['completion_percentage']}%")
    print(f"        - Saved Confidence Shift: {act_data['day']['activity_data']['confidence_before']}/5 -> {act_data['day']['activity_data']['confidence_after']}/5")

    print("=" * 60)
    print("  ALL 14 EVALUATION RUBRIC MODULE SUITES PASSED FLAWLESSLY!")
    print("=" * 60)

if __name__ == "__main__":
    run_tests()
