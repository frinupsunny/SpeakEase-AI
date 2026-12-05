from typing import Dict, Any, List, Optional

DISCLAIMER_TEXT = (
    "This AI Speaking Coach provides educational, research-oriented communication guidance "
    "and is not a substitute for professional mental-health or psychological care."
)

# Comprehensive drill library organized by focus area
DRILL_CATALOG = {
    "Physiological Symptoms": [
        "4-7-8 Parasympathetic Breathwork (4s Inhale, 7s Hold, 8s Exhale)",
        "Progressive Muscle De-Tensioning & Shoulder Drop",
        "Straw Phonation & Vocal Fold Hydration Drill",
        "5-4-3-2-1 Sensory Grounding Technique"
    ],
    "Fear of Negative Evaluation": [
        "Audience Value Mindshift (Service over Self-Focus)",
        "The Spotlight Illusion Cognitive Reframing",
        "Friendly Face Anchor Triangulation",
        "Worst-Case Outcome Reality Testing"
    ],
    "Lack of Preparation": [
        "The 3-Bullet Slide Chunking Framework",
        "The 20-20-20 Timed Dry Run Sprint",
        "Anchor Word Trigger Indexing",
        "Storyboard Mind-Mapping"
    ],
    "Low Self-Confidence": [
        "The 60-Second Impromptu Micro-Talk",
        "Power Posture & Grounding Feedback Loop",
        "Domain Mastery Anchor Drill",
        "Daily Speaking Victory Journal"
    ],
    "Communication Skills": [
        "The 2-Second Strategic Silence Drill (Replacing Fillers)",
        "Metronome Pacing & Cadence Stabilization (130-150 WPM)",
        "Triangle Room Gaze & Eye Anchoring",
        "Vocal Pitch & Dynamic Range Projection"
    ],
    "Previous Negative Experience": [
        "Event Decoupling & Narrative Re-authoring",
        "Low-Stakes Peer Micro-Presentation",
        "Post-Presentation Cognitive Debriefing",
        "Gradual Exposure Milestone Ladder"
    ],
    "Social Pressure": [
        "Peer Empathy Normalization Drill",
        "Speaker-to-Peer Conversational Reframing",
        "Micro-Group Delivery Practice",
        "Room Familiarization Walkthrough"
    ],
    "Academic Pressure": [
        "Rubric Chunking & Grading Anchor Strategy",
        "Classmate Dry Run & Critique Exchange",
        "Clarity-Over-Complexity Messaging Drill",
        "Anticipated Professor Q&A Simulation"
    ],
    "Daily Routine": [
        "10-Minute Morning Vocal Resonance Routine",
        "Midday 90-Second Impromptu Voice Memo Sprint",
        "Evening 4-7-8 Somatic Relaxation Drill",
        "Weekly Peer Micro-Presentation Milestone"
    ],
    "QA Handling": [
        "The PREP Framework (Point, Reason, Example, Point)",
        "The 3-Second Active Listening Buffer",
        "Graceful Deflection & Follow-Up Bridging",
        "Clarification Inquiry Formatting"
    ]
}

def detect_intent(message: str, history: Optional[List[Dict[str, str]]] = None) -> str:
    """Classifies user message intent using semantic pattern matching and conversation history."""
    msg = message.lower().strip()
    
    # 1. Daily improvement & structured routine
    if any(k in msg for k in [
        "daily", "routine", "every day", "schedule", "habit", "habits", 
        "practice every day", "improve every day", "daily plan", "day-to-day",
        "daily improvement", "weekly routine", "morning routine"
    ]):
        return "daily_routine"
    
    # 2. Physiological symptoms
    if any(k in msg for k in [
        "heart", "racing", "shake", "shaking", "sweat", "sweating", "trembl", 
        "breath", "breathless", "choke", "stomach", "nausea", "dizzy", 
        "panic", "adrenaline", "nervous", "palpitation", "palpitations", "dry mouth"
    ]):
        return "physiological"
    
    # 3. Mind going blank / forgetting
    if any(k in msg for k in [
        "blank", "forget", "freez", "froze", "lost my thought", "lose my train", 
        "forgetting", "blackout", "stuck", "memoriz", "script"
    ]):
        return "blank_mind"
    
    # 4. Fear of judgment / negative evaluation
    if any(k in msg for k in [
        "judge", "judging", "judged", "laugh", "laughing", "mock", "embarrass", 
        "stupid", "foolish", "critic", "evaluation", "perfection", "mistake", "mess up"
    ]):
        return "fear_evaluation"
    
    # 5. Q&A and answering questions
    if any(k in msg for k in [
        "q&a", "questions", "answer questions", "audience asks", "tough question", 
        "don't know the answer", "interrogation"
    ]):
        return "qa_handling"
    
    # 6. Delivery, pacing, filler words, stuttering
    if any(k in msg for k in [
        "fast", "too fast", "speed", "filler", "um", "uh", "like", "pause", 
        "pauses", "stutter", "mumble", "voice", "eye contact", "monotone", "vocal"
    ]):
        return "voice_delivery"
    
    # 7. Slide preparation and structuring
    if any(k in msg for k in [
        "slide", "slides", "prepare", "preparation", "structure", "outline", 
        "organize", "dry run", "rehearse", "rehearsal"
    ]):
        return "preparation"
    
    # 8. Follow-up / clarification inquiry
    if any(k in msg for k in [
        "example", "give me an example", "what if", "how does that", "tell me more", 
        "can you elaborate", "what else", "why", "how often", "next step", "continue", "explain"
    ]) and history and len(history) > 0:
        return "followup"
    
    # 9. Confidence and general anxiety
    if any(k in msg for k in [
        "confidence", "confident", "doubt", "shy", "scared", "fear", "anxiety", 
        "seminar", "presentation", "public speaking", "introvert"
    ]):
        return "general_confidence"
    
    return "general"

