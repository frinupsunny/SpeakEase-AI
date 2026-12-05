from typing import List, Dict, Any, Optional

# =========================================================================
# MULTI-TIER INTERVENTION CATALOG
# =========================================================================

# TIER 1: FOUNDATION & BASELINE DESENSITIZATION (Cycle 1)
# Focus: Low cognitive load, somatic grounding, solo mirror drills, written reframing
TIER_1_CATALOG = {
    "Fear of Negative Evaluation": {
        "title": "Audience Desensitization & Cognitive Reframing (Foundation)",
        "tasks": {
            1: {"task": "2-Minute Solo Self-Introduction in Mirror", "minutes": 5, "desc": "Speak aloud into a mirror without judgment or self-correction."},
            2: {"task": "Deconstruct Audience Scrutiny Bias", "minutes": 8, "desc": "Write down 3 negative assumptions about peer evaluation and replace them with compassionate truths."},
            3: {"task": "Deliberate 3-Second Silent Pause Drill", "minutes": 7, "desc": "Speak for 90 seconds, forcing yourself to hold 3 seconds of calm silence between sentences."},
            4: {"task": "Deliver Talk to One Friendly Peer", "minutes": 10, "desc": "Present a 2-minute talk to a trusted friend asking for 2 positive observations."},
            5: {"task": "5-Minute Guided Presentation Run", "minutes": 12, "desc": "Deliver your presentation with a soft timer, focusing on calm pacing rather than perfection."},
            6: {"task": "Self-Reflection & Strength Inventory", "minutes": 8, "desc": "Review your audio recording and list 3 communication habits you executed well."},
            7: {"task": "Cycle 1 Progress Reassessment", "minutes": 6, "desc": "Complete the psychometric follow-up evaluation to quantify your baseline reduction."}
        }
    },
    "Low Self-Confidence": {
        "title": "Self-Efficacy Elevation & Strength Anchoring (Foundation)",
        "tasks": {
            1: {"task": "1-Minute Impromptu on a Passion Topic", "minutes": 4, "desc": "Speak freely for 60 seconds about your favorite hobby to establish natural verbal flow."},
            2: {"task": "Communication Wins Inventory", "minutes": 8, "desc": "Document 3 times in your life when you successfully explained an idea to another person."},
            3: {"task": "Power Posturing & Vocal Warm-up", "minutes": 6, "desc": "Hold an open, expansive posture for 2 minutes followed by diaphragmatic humming exercises."},
            4: {"task": "Positive Assertion Speaking Sprint", "minutes": 8, "desc": "Deliver a 2-minute speech using definitive phrasing: 'I believe', 'The evidence shows'."},
            5: {"task": "Deliver 4-Minute Presentation with Posture Anchor", "minutes": 12, "desc": "Present with an upright physical anchor and celebrate finishing each section cleanly."},
            6: {"task": "Self-Compassion Audio Review", "minutes": 8, "desc": "Listen to your recording and note your natural vocal warmth and clear pronunciation."},
            7: {"task": "Cycle 1 Progress Reassessment", "minutes": 6, "desc": "Complete the psychometric follow-up evaluation to quantify your baseline reduction."}
        }
    },
    "Lack of Preparation": {
        "title": "Modular Speech Architecture & Rehearsal Systems (Foundation)",
        "tasks": {
            1: {"task": "3-Point Narrative Outline Blueprint", "minutes": 8, "desc": "Organize your talk into: Engaging Hook -> 3 Key Points -> Memorable Takeaway."},
            2: {"task": "Bullet Point Rehearsal (No Scripts)", "minutes": 10, "desc": "Rehearse using only 3 keywords per slide to practice conversing rather than reading."},
            3: {"task": "Slide Transition Signposting Drill", "minutes": 7, "desc": "Practice verbal transitions between slides ('Now that we covered X, let us look at Y')."},
            4: {"task": "Timed Run with Buffer Management", "minutes": 10, "desc": "Rehearse with an intentional 60-second buffer cushion for natural pauses."},
            5: {"task": "Complete 5-Minute Dry Run", "minutes": 15, "desc": "Complete a full rehearsal without stopping or restarting if you stumble."},
            6: {"task": "Slide Content Streamlining", "minutes": 8, "desc": "Remove excess slide text and ensure visual clarity aligns with verbal delivery."},
            7: {"task": "Cycle 1 Progress Reassessment", "minutes": 6, "desc": "Complete the psychometric follow-up evaluation to quantify your baseline reduction."}
        }
    },
    "Communication Skills": {
        "title": "Vocal Modulation, Articulation & Visual Connection (Foundation)",
        "tasks": {
            1: {"task": "Vocal Projection & Resonance Drill", "minutes": 6, "desc": "Warm up with pitch slides and project clearly to the back wall of your room."},
            2: {"task": "Eliminate Filler Words via Silence", "minutes": 7, "desc": "Practice substituting 'um' and 'uh' with a deliberate 2-second breath."},
            3: {"task": "Triangle Eye-Contact Technique", "minutes": 8, "desc": "Practice shifting focus across 3 focal points in your room every 4-5 seconds."},
            4: {"task": "Articulation & Tongue Twister Sprint", "minutes": 6, "desc": "Execute crisp consonant drills ('red leather, yellow leather') to warm up articulation."},
            5: {"task": "5-Minute Dynamic Pitch Delivery", "minutes": 12, "desc": "Deliver your presentation, consciously inflecting pitch upward for key concepts."},
            6: {"task": "Cadence & Pacing Review", "minutes": 8, "desc": "Listen to your recording and check whether your pace stays between 120-140 WPM."},
            7: {"task": "Cycle 1 Progress Reassessment", "minutes": 6, "desc": "Complete the psychometric follow-up evaluation to quantify your baseline reduction."}
        }
    },
    "Physiological Symptoms": {
        "title": "Somatic Regulation & Autonomic Nervous Calming (Foundation)",
        "tasks": {
            1: {"task": "4-7-8 Parasympathetic Breathing Calibration", "minutes": 6, "desc": "Inhale for 4s, hold for 7s, exhale slowly through pursed lips for 8s (repeat 4 cycles)."},
            2: {"task": "Progressive Muscle Relaxation", "minutes": 8, "desc": "Tense shoulders and fists for 5 seconds, then deeply release to signal safety to your nervous system."},
            3: {"task": "Adrenaline Re-attribution Protocol", "minutes": 6, "desc": "Reframe physical arousal: 'My rapid heartbeat is excitement and energy preparing me to deliver.'"},
            4: {"task": "Diaphragmatic Speaking Flow", "minutes": 8, "desc": "Speak 10 sentences while resting one hand on your stomach, feeling belly expansion on inhale."},
            5: {"task": "Pre-Speech Somatic Grounding Dry Run", "minutes": 12, "desc": "Perform 2 minutes of 4-7-8 breathing immediately before a 4-minute presentation."},
            6: {"task": "Physical Calmness Self-Check", "minutes": 6, "desc": "Record physical sensations post-speech and observe recovery to baseline calm."},
            7: {"task": "Cycle 1 Progress Reassessment", "minutes": 6, "desc": "Complete the psychometric follow-up evaluation to quantify your baseline reduction."}
        }
    },
    "Previous Negative Experience": {
        "title": "Cognitive Desensitization & Memory Decoupling (Foundation)",
        "tasks": {
            1: {"task": "Written Narrative Processing", "minutes": 8, "desc": "Write down the past speaking mishap and objectively decouple today's environment from past circumstances."},
            2: {"task": "Micro-Presentation in Safe Setting", "minutes": 7, "desc": "Deliver a 90-second speech to yourself or a supportive peer in a calm, non-evaluative space."},
            3: {"task": "Evidence of Growth Journaling", "minutes": 6, "desc": "List 3 skills you possess today that you did not have during that past incident."},
            4: {"task": "Low-Stakes Peer Rehearsal", "minutes": 10, "desc": "Deliver 3 minutes to a supportive friend, validating that past mistakes do not repeat."},
            5: {"task": "5-Minute Full Speech Without Narrative Blame", "minutes": 12, "desc": "Deliver your presentation focusing entirely on today's present moment."},
            6: {"task": "New Milestone Recognition", "minutes": 6, "desc": "Document how this week's practice went without the previous negative incident repeating."},
            7: {"task": "Cycle 1 Progress Reassessment", "minutes": 6, "desc": "Complete the psychometric follow-up evaluation to quantify your baseline reduction."}
        }
    },
    "Social Pressure": {
        "title": "Peer Scrutiny Neutralization & Collaborative Mindset (Foundation)",
        "tasks": {
            1: {"task": "Audience-Centric Value Shift", "minutes": 6, "desc": "Reframe: 'My job is not to impress peers, but to share one piece of useful information they benefit from.'"},
            2: {"task": "Small Cohort Collaborative Drill", "minutes": 8, "desc": "Practice delivering half of a talk alongside a peer to distribute spotlight pressure."},
            3: {"task": "Neutral Observation Grounding", "minutes": 7, "desc": "Remind yourself that blank audience facial expressions reflect concentration, not disapproval."},
            4: {"task": "Present to Two Classmates", "minutes": 10, "desc": "Deliver a 3-minute talk to two friendly peers in an informal setting."},
            5: {"task": "5-Minute Group Simulation", "minutes": 12, "desc": "Present to a simulated audience with calm focus on your core message."},
            6: {"task": "Audience Empathy Review", "minutes": 6, "desc": "Reflect on how your peers want you to succeed because everyone shares speaking anxiety."},
            7: {"task": "Cycle 1 Progress Reassessment", "minutes": 6, "desc": "Complete the psychometric follow-up evaluation to quantify your baseline reduction."}
        }
    },
    "Academic Pressure": {
        "title": "Grade-Decoupled Performance & Rubric Mastery (Foundation)",
        "tasks": {
            1: {"task": "Rubric Mapping Breakdown", "minutes": 8, "desc": "Check presentation slides against standard academic rubric: Content (40%), Structure (30%), Delivery (30%)."},
            2: {"task": "Process-Oriented Focus Anchoring", "minutes": 7, "desc": "Focus on the process of clear explanation rather than fixating on achieving an A+ score."},
            3: {"task": "Anticipate 2 Faculty Questions", "minutes": 8, "desc": "Write down 2 probable professor questions and prepare concise, evidence-based answers."},
            4: {"task": "Mock Academic Defense Micro-Run", "minutes": 10, "desc": "Deliver a 3-minute talk followed by answering your 2 prepared questions out loud."},
            5: {"task": "5-Minute Academic Presentation Simulation", "minutes": 14, "desc": "Simulate a graded presentation with timed delivery and structured slide explanations."},
            6: {"task": "Content Rigor Verification", "minutes": 8, "desc": "Verify citations, data points, and clear takeaways across all slides."},
            7: {"task": "Cycle 1 Progress Reassessment", "minutes": 6, "desc": "Complete the psychometric follow-up evaluation to quantify your baseline reduction."}
        }
    }
}

