import matplotlib.pyplot as plt
import matplotlib.patches as patches

# 1. UI CARD: AI DIAGNOSTIC RESULT & XAI
fig, ax = plt.subplots(figsize=(8, 5.2), facecolor='#ffffff')
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')

card = patches.FancyBboxPatch((2, 2), 96, 96, boxstyle='round,pad=1,rounding_size=2', facecolor='#ffffff', edgecolor='#cbd5e1', linewidth=1.5)
ax.add_patch(card)

ax.text(6, 90, 'AI MULTI-MODAL ROOT CAUSE ANALYSIS', fontsize=9, weight='bold', color='#4338ca')
ax.text(6, 84, 'Calculated Score: 62.7 / 100 (High Anxiety)', fontsize=12, weight='bold', color='#0f172a')
ax.text(6, 79, 'AI Model Confidence: 94% | 8 Factors Evaluated', fontsize=8, color='#64748b')

factors = [
    ('Rank #1: Fear of Negative Evaluation', '92.0%', 'High apprehension regarding peer judgment and making presentation mistakes.', '#fee2e2', '#b91c1c'),
    ('Rank #2: Low Self-Confidence', '80.0%', 'Self-efficacy deficit; systematically doubts communication ability vs peers.', '#fef3c7', '#b45309'),
    ('Rank #3: Physiological Symptoms', '65.3%', 'Autonomic sympathetic nervous activation (rapid pulse, tremulous voice).', '#f3e8ff', '#6b21a8')
]
y_pos = 56
for title, score, rationale, bg_color, text_color in factors:
    fc = patches.FancyBboxPatch((6, y_pos), 88, 18, boxstyle='round,pad=0.8,rounding_size=1.2', facecolor=bg_color, edgecolor='#cbd5e1', linewidth=0.8)
    ax.add_patch(fc)
    ax.text(9, y_pos + 12, title, fontsize=9, weight='bold', color=text_color)
    ax.text(90, y_pos + 12, score, fontsize=10, weight='bold', color=text_color, ha='right')
    ax.text(9, y_pos + 5, rationale, fontsize=7.5, color='#334155')
    y_pos -= 21

xai_box = patches.FancyBboxPatch((6, 6), 88, 12, boxstyle='round,pad=0.5,rounding_size=1', facecolor='#eef2ff', edgecolor='#a5b4fc', linewidth=1)
ax.add_patch(xai_box)
ax.text(8, 12.5, 'Explainable AI (XAI) Synthesis:', fontsize=7.5, weight='bold', color='#3730a3')
ax.text(8, 8, 'Correlated qualitative self-reflection cues (\'fear judged\') with elevated Likert responses.', fontsize=7, color='#475569')

plt.tight_layout()
plt.savefig('presentation_assets/card_ai_diagnosis.png', dpi=300, bbox_inches='tight')
plt.close()
print('Generated card_ai_diagnosis.png')

# 2. UI CARD: AI SPEAKING COACH CHAT
fig, ax = plt.subplots(figsize=(8, 5.2), facecolor='#ffffff')
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')

card = patches.FancyBboxPatch((2, 2), 96, 96, boxstyle='round,pad=1,rounding_size=2', facecolor='#ffffff', edgecolor='#cbd5e1', linewidth=1.5)
ax.add_patch(card)

ax.text(6, 91, 'AI SPEAKING COACH INTERFACE', fontsize=9, weight='bold', color='#4338ca')
ax.text(6, 85, 'Context-Aware Agentic Dialogue & Routine Engine', fontsize=11, weight='bold', color='#0f172a')

# User query bubble
u_bubble = patches.FancyBboxPatch((28, 68), 66, 13, boxstyle='round,pad=0.8,rounding_size=1.2', facecolor='#4f46e5', edgecolor='#4338ca')
ax.add_patch(u_bubble)
ax.text(91, 74.5, 'What is a structured daily routine to build speaking confidence?', fontsize=7.5, weight='bold', color='#ffffff', ha='right', va='center')

# Coach response bubble
c_bubble = patches.FancyBboxPatch((6, 10), 88, 54, boxstyle='round,pad=0.8,rounding_size=1.2', facecolor='#f8fafc', edgecolor='#e2e8f0', linewidth=1)
ax.add_patch(c_bubble)