def extract_previous_context(history: Optional[List[Dict[str, str]]]) -> Dict[str, Any]:
    """Inspects prior messages in the conversation to maintain conversational continuity."""
    if not history:
        return {"previous_topic": None, "last_user_query": None, "last_coach_reply": None}
    
    last_user = None
    last_coach = None
    
    for item in reversed(history):
        sender = item.get("sender") or item.get("role")
        text = item.get("text") or item.get("content", "")
        if sender in ["user", "human"] and not last_user:
            last_user = text
        elif sender in ["coach", "assistant"] and not last_coach:
            last_coach = text
            
    # Deduce previous topic
    prev_topic = None
    if last_user:
        prev_topic = detect_intent(last_user)
        
    return {
        "previous_topic": prev_topic,
        "last_user_query": last_user,
        "last_coach_reply": last_coach
    }

def generate_coach_reply(
    user_message: str,
    top_factor: str = "Fear of Negative Evaluation",
    student_profile: Dict[str, Any] = None,
    conversation_history: List[Dict[str, str]] = None
) -> Dict[str, Any]:
    """
    Generates intelligent, non-repetitive, context-aware speaking coaching guidance.
    Integrates student assessment root causes, conversation history, and diverse drills.
    """
    profile = student_profile or {}
    student_name = profile.get("name", "there")
    top_factors = profile.get("top_factors_list", [])
    anxiety_level = profile.get("anxiety_level", "Moderate")
    speech_data = profile.get("speech_data")

    intent = detect_intent(user_message, conversation_history)
    prev_context = extract_previous_context(conversation_history)
    
    # Build personalized context header note when assessment data exists
    factor_note = ""
    if top_factors and len(top_factors) > 0:
        dominant_factor, dom_score = top_factors[0]
        factor_note = f"Your assessment highlighted **{dominant_factor} ({dom_score}%)** as your primary contributor to speaking anxiety."

    # 1. DAILY IMPROVEMENT ROUTINE
    if intent == "daily_routine":
        relevant_factor = "Daily Routine"
        reply = (
            f"### Structured Daily Speaking Confidence Routine\n\n"
            f"Consistency is the single most effective way to reprogram public speaking apprehension. "
            f"{factor_note + ' ' if factor_note else ''}This routine targets autonomic calm, mental clarity, and vocal fluency in just **10–12 minutes per day**:\n\n"
            f"#### 1. Morning Alignment (3 Minutes)\n"
            f"* **Vocal Humming & Resonance:** Spend 60 seconds gently humming on an 'mmm' sound to loosen your vocal cords and warm up your throat.\n"
            f"* **The 4-7-8 Breathing Reset:** Inhale for 4 seconds, hold for 7 seconds, and exhale smoothly through pursed lips for 8 seconds (repeat 3 cycles) to set baseline nervous system calm.\n\n"
            f"#### 2. Midday Impromptu Workout (5 Minutes)\n"
            f"* **The 90-Second Voice Memo:** Pick any everyday object or current project and record a 90-second voice note without stopping or re-recording.\n"
            f"* **Focus Point:** Speak at a steady pace (130–150 words per minute) and replace filler words ('um', 'like') with conscious 1-second silences.\n\n"
            f"#### 3. Evening Cognitive Closure (2 Minutes)\n"
            f"* **Daily Victory Log:** Write down one moment today where you expressed an opinion or spoke clearly.\n"
            f"* **Desensitization:** Acknowledge that speaking is a physical skill developed through repetition, not an inborn personality trait.\n\n"
            f"Would you like me to tailor this routine for an upcoming classroom presentation or seminar?"
        )
        activities = DRILL_CATALOG["Daily Routine"]

    # 2. PHYSIOLOGICAL ANXIETY (Heart racing, shaking, sweating, hyperventilating)
    elif intent == "physiological":
        relevant_factor = "Physiological Symptoms"
        speech_pace_tip = ""
        if speech_data and speech_data.get("speech_rate_wpm", 0) > 155:
            speech_pace_tip = f" (Your speech prosody analysis recorded a pace of {round(speech_data['speech_rate_wpm'])} wpm; lowering this closer to 135 wpm directly signals your nervous system to calm down)."

        reply = (
            f"### Managing Physical Adrenaline & Somatic Symptoms\n\n"
            f"What you are experiencing is your autonomic nervous system activating its natural fight-or-flight response. "
            f"Your racing heart and shaky hands are simply an adrenaline surge preparing your muscles for energy—not a sign of failure.\n\n"
            f"Here is how to down-regulate your autonomic response before and during your presentation:\n\n"
            f"1. **Engage the Physiological Sigh (Instant Heart Rate Reset):**\n"
            f"   Take two quick inhales through your nose (one deep breath followed immediately by a sharp top-off inhale), then execute a long, slow exhale through your mouth for 6–8 seconds. Two cycles immediately trigger your vagus nerve to slow your heartbeat.\n\n"
            f"2. **The 3-Point Physical Grounding Technique:**\n"
            f"   Plant both feet flat on the floor shoulder-width apart. Press your big toes firmly into your shoes and release your jaw. Grounding your physical weight stops the leg trembling reflex.\n\n"
            f"3. **Somatic Reframing:**\n"
            f"   Instead of saying *'I need to calm down,'* tell yourself *'My body is energized and preparing my brain to be sharp.'* Studies show reinterpreting adrenaline as excitement reduces performance anxiety significantly more than trying to force calm.\n\n"
            f"4. **Strategic Water Pauses:**\n"
            f"   Keep a glass of room-temperature water nearby. Swallowing immediately resets the vocal tract and gives you a natural, professional 3-second break.\n\n"
            f"Would you like to try the 4-7-8 parasympathetic exercise together right now?"
        )
        activities = DRILL_CATALOG["Physiological Symptoms"][:3]

    # 3. MIND GOING BLANK / FREEZING
    elif intent == "blank_mind":
        relevant_factor = "Lack of Preparation"
        reply = (
            f"### Preventing & Recovering When Your Mind Goes Blank\n\n"
            f"A blank mind happens when high cognitive anxiety temporarily blocks access to working memory. "
            f"{factor_note}\n\n"
            f"Here is the exact strategy to prevent blanking and smoothly recover if it happens:\n\n"
            f"#### How to Prevent Blanking\n"
            f"* **The Anchor Word Technique:** Never memorize complete paragraphs. Write down **3 single anchor keywords** per slide or topic. Your brain naturally builds conversational sentences around familiar anchor concepts.\n"
            f"* **The Rule of Three Structure:** Organize any idea into: *1. The Core Problem*, *2. Our Approach*, and *3. The Key Takeaway*. If you get lost, simply jump to the next numbered point.\n\n"
            f"#### Recovery Scripts If You Freeze On Stage\n"
            f"1. **The Strategic Recap Bridge:** Take a slow breath, smile slightly, and say: *'Let's pause on that key point for a moment to consider why this matters...'* This buys you 5 seconds of total silence while appearing thoughtful.\n"
            f"2. **The Audience Check-in:** *'Before I move to the next finding, does anyone want a quick clarification on this diagram?'* This shifts attention to the audience while your memory re-engages.\n\n"
            f"Should we draft 3 anchor keywords for one of your upcoming topics?"
        )
        activities = DRILL_CATALOG["Lack of Preparation"][:3]

    # 4. FEAR OF JUDGMENT & AUDIENCE EVALUATION
    elif intent == "fear_evaluation":
        relevant_factor = "Fear of Negative Evaluation"
        reply = (
            f"### Overcoming the Fear of Being Judged or Making Mistakes\n\n"
            f"Fear of evaluation is the #1 identified cause of speaking anxiety among students. "
            f"It stems from treating a presentation as an interrogation where you are on trial, rather than a shared educational discussion.\n\n"
            f"Here are 3 cognitive reframes and actionable practices to defuse evaluative fear:\n\n"
            f"1. **Adopt the 'Audience Value' Mindset (Service over Approval):**\n"
            f"   Shift your primary focus from *'How do I look to them?'* to *'What is one useful idea I can give them?'* When your goal is giving value, fear of judgment rapidly dissolves.\n\n"
            f"2. **The 'Spotlight Fallacy' Reality Check:**\n"
            f"   Psychological research shows audiences perceive less than 20% of the internal anxiety symptoms you feel. A stumble or pause that feels catastrophic to you registers as a natural conversational pause to your listeners.\n\n"
            f"3. **The Friendly Anchor Triangulation:**\n"
            f"   Before beginning, identify two friendly, nodding faces—one on the left side of the room and one on the right. Delivering your key points to these warm anchors builds immediate confidence.\n\n"
            f"Would you like to practice reframing a specific thought that worries you before presenting?"
        )
        activities = DRILL_CATALOG["Fear of Negative Evaluation"][:3]

    # 5. VOICE, DELIVERY, SPEED & FILLER WORDS
    elif intent == "voice_delivery":
        relevant_factor = "Communication Skills"
        reply = (
            f"### Mastering Vocal Pacing, Strategic Pauses & Flow\n\n"
            f"Public speaking delivery improves dramatically through deliberate micro-adjustments in pacing and vocal dynamics.\n\n"
            f"Here is a targeted communication toolkit to elevate your speaking delivery:\n\n"
            f"1. **The 2-Second Strategic Silence Drill:**\n"
            f"   Filler words ('um', 'uh', 'like') happen when your brain speaks before your thoughts catch up. When you transition between points, close your lips and take a full 2-second pause. Strategic silence sounds confident, executive, and authoritative.\n\n"
            f"2. **Pacing Stabilization (The 140 WPM Sweet Spot):**\n"
            f"   Nervousness often accelerates speaking speed to over 170 words per minute. Practice speaking along with a metronome at 135–140 beats per minute. Grounding your pace gives your words weight and clarity.\n\n"
            f"3. **The Triangle Gaze Strategy:**\n"
            f"   Avoid sweeping your eyes randomly across the ceiling. Deliver one complete thought (4–5 seconds) to the left section of your audience, one thought to the center, and one thought to the right.\n\n"
            f"Would you like to try the strategic pause drill in our Practice Lab?"
        )
        activities = DRILL_CATALOG["Communication Skills"][:3]

    # 6. Q&A AND DIFFICULT QUESTIONS
    elif intent == "qa_handling":
        relevant_factor = "Social Pressure"
        reply = (
            f"### Confidently Navigating Q&A & Tough Inquiries\n\n"
            f"The Q&A session feels intimidating because it is unpredictable. However, following a structured response model makes any question manageable:\n\n"
            f"#### The PREP Framework for Impromptu Answers\n"
            f"* **P (Point):** State your direct answer in one clear sentence.\n"
            f"* **R (Reason):** Explain the rationale or data behind it.\n"
            f"* **E (Example):** Provide one short illustration, slide data point, or case.\n"
            f"* **P (Point):** Reiterate your conclusion.\n\n"
            f"#### What To Say When You Do Not Know The Answer\n"
            f"Never guess or panic. Use this professional response formula:\n"
            f"> *'That is a valuable angle that falls slightly outside the primary scope of this analysis. I will verify that data and follow up with you after this session.'*\n\n"
            f"This demonstrates academic honesty, composure, and poise under pressure.\n\n"
            f"Would you like to simulate an unexpected question together?"
        )
        activities = DRILL_CATALOG["QA Handling"][:3]

    # 7. CONTEXT-AWARE FOLLOW-UP (Understands previous conversation)
    elif intent == "followup":
        prev_topic = prev_context.get("previous_topic") or "confidence"
        relevant_factor = "Low Self-Confidence"
        
        if prev_topic == "physiological":
            relevant_factor = "Physiological Symptoms"
            reply = (
                f"### Practical Example: Regulating Adrenaline in Real Time\n\n"
                f"Building on what we discussed regarding your physical adrenaline symptoms, here is a concrete scenario:\n\n"
                f"Imagine your name is called to present next. Your pulse spikes and your hands begin to shake:\n\n"
                f"1. **30 Seconds Before Standing:** Take your double-nasal inhale and slow mouth exhale (Physiological Sigh). Feel your shoulders drop away from your ears.\n"
                f"2. **Walking to the Podium:** Walk at half your normal pace. Rushing to the front signals urgency to your amygdala.\n"
                f"3. **At the Stand:** Arrange your notes, make eye contact with your friendly anchor, count to two silently, and deliver your first sentence with deliberate grounded pace.\n\n"
                f"How does that sequence feel? We can simulate this step in the Practice Lab."
            )
            activities = DRILL_CATALOG["Physiological Symptoms"][:3]
        elif prev_topic == "blank_mind":
            relevant_factor = "Lack of Preparation"
            reply = (
                f"### Concrete Example of the 3-Anchor Word Method\n\n"
                f"Continuing from our strategy on avoiding mental freezes, here is how you turn a slide into 3 memory anchors:\n\n"
                f"* **Slide Topic:** Introducing your research methodology\n"
                f"* **Don't Memorize:** *'We conducted a rigorous empirical evaluation across three university cohorts using standardized survey instruments...'* (High freeze risk!)\n"
                f"* **Anchor Words:** `[Cohort 120]`, `[Likert Scale]`, `[Key Findings]`\n\n"
                f"When you see those 3 anchors, your natural speaking fluency effortlessly connects them into complete, natural sentences.\n\n"
                f"What topic are you presenting next? Let's generate your anchor words."
            )
            activities = DRILL_CATALOG["Lack of Preparation"][:3]
        else:
            reply = (
                f"### Deep Dive: Applying This Strategy Step-by-Step\n\n"
                f"To expand on our ongoing conversation, the key is micro-progressive exposure. "
                f"{factor_note}\n\n"
                f"Here is your immediate next action:\n\n"
                f"1. **Select a Low-Stakes Scenario:** Practice this exact technique in a non-graded conversation (e.g. asking one question in class or speaking to a peer).\n"
                f"2. **Evaluate the Objective Outcome:** Notice that the feared worst-case scenario did not materialize.\n"
                f"3. **Stack the Win:** Your confidence grows as a byproduct of evidence, not wishful thinking.\n\n"
                f"What specific part of this technique would you like to refine next?"
            )
            activities = DRILL_CATALOG["Low Self-Confidence"][:3]

    # 8. SLIDE PREPARATION & STRUCTURING
    elif intent == "preparation":
        relevant_factor = "Lack of Preparation"
        reply = (
            f"### High-Impact Presentation Preparation & Slide Chunking\n\n"
            f"Ineffective preparation often exacerbates anxiety—especially when students create overly dense slides or write out rigid word-for-word scripts.\n\n"
            f"Here is an evidence-backed preparation protocol:\n\n"
            f"1. **The 'One Core Message' Rule:**\n"
            f"   Every slide must communicate exactly one visual or conceptual takeaway. If a slide requires more than 3 bullet points, split it into two slides.\n\n"
            f"2. **The 20-20-20 Dry Run Method:**\n"
            f"   * Rehearse 20% of your presentation out loud without slides.\n"
            f"   * Deliver 20% with a timer running.\n"
            f"   * Spend the final 20% testing your opening hook and closing takeaway.\n\n"
            f"3. **The Slide Chunking Framework:**\n"
            f"   Structure your talk into 3 narrative blocks: *The Challenge*, *The Analysis*, and *The Path Forward*.\n\n"
            f"Would you like assistance outlining the introductory hook for your presentation?"
        )
        activities = DRILL_CATALOG["Lack of Preparation"][:3]

    # 9. GENERAL CONFIDENCE & DEFAULT GUIDANCE
    else:
        relevant_factor = top_factor or "Low Self-Confidence"
        reply = (
            f"### Actionable Strategies to Build Public Speaking Confidence\n\n"
            f"Public speaking confidence is not an innate trait that you either have or lack. "
            f"It is a learned behavioral skill built through small, structured exposure drills.\n\n"
            f"{factor_note + ' ' if factor_note else ''}Here are three core evidence-backed strategies:\n\n"
            f"1. **The 90-Second Impromptu Speaking Drill:**\n"
            f"   Pick any non-academic topic (e.g., your favorite book, a recent news article) and speak about it into your phone voice recorder for 90 seconds. Doing this twice a week rapidly normalizes hearing your own voice.\n\n"
            f"2. **Reframe Nervous Energy as Executive Presence:**\n"
            f"   Your audience wants you to succeed. When you step up, take a full 2-second pause before uttering your first word to claim the room and ground your composure.\n\n"
            f"3. **Anchor on Your Content's Utility:**\n"
            f"   Remember that communication is about delivering useful knowledge to your peers, not proving individual perfection.\n\n"
            f"What specific presentation or speaking setting would you like to prepare for next?"
        )
        activities = DRILL_CATALOG.get(relevant_factor, DRILL_CATALOG["Low Self-Confidence"])[:3]

    return {
        "reply": reply,
        "relevant_factor": relevant_factor,
        "suggested_activities": activities,
        "disclaimer": DISCLAIMER_TEXT
    }