# TIER 2: INTERMEDIATE APPLICATION & COGNITIVE RESTRUCTURING (Cycle 2)
# Focus: Medium cognitive load, dynamic eye contact, impromptu PREP sprints, managing gaze pressure
TIER_2_CATALOG = {
    "Fear of Negative Evaluation": {
        "title": "Evaluation Resilience & Dynamic Gaze Conditioning (Application)",
        "tasks": {
            1: {"task": "Intentional Discomfort Framing Drill", "minutes": 8, "desc": "Practice speaking while intentionally maintaining eye contact with a camera or mirror during pauses."},
            2: {"task": "The 3-Minute PREP Impromptu Sprint", "minutes": 10, "desc": "Point -> Reason -> Example -> Point: Deliver a 3-minute impromptu response on a challenging topic."},
            3: {"task": "Simulated Tough Audience Gaze Drill", "minutes": 10, "desc": "Present 3 minutes to a live audience video simulator without looking down at notes."},
            4: {"task": "Deliberate Recovery from Misspeaking", "minutes": 9, "desc": "Intentionally make a minor verbal slip, say 'Let me rephrase that cleanly', and proceed with confidence."},
            5: {"task": "7-Minute Presentation Under Time Constraints", "minutes": 15, "desc": "Deliver a 7-minute talk with countdown alerts at 5m, 2m, and 30s remaining."},
            6: {"task": "Critical Self-Review with Objective Metrics", "minutes": 10, "desc": "Review video recording: Measure eye contact ratio, posture openness, and pause stability."},
            7: {"task": "Cycle 2 Progress Reassessment", "minutes": 6, "desc": "Complete the follow-up evaluation to measure reduction and unlock Tier 3 Mastery."}
        }
    },
    "Low Self-Confidence": {
        "title": "Executive Presence & Unscripted Fluency (Application)",
        "tasks": {
            1: {"task": "High-Status Nonverbal Posturing", "minutes": 8, "desc": "Practice taking up space: wide stance, open chest, resting hands calmly on podium or table."},
            2: {"task": "Spontaneous Storytelling Sprint (3 Minutes)", "minutes": 10, "desc": "Explain a complex concept using a personal anecdote without reading from notes."},
            3: {"task": "The Conviction Cadence Drill", "minutes": 9, "desc": "Deliver key statements with a downward terminal pitch to project authority and certainty."},
            4: {"task": "Presenting to 3 Peers with Active Feedback", "minutes": 12, "desc": "Present 4 minutes to 3 colleagues; receive 1 piece of constructive critique and apply it immediately."},
            5: {"task": "6-Minute Confident Delivery Rehearsal", "minutes": 15, "desc": "Deliver your presentation with zero qualifying language (ban 'just', 'maybe', 'sorry')."},
            6: {"task": "Executive Presence Audio/Video Audit", "minutes": 10, "desc": "Verify steady eye gaze, decisive transitions, and assertive hand gestures."},
            7: {"task": "Cycle 2 Progress Reassessment", "minutes": 6, "desc": "Complete the follow-up evaluation to measure reduction and unlock Tier 3 Mastery."}
        }
    },
    "Lack of Preparation": {
        "title": "Dynamic Speech Agility & Mind-Blank Recovery (Application)",
        "tasks": {
            1: {"task": "Modular Speech Chunking System", "minutes": 10, "desc": "Break your 10-minute presentation into 3 independent modules that can be delivered in any order."},
            2: {"task": "Mind-Blank Recovery Protocol Drill", "minutes": 9, "desc": "Simulate forgetting your point: practice 'That brings us to the core question...' to reset thoughts effortlessly."},
            3: {"task": "Rapid 60-Second Modular Brain-Dump", "minutes": 10, "desc": "Reconstruct your entire presentation outline on a blank sheet of paper in under 60 seconds from memory."},
            4: {"task": "Presentation Rehearsal with Slide Shuffling", "minutes": 12, "desc": "Randomize slide order and practice delivering cohesive transitions between unexpected slide sequences."},
            5: {"task": "7-Minute Unscripted Technical Dry Run", "minutes": 16, "desc": "Deliver the full presentation using only 1 cue card for the entire talk."},
            6: {"task": "Buffer & Pacing Calibration", "minutes": 10, "desc": "Evaluate whether content fills 80% of allotted time, leaving 20% for questions and organic pacing."},
            7: {"task": "Cycle 2 Progress Reassessment", "minutes": 6, "desc": "Complete the follow-up evaluation to measure reduction and unlock Tier 3 Mastery."}
        }
    },
    "Communication Skills": {
        "title": "Advanced Vocal Dynamics & Audience Engagement (Application)",
        "tasks": {
            1: {"task": "Pacing Contrast & Vocal Punctuation", "minutes": 9, "desc": "Vary tempo: Deliver important insights at 110 WPM, then accelerate to 140 WPM for background details."},
            2: {"task": "The Metronome Speech Cadence Sprint", "minutes": 10, "desc": "Speak for 3 minutes to a 120 BPM metronome click, locking into a steady, authoritative rhythm."},
            3: {"task": "Interactive Question Hook Drill", "minutes": 8, "desc": "Practice 3 rhetorical hooks that capture audience focus within the first 15 seconds."},
            4: {"task": "Delivering with Moving Triangle Eye Focus", "minutes": 12, "desc": "Deliver a 4-minute talk maintaining sustained 5-second connection with each quadrant of the room."},
            5: {"task": "6-Minute Masterclass Delivery", "minutes": 15, "desc": "Deliver your presentation integrating intentional pauses, pitch contrast, and physical emphasis."},
            6: {"task": "Vocal Prosody & Resonance Analysis", "minutes": 10, "desc": "Review audio: measure pitch variance and verify complete absence of upward inflection on statements."},
            7: {"task": "Cycle 2 Progress Reassessment", "minutes": 6, "desc": "Complete the follow-up evaluation to measure reduction and unlock Tier 3 Mastery."}
        }
    },
    "Physiological Symptoms": {
        "title": "Adrenaline Control & Sympathetic Reset Under Load (Application)",
        "tasks": {
            1: {"task": "Physiological Sigh & Vagal Reset Protocol", "minutes": 8, "desc": "Double inhale through nose, long slow exhale through mouth (repeat 5 rounds to rapidly lower heart rate)."},
            2: {"task": "Heart-Rate Spike Speaking Sprint", "minutes": 10, "desc": "Do 15 jumping jacks to elevate heart rate, then immediately deliver a 2-minute talk with steady vocal composure."},
            3: {"task": "Cold Exposure Somatic Calming", "minutes": 8, "desc": "Apply cold water to wrists and face before delivering a 3-minute speech to activate the mammalian dive reflex."},
            4: {"task": "Diaphragmatic Sustained Breath Delivery", "minutes": 10, "desc": "Speak 3 full sentences per exhale without shallow upper-chest gasping."},
            5: {"task": "6-Minute High-Energy Controlled Simulation", "minutes": 15, "desc": "Deliver presentation while managing somatic sensations through periodic strategic breath pauses."},
            6: {"task": "Somatic Resilience Assessment", "minutes": 8, "desc": "Verify that vocal tremors and rapid breathing did not destabilize your speech delivery."},
            7: {"task": "Cycle 2 Progress Reassessment", "minutes": 6, "desc": "Complete the follow-up evaluation to measure reduction and unlock Tier 3 Mastery."}
        }
    },
    "Previous Negative Experience": {
        "title": "Narrative Mastery & Confident Redefinition (Application)",
        "tasks": {
            1: {"task": "Cognitive Exposure to Trigger Scenarios", "minutes": 9, "desc": "Mentally visualize the exact environment where past anxiety occurred and replace fear with calm competence."},
            2: {"task": "Unscripted 3-Minute Reset Sprint", "minutes": 10, "desc": "Deliver a 3-minute talk without notes, proving that past mental freezing has no hold on your present abilities."},
            3: {"task": "Success Reinforcement Journaling", "minutes": 8, "desc": "Record 3 specific instances this week where you communicated fluently under mild pressure."},
            4: {"task": "Deliver Talk in Challenging Setting", "minutes": 12, "desc": "Present in an unfamiliar room or standing before unfamiliar peers to break environmental fear associations."},
            5: {"task": "6-Minute Full Presentation Run", "minutes": 15, "desc": "Deliver full presentation with complete narrative ownership and positive self-talk."},
            6: {"task": "Empowerment Milestone Audit", "minutes": 8, "desc": "Acknowledge the permanent shift from past avoidance to active public speaking competence."},
            7: {"task": "Cycle 2 Progress Reassessment", "minutes": 6, "desc": "Complete the follow-up evaluation to measure reduction and unlock Tier 3 Mastery."}
        }
    },
    "Social Pressure": {
        "title": "Spotlight Decoupling & Peer Authority (Application)",
        "tasks": {
            1: {"task": "The 'Value-Giver' Mindset Shift", "minutes": 8, "desc": "Shift spotlight: Focus 100% on how your information solves a problem for your peers rather than on yourself."},
            2: {"task": "3-Minute Unflinching Delivery Drill", "minutes": 10, "desc": "Present 3 minutes to 3 skeptical peers with instructions to maintain neutral, unsmiling expressions."},
            3: {"task": "Handling Neutral & Distracted Gaze", "minutes": 9, "desc": "Deliver while audience members look at phones or take notes without losing momentum or confidence."},
            4: {"task": "Deliver Talk to a Group of 4 Peers", "minutes": 12, "desc": "Present 4 minutes in a classroom or seminar room setting to multiple peers."},
            5: {"task": "6-Minute Interactive Group Presentation", "minutes": 15, "desc": "Deliver with direct eye contact to every person in the room at least twice."},
            6: {"task": "Peer Perception Reality Check", "minutes": 8, "desc": "Ask peers what they remembered: observe that they remember your key points, not your nervous moments."},
            7: {"task": "Cycle 2 Progress Reassessment", "minutes": 6, "desc": "Complete the follow-up evaluation to measure reduction and unlock Tier 3 Mastery."}
        }
    },
    "Academic Pressure": {
        "title": "Thesis Defense & Graded Presentation Mastery (Application)",
        "tasks": {
            1: {"task": "Anticipating 4 Rigorous Faculty Questions", "minutes": 10, "desc": "Identify 4 critical questions probing methodology, limitations, and findings; draft structured answers."},
            2: {"task": "The 'Acknowledge, Clarify, Answer' Q&A Sprint", "minutes": 10, "desc": "Practice: 'That is a critical point regarding X. Specifically, our methodology addresses this by Y.'"},
            3: {"task": "Slide Economy & Academic Density Balance", "minutes": 9, "desc": "Ensure every slide supports 1 primary thesis with rigorous evidence and zero visual clutter."},
            4: {"task": "Mock Academic Viva with Peer Questioner", "minutes": 12, "desc": "Deliver 4 minutes followed by 2 challenging, unscripted questions from a colleague."},
            5: {"task": "7-Minute Graded Presentation Simulation", "minutes": 16, "desc": "Deliver the complete academic talk under simulated examination conditions."},
            6: {"task": "Rubric Scoring Self-Audit", "minutes": 9, "desc": "Score your video against departmental assessment criteria: Content, Structure, Defense, Delivery."},
            7: {"task": "Cycle 2 Progress Reassessment", "minutes": 6, "desc": "Complete the follow-up evaluation to measure reduction and unlock Tier 3 Mastery."}
        }
    }
}