# Factor badge
badge = patches.FancyBboxPatch((9, 57), 54, 5.5, boxstyle='round,pad=0.3,rounding_size=0.6', facecolor='#ede9fe', edgecolor='#c4b5fd')
ax.add_patch(badge)
ax.text(11, 59.7, 'Factor Context: Fear of Negative Evaluation (92%)', fontsize=6.8, weight='bold', color='#5b21b6')

ax.text(9, 51.5, 'Structured Daily Speaking Confidence Routine (10-12 Mins/Day):', fontsize=8, weight='bold', color='#0f172a')
ax.text(9, 44, '1. Morning Alignment (3 min): Vocal Resonance Humming + 4-7-8 Breathing Reset.', fontsize=7.2, color='#334155')
ax.text(9, 37, '2. Midday Impromptu (5 min): 90s Voice Memo Sprint; deliberate 1-second silences.', fontsize=7.2, color='#334155')
ax.text(9, 30, '3. Evening Reflection (2 min): Speaking Victory Log; cognitive desensitization.', fontsize=7.2, color='#334155')

drills_box = patches.FancyBboxPatch((9, 13), 82, 11, boxstyle='round,pad=0.4,rounding_size=0.8', facecolor='#ffffff', edgecolor='#cbd5e1', linewidth=0.8)
ax.add_patch(drills_box)
ax.text(11, 19, 'Recommended Practice Drills (Click to launch):', fontsize=6.8, weight='bold', color='#4338ca')
ax.text(11, 15, '-> 10-Min Vocal Resonance    -> 90-Sec Voice Memo Sprint    -> 4-7-8 Somatic Calming', fontsize=6.5, color='#475569')

plt.tight_layout()
plt.savefig('presentation_assets/card_coach_chat.png', dpi=300, bbox_inches='tight')
plt.close()
print('Generated card_coach_chat.png')

# 3. UI CARD: 7-DAY INTERVENTION PLAN
fig, ax = plt.subplots(figsize=(8, 5.2), facecolor='#ffffff')
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')

card = patches.FancyBboxPatch((2, 2), 96, 96, boxstyle='round,pad=1,rounding_size=2', facecolor='#ffffff', edgecolor='#cbd5e1', linewidth=1.5)
ax.add_patch(card)

ax.text(6, 90, '7-DAY PERSONALIZED INTERVENTION PLAN', fontsize=9, weight='bold', color='#4338ca')
ax.text(6, 84, 'Fear of Negative Evaluation Focus (Active Roadmap)', fontsize=11, weight='bold', color='#0f172a')
ax.text(6, 79, 'Completion: 42.8% (3 of 7 Daily Milestones Completed)', fontsize=8, color='#64748b')

days_data = [
    ('Day 1: Grounding & Baseline', '2-Min Solo Self-Introduction (Mirror/Audio)', 'Completed', '#ecfdf5', '#047857'),
    ('Day 2: Structural Preparation', '3-Point Narrative Outline (Hook -> Insight -> Action)', 'Completed', '#ecfdf5', '#047857'),
    ('Day 3: Targeted Root-Cause Drill', 'Reframing Scrutiny & Cognitive Decoupling', 'Completed', '#ecfdf5', '#047857'),
    ('Day 4: Safe Low-Stakes Exposure', 'Deliver 3-Min Talk to One Trusted Peer', 'In Progress', '#eff6ff', '#1d4ed8'),
    ('Day 5: Timed Rehearsal Run', 'Full 5-Min Run-through with 45s Buffer Clocks', 'Pending', '#f8fafc', '#64748b')
]

y_pos = 58
for d_title, d_task, d_status, bg, st_color in days_data:
    row = patches.FancyBboxPatch((6, y_pos), 88, 12, boxstyle='round,pad=0.5,rounding_size=1', facecolor=bg, edgecolor='#cbd5e1', linewidth=0.8)
    ax.add_patch(row)
    ax.text(9, y_pos + 7.5, d_title, fontsize=8, weight='bold', color='#0f172a')
    ax.text(9, y_pos + 3, d_task, fontsize=7, color='#475569')
    ax.text(90, y_pos + 5.5, d_status, fontsize=7.5, weight='bold', color=st_color, ha='right')
    y_pos -= 14

plt.tight_layout()
plt.savefig('presentation_assets/card_intervention_plan.png', dpi=300, bbox_inches='tight')
plt.close()
print('Generated card_intervention_plan.png')