# TIER 3: ADVANCED MASTERY & STRESS INOCULATION (Cycle 3+)
# Focus: High cognitive load, surprise interruptions, hostile/skeptical Q&A, 5-10m unscripted presentations
TIER_3_CATALOG = {
    "Fear of Negative Evaluation": {
        "title": "Radical Stress Inoculation & Public Mastery (Mastery)",
        "tasks": {
            1: {"task": "Cold Opening Hook Delivery (No Notes)", "minutes": 10, "desc": "Deliver a dramatic, captivating 60-second opening hook with zero filler words or hesitation."},
            2: {"task": "Surprise Interruption Recovery Sprint", "minutes": 12, "desc": "Have a peer interrupt your talk mid-sentence; pause, smile, address the point, and pivot back smoothly."},
            3: {"task": "Unscripted Technical Defense (5 Minutes)", "minutes": 14, "desc": "Deliver 5 minutes explaining a complex topic using only a whiteboard or blank screen."},
            4: {"task": "Handling Skeptical Audience Q&A", "minutes": 15, "desc": "Answer 3 adversarial questions without defensiveness, maintaining calm executive presence."},
            5: {"task": "10-Minute Full Keynote Presentation", "minutes": 20, "desc": "Deliver complete 10-minute presentation under high-fidelity professional conference conditions."},
            6: {"task": "Mastery Video Dissection", "minutes": 12, "desc": "Analyze micro-expressions, posture shifts, and voice dynamics at 0.5x speed for elite refinement."},
            7: {"task": "Cycle 3 Mastery Milestone Reassessment", "minutes": 6, "desc": "Measure long-term anxiety extinction and celebrate permanent communication transformation."}
        }
    },
    "Physiological Symptoms": {
        "title": "Peak Arousal Mastery & Autonomic Equilibrium (Mastery)",
        "tasks": {
            1: {"task": "Acute Stress-Inoculated Speaking Run", "minutes": 12, "desc": "Do 2 minutes of intense aerobic exercise, then immediately deliver a complex 3-minute technical explanation."},
            2: {"task": "Micro-Pause Somatic Reset Under Pressure", "minutes": 10, "desc": "Execute seamless 1-second diaphragmatic resets mid-speech without audience noticing."},
            3: {"task": "Unamplified Hall Projection Drill", "minutes": 12, "desc": "Project voice effortlessly across a large room using diaphragmatic breath support without vocal strain."},
            4: {"task": "Cold Opening Under Induced High Heart-Rate", "minutes": 14, "desc": "Deliver your presentation intro while deliberately embracing adrenaline as high performance fuel."},
            5: {"task": "10-Minute High-Stakes Public Simulation", "minutes": 20, "desc": "Deliver full presentation with rock-solid physical and autonomic composure."},
            6: {"task": "Biometric Recovery Self-Analysis", "minutes": 10, "desc": "Document how quickly heart rate and breathing return to baseline post-presentation."},
            7: {"task": "Cycle 3 Mastery Milestone Reassessment", "minutes": 6, "desc": "Measure long-term anxiety extinction and celebrate permanent communication transformation."}
        }
    }
}

# Default fallback for Tier 3 if factor not explicitly defined
for factor_name, cat in TIER_2_CATALOG.items():
    if factor_name not in TIER_3_CATALOG:
        TIER_3_CATALOG[factor_name] = {
            "title": f"Advanced Stress Inoculation & {factor_name} Mastery",
            "tasks": {
                1: {"task": f"Advanced {factor_name} Stress Rehearsal", "minutes": 10, "desc": "Execute complex communication drill under deliberate cognitive distractions."},
                2: {"task": "Unscripted 4-Minute Impromptu Mastery", "minutes": 12, "desc": "Speak continuously on random prompts without notes, demonstrating absolute verbal agility."},
                3: {"task": "Surprise Question Recovery Drill", "minutes": 12, "desc": "Handle tough unexpected audience challenges calmly and authoritative."},
                4: {"task": "Large Cohort Mock Presentation", "minutes": 15, "desc": "Present to 5+ peers or colleagues in a formal conference room setup."},
                5: {"task": "10-Minute Full Keynote Presentation Run", "minutes": 20, "desc": "Deliver complete presentation with masterclass vocal variety, eye contact, and pacing."},
                6: {"task": "Comprehensive Performance Audio/Video Audit", "minutes": 12, "desc": "Review metrics and benchmark against professional academic standards."},
                7: {"task": "Cycle 3 Mastery Milestone Reassessment", "minutes": 6, "desc": "Measure long-term anxiety extinction and celebrate permanent communication transformation."}
            }
        }

# =========================================================================
# REINFORCEMENT MICRO-DRILLS FOR STUBBORN / LIMITED IMPROVEMENT AREAS
# =========================================================================
REINFORCEMENT_DRILLS = {
    "Physiological Symptoms": {
        "title": "Targeted Somatic Reset & Hyperventilation De-escalation",
        "task": "Emergency Vagal Reset & Somatic Grounding Drill",
        "minutes": 8,
        "desc": "Because physiological symptoms showed limited reduction in your assessment, practice double nasal inhales followed by long 8-second pursed-lip exhales to stimulate the vagus nerve and down-regulate sympathetic heart rate spikes."
    },
    "Fear of Negative Evaluation": {
        "title": "Targeted Scrutiny Desensitization",
        "task": "Intentional Imperfection & Flub Recovery Practice",
        "minutes": 9,
        "desc": "Because audience evaluation fear remains elevated, intentionally deliver a sentence with a minor stutter or pause, smile calmly, and continue speaking to desensitize peer judgment fear."
    },
    "Lack of Preparation": {
        "title": "Targeted Modular Memory Blueprint",
        "task": "Emergency 60-Second Modular Speech Reconstruction",
        "minutes": 10,
        "desc": "Because preparation anxiety persists, reconstruct your 3 core speech pillars from memory onto a single index card without looking at reference materials."
    },
    "Low Self-Confidence": {
        "title": "Targeted Competence & High-Status Physicality",
        "task": "Competence Anchor & Unflinching Assertion Sprint",
        "minutes": 8,
        "desc": "Because self-confidence showed limited improvement, hold a 2-minute power posture and deliver 5 definitive assertions with downward vocal inflection."
    },
    "Communication Skills": {
        "title": "Targeted Vocal Cadence & Metronome Pacing",
        "task": "Strict 120 WPM Pacing & Filler Elimination Sprint",
        "minutes": 9,
        "desc": "Because delivery hesitation persists, speak for 3 minutes to a metronome beat, replacing every impulse to say 'um' or 'uh' with a silent 2-second breath."
    },
    "Social Pressure": {
        "title": "Targeted Spotlight Decoupling",
        "task": "Audience Empathy Value-Transfer Drill",
        "minutes": 8,
        "desc": "Because social scrutiny remains high, practice shifting 100% of your cognitive focus onto delivering one practical benefit to your audience."
    },
    "Academic Pressure": {
        "title": "Targeted Rubric Deconstruction",
        "task": "Defensive Academic Q&A Blueprint",
        "minutes": 10,
        "desc": "Because grade anxiety persists, map your content directly to departmental evaluation criteria, focusing on clarity of methodology over performance perfection."
    },
    "Previous Negative Experience": {
        "title": "Targeted Memory Extinction",
        "task": "Narrative Decoupling & Positive Milestone Anchoring",
        "minutes": 8,
        "desc": "Because memories of past speaking incidents continue to trigger apprehension, write down how today's skills fundamentally protect you from past outcomes."
    }
}

# =========================================================================
# EVALUATION & ADAPTIVE CYCLE GENERATION ENGINE
# =========================================================================

def evaluate_cycle_progress(
    initial_assessment: Any,
    latest_assessment: Any,
    initial_factors: List[Any],
    latest_factors: List[Any]
) -> Dict[str, Any]:
    """
    Compares the student's initial baseline assessment with their latest follow-up assessment.
    Calculates overall score delta, percentage improvement, factor-level breakdowns,
    and identifies stubborn areas where improvement was limited.
    """
    initial_score = round(initial_assessment.anxiety_score, 1)
    latest_score = round(latest_assessment.anxiety_score, 1)
    score_change = round(initial_score - latest_score, 1)
    pct_reduction = round((score_change / initial_score * 100.0), 1) if initial_score > 0 else 0.0

    init_map = {f.factor_name: f.score for f in initial_factors}
    latest_map = {f.factor_name: f.score for f in latest_factors}

    factor_breakdown = []
    improved_factors = []
    stubborn_factors = []

    all_factors = [
        "Fear of Negative Evaluation", "Low Self-Confidence", "Previous Negative Experience",
        "Lack of Preparation", "Communication Skills", "Physiological Symptoms",
        "Social Pressure", "Academic Pressure"
    ]

    for fname in all_factors:
        init_f = round(init_map.get(fname, 0.0), 1)
        late_f = round(latest_map.get(fname, init_f), 1)
        delta = round(init_f - late_f, 1)
        
        # Categorize factor progress
        if delta >= 12.0:
            status = "Significant Improvement"
            improved_factors.append({"factor_name": fname, "delta": delta, "current_score": late_f})
        elif delta >= 5.0:
            status = "Moderate Progress"
            improved_factors.append({"factor_name": fname, "delta": delta, "current_score": late_f})
        else:
            status = "Limited Improvement (Needs Attention)"
            stubborn_factors.append({"factor_name": fname, "delta": delta, "current_score": late_f})

        factor_breakdown.append({
            "factor_name": fname,
            "initial_score": init_f,
            "latest_score": late_f,
            "delta": delta,
            "status": status
        })

    # Sort stubborn factors by current highest severity
    stubborn_factors.sort(key=lambda x: x["current_score"], reverse=True)
    improved_factors.sort(key=lambda x: x["delta"], reverse=True)

    interpretation = (
        f"Overall public speaking anxiety dropped by {score_change:+0.1f} points ({pct_reduction}% reduction). "
        f"{len(improved_factors)} dimensions showed noticeable progress, while "
        f"{len(stubborn_factors)} dimensions require targeted reinforcement."
    )

    return {
        "initial_score": initial_score,
        "initial_level": initial_assessment.anxiety_level,
        "latest_score": latest_score,
        "latest_level": latest_assessment.anxiety_level,
        "score_change": score_change,
        "pct_reduction": pct_reduction,
        "factor_breakdown": factor_breakdown,
        "improved_factors": improved_factors,
        "stubborn_factors": stubborn_factors,
        "interpretation": interpretation
    }


def generate_adaptive_cycle_plan(
    top_factors: List[Dict[str, Any]],
    cycle_number: int = 1,
    evaluation_data: Optional[Dict[str, Any]] = None,
    previous_tasks: Optional[List[str]] = None
) -> Dict[str, Any]:
    """
    Dynamically constructs a personalized 7-Day Speaking Improvement Plan for a specific cycle.
    - Escalates difficulty (Cycle 1 = Foundation Tier 1, Cycle 2 = Application Tier 2, Cycle 3+ = Mastery Tier 3).
    - Prevents repeating previous exercises.
    - Injects targeted reinforcement drills if improvement was limited on stubborn factors.
    """
    previous_tasks = previous_tasks or []
    
    # 1. Determine Difficulty Level & Target Catalog
    if cycle_number == 1:
        difficulty_level = "Foundation (Tier 1)"
        catalog = TIER_1_CATALOG
    elif cycle_number == 2:
        difficulty_level = "Application & Challenge (Tier 2)"
        catalog = TIER_2_CATALOG
    else:
        difficulty_level = "Mastery & Stress Inoculation (Tier 3)"
        catalog = TIER_3_CATALOG

    # 2. Extract Lead & Secondary Factors from current assessment results
    lead_factor = top_factors[0]["factor_name"] if top_factors else "Fear of Negative Evaluation"
    secondary_factor = top_factors[1]["factor_name"] if len(top_factors) > 1 else "Low Self-Confidence"

    lead_data = catalog.get(lead_factor, catalog.get("Fear of Negative Evaluation", TIER_1_CATALOG["Fear of Negative Evaluation"]))
    sec_data = catalog.get(secondary_factor, catalog.get("Low Self-Confidence", TIER_1_CATALOG["Low Self-Confidence"]))

    # 3. Check for Stubborn Factors needing Targeted Reinforcement
    reinforcement_drills = []
    has_reinforcement = False
    stubborn_names = []
    
    if evaluation_data and evaluation_data.get("stubborn_factors"):
        stubborn_list = evaluation_data["stubborn_factors"]
        for sf in stubborn_list[:2]:  # Focus on top 2 stubborn areas
            fname = sf["factor_name"]
            stubborn_names.append(fname)
            if fname in REINFORCEMENT_DRILLS:
                r_item = REINFORCEMENT_DRILLS[fname]
                reinforcement_drills.append({
                    "factor_name": fname,
                    "title": r_item["title"],
                    "task": r_item["task"],
                    "duration_minutes": r_item["minutes"],
                    "description": r_item["desc"]
                })
        if reinforcement_drills:
            has_reinforcement = True

    # 4. Construct 7 Days with progressive difficulty & non-repeating exercises
    days = []

    # DAY 1: Grounding / Reinforcement Start
    if has_reinforcement and len(reinforcement_drills) > 0:
        r_item = reinforcement_drills[0]
        days.append({
            "day_number": 1,
            "title": f"Day 1: Targeted Reinforcement ({r_item['factor_name']})",
            "task": r_item["task"],
            "duration_minutes": r_item["duration_minutes"],
            "difficulty": difficulty_level.split(" ")[0],
            "target_factor": r_item["factor_name"],
            "is_reinforcement": True,
            "description": r_item["description"],
            "completed": False
        })
    else:
        t1 = lead_data["tasks"].get(1, {"task": "Core Vocal & Grounding Calibration", "minutes": 6, "desc": "Establish baseline calmness."})
        days.append({
            "day_number": 1,
            "title": f"Day 1: Grounding & Reset ({lead_factor})",
            "task": t1["task"],
            "duration_minutes": t1["minutes"],
            "difficulty": difficulty_level.split(" ")[0],
            "target_factor": lead_factor,
            "is_reinforcement": False,
            "description": t1["desc"],
            "completed": False
        })

    # DAY 2: Structural Skill Development (Secondary Factor)
    t2 = sec_data["tasks"].get(2, sec_data["tasks"].get(1, {"task": "Structure & Flow Development", "minutes": 8, "desc": "Organize talking points."}))
    days.append({
        "day_number": 2,
        "title": f"Day 2: Structural Preparation ({secondary_factor})",
        "task": t2["task"],
        "duration_minutes": t2["minutes"],
        "difficulty": difficulty_level.split(" ")[0],
        "target_factor": secondary_factor,
        "is_reinforcement": False,
        "description": t2["desc"],
        "completed": False
    })

    # DAY 3: Root-Cause Targeted Exposure
    if has_reinforcement and len(reinforcement_drills) > 1:
        r_item = reinforcement_drills[1]
        days.append({
            "day_number": 3,
            "title": f"Day 3: Targeted Reinforcement ({r_item['factor_name']})",
            "task": r_item["task"],
            "duration_minutes": r_item["duration_minutes"],
            "difficulty": difficulty_level.split(" ")[0],
            "target_factor": r_item["factor_name"],
            "is_reinforcement": True,
            "description": r_item["description"],
            "completed": False
        })
    else:
        t3 = lead_data["tasks"].get(3, lead_data["tasks"].get(2, {"task": "Targeted Desensitization Drill", "minutes": 8, "desc": "Neutralize speaking triggers."}))
        days.append({
            "day_number": 3,
            "title": f"Day 3: Targeted Exposure ({lead_factor})",
            "task": t3["task"],
            "duration_minutes": t3["minutes"],
            "difficulty": difficulty_level.split(" ")[0],
            "target_factor": lead_factor,
            "is_reinforcement": False,
            "description": t3["desc"],
            "completed": False
        })

    # DAY 4: Social / Peer Exposure Challenge
    t4 = lead_data["tasks"].get(4, {"task": "Live Peer Rehearsal", "minutes": 10, "desc": "Deliver to an audience."})
    days.append({
        "day_number": 4,
        "title": f"Day 4: Controlled Exposure ({lead_factor})",
        "task": t4["task"],
        "duration_minutes": t4["minutes"],
        "difficulty": difficulty_level.split(" ")[0],
        "target_factor": lead_factor,
        "is_reinforcement": False,
        "description": t4["desc"],
        "completed": False
    })

    # DAY 5: Timed Rehearsal Under Stress
    t5 = lead_data["tasks"].get(5, {"task": "Full Timed Speech Simulation", "minutes": 15, "desc": "Rehearse under real clock constraints."})
    days.append({
        "day_number": 5,
        "title": f"Day 5: Timed Performance Sprint",
        "task": t5["task"],
        "duration_minutes": t5["minutes"],
        "difficulty": difficulty_level.split(" ")[0],
        "target_factor": lead_factor,
        "is_reinforcement": False,
        "description": t5["desc"],
        "completed": False
    })

    # DAY 6: Self-Critique & Video Analysis
    t6 = lead_data["tasks"].get(6, {"task": "Objective Video Audit", "minutes": 10, "desc": "Review body language and pacing."})
    days.append({
        "day_number": 6,
        "title": f"Day 6: Video/Audio Performance Review",
        "task": t6["task"],
        "duration_minutes": t6["minutes"],
        "difficulty": difficulty_level.split(" ")[0],
        "target_factor": lead_factor,
        "is_reinforcement": False,
        "description": t6["desc"],
        "completed": False
    })

    # DAY 7: Reassessment & Next Cycle Milestone
    days.append({
        "day_number": 7,
        "title": f"Day 7: Cycle {cycle_number} Milestone Reassessment",
        "task": f"Complete Follow-Up Anxiety Reassessment (Cycle {cycle_number})",
        "duration_minutes": 6,
        "difficulty": difficulty_level.split(" ")[0],
        "target_factor": "Multi-Factor Synthesis",
        "is_reinforcement": False,
        "description": f"Retake the 8-factor assessment to quantify progress and unlock Cycle {cycle_number + 1}.",
        "completed": False
    })

    plan_title = f"Cycle {cycle_number}: 7-Day {difficulty_level.split(' ')[0]} Speaking Plan ({lead_factor} Focus)"

    return {
        "cycle_number": cycle_number,
        "difficulty_level": difficulty_level,
        "plan_title": plan_title,
        "lead_factor": lead_factor,
        "secondary_factor": secondary_factor,
        "has_reinforcement": has_reinforcement,
        "stubborn_factors": stubborn_names,
        "reinforcement_drills": reinforcement_drills,
        "evaluation_summary": evaluation_data,
        "days": days
    }


def generate_personalized_intervention_plan(top_factors: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Backward-compatible wrapper for initial assessment submission (defaults to Cycle 1 Foundation).
    """
    return generate_adaptive_cycle_plan(top_factors, cycle_number=1)
