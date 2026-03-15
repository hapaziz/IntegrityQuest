import tkinter as tk
from tkinter import font as tkfont

# ── Colour palette (warm + accents) ──────────────────────────
BG         = "#FFF8F0"
PANEL_BG   = "#FFFFFF"
HEADER_BG  = "#FF7043"
HEADER_FG  = "#FFFFFF"
ACCENT     = "#FF7043"
ACCENT_HOV = "#E64A19"
BTN_FG     = "#FFFFFF"
BODY_FG    = "#3E2723"
CONSEQ_BG  = "#FFF3E0"
CONSEQ_FG  = "#BF360C"
SCORE_HIGH = "#2E7D32"
SCORE_MED  = "#F57F17"
SCORE_LOW  = "#C62828"
DIVIDER    = "#FFCCBC"

# ── Scenario tree ─────────────────────────────────────────────
NODES = {}

# ════════════════════════════════════════════════════════
# LEVEL 1
# ════════════════════════════════════════════════════════
NODES["start"] = {
    "consequence": "",
    "scene": (
        "It is Monday morning. Your best friend Jordan texts you:\n\n"
        "'Dude, I totally forgot the history test is TODAY. Can you just text "
        "me a few answers while we are taking it? Nobody will notice. "
        "We have been friends forever -- please?'\n\n"
        "You studied hard all weekend. Jordan did not.\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Ignore the text and take the test honestly.",            "L1_A", 30),
        ("Reply: 'I cannot do that, but let us study at lunch.'",  "L1_B", 25),
        ("Sneak a few answers -- Jordan is your best friend.",     "L1_C",  5),
        ("Say yes, but send wrong answers to protect yourself.",   "L1_D",  0),
    ],
}

# ════════════════════════════════════════════════════════
# LEVEL 2
# ════════════════════════════════════════════════════════
NODES["L1_A"] = {
    "consequence": (
        "You kept your focus and aced the test. Jordan failed, but no one got "
        "caught cheating. Jordan is upset with you at lunch."
    ),
    "scene": (
        "Jordan confronts you angrily:\n\n"
        "'I thought you were my friend! You could have helped me.'\n\n"
        "Other friends are watching. What do you say?"
    ),
    "choices": [
        ("'Cheating would have hurt both of us. I care about you too much for that.'", "L2_A", 30),
        ("'I am sorry -- maybe I could have handled it better. Let us talk later.'",   "L2_B", 20),
        ("Say nothing and walk away, embarrassed.",                                    "L2_C", 10),
    ],
}

NODES["L1_B"] = {
    "consequence": (
        "You offered real support instead of cheating. Jordan appreciated it "
        "-- you studied together at lunch, but Jordan still did not do well on the test."
    ),
    "scene": (
        "Your teacher, Ms. Rivera, pulls you aside after class. She noticed "
        "your offer to help Jordan and says:\n\n"
        "'I am considering recommending you for the school Peer Mentor program. "
        "But first -- did you share any answers with Jordan during the test?'\n\n"
        "What do you say?"
    ),
    "choices": [
        ("'No, I did not. I made sure to keep my paper covered.'",                        "L2_D", 30),
        ("'No -- but I want to be honest: I was tempted because Jordan is my friend.'",   "L2_E", 35),
    ],
}

NODES["L1_C"] = {
    "consequence": (
        "You slipped Jordan a few answers. A classmate sitting nearby saw it "
        "happen. You both finished the test, but you feel sick walking out."
    ),
    "scene": (
        "The classmate who saw you -- Priya -- stops you in the hallway.\n\n"
        "'I saw what you did,' she says quietly. 'I have not told anyone yet. "
        "But I think you should.'\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Go to Ms. Rivera and confess before Priya says anything.",   "L2_F", 25),
        ("Ask Priya to stay quiet and promise it will not happen again.", "L2_G", 10),
        ("Deny it and hope Priya stays silent.",                       "L2_H",  0),
    ],
}

NODES["L1_D"] = {
    "consequence": (
        "You sent Jordan fake answers to protect yourself. Jordan used them "
        "and got several wrong. When Jordan realises, trust is broken immediately."
    ),
    "scene": (
        "Jordan is furious:\n\n"
        "'You LIED to me! I thought you were helping!'\n\n"
        "The confrontation draws attention. A teacher is walking over.\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Come clean to Jordan AND the teacher about everything.",              "L2_I", 15),
        ("Whisper to Jordan: 'I am so sorry -- I panicked. Please forgive me.'", "L2_J",  8),
        ("Deny everything to the teacher.",                                     "L2_K",  0),
    ],
}

# ════════════════════════════════════════════════════════
# LEVEL 3
# ════════════════════════════════════════════════════════
NODES["L2_A"] = {
    "consequence": (
        "Your honest words landed powerfully. Some friends nodded in respect. "
        "Jordan walked away quietly -- hurt, but you could tell they heard you."
    ),
    "scene": (
        "Later that week, you overhear two classmates planning to steal the "
        "answer key from Ms. Rivera's desk before the makeup exam. "
        "They do not know you heard them.\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Report it to Ms. Rivera immediately.",                             "L3_A", 30),
        ("Confront the two classmates directly and urge them not to do it.", "L3_B", 25),
        ("Say nothing -- it is not your problem.",                          "L3_C",  5),
    ],
}

NODES["L2_B"] = {
    "consequence": (
        "Your calm response defused the situation. Jordan cooled down "
        "and you agreed to talk after school."
    ),
    "scene": (
        "After school, Jordan apologises: 'I know you were right. I just did not "
        "want to fail. Will you help me study for the makeup test?'\n\n"
        "You have a big project due tomorrow that you have not started.\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Help Jordan study, even if your project suffers.",                        "L3_D", 15),
        ("'I want to help, but I need to work on my project. Can we study Saturday?'", "L3_E", 30),
        ("Make excuses and avoid the commitment entirely.",                         "L3_F",  5),
    ],
}

NODES["L2_C"] = {
    "consequence": (
        "You walked away. Jordan felt abandoned. The awkwardness lingered all week."
    ),
    "scene": (
        "A week later, Jordan asks you to write a peer recommendation letter "
        "for a scholarship. Jordan says:\n\n"
        "'You know me better than anyone. Just make me sound really good -- "
        "even if you stretch the truth a little.'\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Write an honest letter highlighting Jordan's real strengths.",        "L3_G", 30),
        ("Decline -- explain you are not comfortable exaggerating.",            "L3_H", 25),
        ("Write the letter with some exaggerations -- you owe Jordan one.",    "L3_I",  5),
    ],
}

NODES["L2_D"] = {
    "consequence": (
        "Ms. Rivera believed you and offered you the Peer Mentor role. You accepted."
    ),
    "scene": (
        "As a new Peer Mentor, you are reviewing a younger student's essay. "
        "You realise it has been copied almost word-for-word from a website. "
        "The student looks up nervously.\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Talk to the student privately first, then report it if they do not fix it.", "L3_J", 30),
        ("Report it to the teacher immediately without talking to the student.",       "L3_K", 20),
        ("Let it slide -- you do not want to get someone in trouble.",                "L3_L",  5),
    ],
}

NODES["L2_E"] = {
    "consequence": (
        "Your honesty about the temptation impressed Ms. Rivera deeply. "
        "'That kind of self-awareness is exactly what a mentor needs.' "
        "You got the role."
    ),
    "scene": (
        "At a peer mentoring session, a student asks:\n\n"
        "'Have you ever been tempted to cheat?'\n\n"
        "Other students are listening. What do you say?"
    ),
    "choices": [
        ("Share your honest experience -- temptation, choice, and what you learned.",     "L3_J", 35),
        ("'No, never' -- you do not want to look bad in front of the group.",             "L3_K",  5),
        ("Redirect: 'What matters is what you do when tempted. Let us talk about that.'", "L3_J", 30),
    ],
}

NODES["L2_F"] = {
    "consequence": (
        "You confessed before being reported. Ms. Rivera was disappointed but "
        "respected your courage. You received a zero on the test but avoided suspension."
    ),
    "scene": (
        "Jordan finds out you confessed -- and that Jordan now has to retake "
        "the test with extra scrutiny.\n\n"
        "'Why did you tell her?' Jordan demands. 'Now I am in MORE trouble.'\n\n"
        "How do you respond?"
    ),
    "choices": [
        ("'Because it was wrong, and I was not willing to hide it. I am sorry for putting you in that spot.'", "L3_M", 30),
        ("Apologise and agree that confessing was the wrong call.",                                            "L3_N",  5),
        ("'I did what I had to do. I hope you understand eventually.'",                                        "L3_M", 25),
    ],
}

NODES["L2_G"] = {
    "consequence": (
        "Priya agreed to stay quiet -- for now. But guilt is eating at you "
        "and the situation feels fragile."
    ),
    "scene": (
        "Two days later, Priya changes her mind:\n\n"
        "'I cannot keep covering for you. It is not fair to the class. "
        "I am telling Ms. Rivera unless you do -- you have 24 hours.'\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Go to Ms. Rivera yourself before Priya does.",         "L3_M", 20),
        ("Try to convince Priya one more time to stay silent.",  "L3_N",  5),
    ],
}

NODES["L2_H"] = {
    "consequence": (
        "You denied it. Priya reported the incident. Ms. Rivera is investigating. "
        "You are called to the office."
    ),
    "scene": (
        "The vice principal asks you directly:\n\n"
        "'Did you pass answers to Jordan during the test? A witness says you did.'\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Confess the truth, finally.",    "L3_O", 15),
        ("Continue to deny everything.",   "L3_P",  0),
    ],
}

NODES["L2_I"] = {
    "consequence": (
        "You came clean. It was hard. There were consequences -- but both you "
        "and Jordan were given a path forward through honesty."
    ),
    "scene": (
        "Your parents are called in. Your dad says quietly:\n\n"
        "'I am proud that you told the truth when it mattered.'\n\n"
        "The school counsellor asks if you would be willing to share your "
        "experience at a student integrity assembly.\n\n"
        "What do you say?"
    ),
    "choices": [
        ("'Yes -- if my story helps someone else, it is worth it.'",  "L3_Q", 30),
        ("'I am not ready for that yet, but maybe someday.'",          "L3_R", 20),
        ("'No. I just want to move on and forget this happened.'",     "L3_S", 10),
    ],
}

NODES["L2_J"] = {
    "consequence": (
        "Jordan accepted your apology. The teacher did not hear the exchange. "
        "The moment passed -- but the dishonesty is still unaddressed."
    ),
    "scene": (
        "That night you cannot sleep. You know what you did was wrong -- "
        "you cheated AND deliberately gave wrong answers. You open your laptop.\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Write an email to Ms. Rivera confessing everything.",           "L3_Q", 25),
        ("Write in your journal -- process privately, then move forward.", "L3_R", 15),
        ("Close the laptop. Decide to let it go.",                        "L3_S",  5),
    ],
}

NODES["L2_K"] = {
    "consequence": (
        "You denied everything to the teacher. Jordan heard you. Now Jordan "
        "thinks you are willing to throw them under the bus to save yourself."
    ),
    "scene": (
        "Jordan stops talking to you entirely. A month later, Jordan posts "
        "something vague on social media about fake friends.\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Reach out privately: 'I am sorry. I handled everything wrong. Can we talk?'", "L3_S", 15),
        ("Post a vague reply defending yourself.",                                       "L3_P",  0),
        ("Say nothing and accept the friendship is over.",                               "L3_P",  5),
    ],
}

# ════════════════════════════════════════════════════════
# LEVEL 4
# ════════════════════════════════════════════════════════
NODES["L3_A"] = {
    "consequence": "You reported the plan. The answer key was secured. Your discretion was noted by staff.",
    "scene": (
        "You are nominated for a student leadership award. A rumour spreads "
        "that you only won because you reported classmates.\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Address it calmly: 'I reported something that was not right. I would do it again.'", "L4_A", 30),
        ("Ignore the rumour -- your actions speak for themselves.",                             "L4_B", 25),
        ("Deny you had anything to do with it to stop the gossip.",                            "L4_C",  5),
    ],
}

NODES["L3_B"] = {
    "consequence": "The classmates backed down. One later thanked you privately for steering them right.",
    "scene": (
        "That classmate asks you to keep the whole thing between you two: "
        "'If it gets out, I will get in trouble even though I did not do it.'\n\n"
        "What do you say?"
    ),
    "choices": [
        ("'I already flagged the risk to Ms. Rivera -- but I kept your names out of it.'", "L4_A", 25),
        ("'Of course -- your secret is safe with me.'",                                    "L4_B", 15),
    ],
}

NODES["L3_C"] = {
    "consequence": "You said nothing. The answer key was stolen. The whole class had to retake the exam.",
    "scene": (
        "The vice principal interviews every student. She asks you directly:\n\n"
        "'Did you hear or see anything unusual before the exam?'\n\n"
        "What do you say?"
    ),
    "choices": [
        ("Tell the truth -- you overheard the plan but did not act on it.", "L4_C", 15),
        ("'I did not notice anything.'",                                    "L4_D",  0),
    ],
}

NODES["L3_D"] = {
    "consequence": "You stayed to help Jordan but stayed up all night -- your project earned a C.",
    "scene": (
        "Your teacher asks if everything is okay. You are tempted to make up an excuse.\n\n"
        "What do you say?"
    ),
    "choices": [
        ("'I chose to help a friend and my project suffered. That is on me.'", "L4_E", 30),
        ("Make up an excuse about being sick.",                                "L4_D",  5),
    ],
}

NODES["L3_E"] = {
    "consequence": "You set an honest boundary. Jordan respected it. You both studied Saturday -- Jordan passed the makeup test.",
    "scene": (
        "Jordan tells others: 'They helped me the RIGHT way.' "
        "You are asked to lead a study group for the final exam.\n\n"
        "How do you run it?"
    ),
    "choices": [
        ("Run it honestly -- no sharing of test questions, real collaborative learning.", "L4_E", 35),
        ("Quietly allow students to share likely exam questions -- it helps everyone.",   "L4_F", 10),
    ],
}

NODES["L3_F"] = {
    "consequence": "You avoided the commitment. Jordan was left disappointed and the friendship cooled.",
    "scene": (
        "Months later, Jordan fails the class entirely and has to repeat it. "
        "Jordan messages you:\n\n"
        "'I really could have used your help back then.'\n\n"
        "What do you reply?"
    ),
    "choices": [
        ("'I am sorry I was not there for you. I should have handled it differently.'", "L4_F", 20),
        ("'I had my own stuff going on. I hope you do better this time.'",              "L4_G",  5),
        ("Leave the message on read.",                                                  "L4_G",  0),
    ],
}

NODES["L3_G"] = {
    "consequence": "You wrote an honest letter. Jordan did not get the scholarship, but appreciated your integrity.",
    "scene": (
        "Jordan finds out the letter was honest -- not exaggerated. Jordan is "
        "upset at first, then says: 'Actually -- thanks for being real with me.'\n\n"
        "A teacher later asks if you would be willing to mentor other students "
        "on academic integrity.\n\n"
        "What do you say?"
    ),
    "choices": [
        ("Accept eagerly -- you believe in the cause.",                              "L4_A", 35),
        ("Accept with some hesitation -- you are not sure you are the right person.", "L4_B", 20),
        ("Decline -- you just want to focus on your own work.",                      "L4_C",  5),
    ],
}

NODES["L3_H"] = {
    "consequence": "You declined to write the letter. Jordan was disappointed but understood your reasoning.",
    "scene": (
        "Jordan applies for the scholarship without a peer letter. A different "
        "student wins. Jordan tells you:\n\n"
        "'I wish you had just written something -- even a little stretched.'\n\n"
        "How do you respond?"
    ),
    "choices": [
        ("'A dishonest letter would not have truly helped you. I am sorry it did not work out.'", "L4_B", 30),
        ("Start to question whether you made the right call.",                                    "L4_F", 10),
    ],
}

NODES["L3_I"] = {
    "consequence": "You exaggerated the letter. Jordan got the scholarship -- but you feel uneasy about what you wrote.",
    "scene": (
        "Three months later you learn the scholarship foundation cross-checks "
        "peer letters. They have contacted your school about inconsistencies "
        "in Jordan's letter.\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Come forward and admit you exaggerated in the letter.", "L4_C", 15),
        ("Stay quiet and hope it goes away.",                     "L4_D",  0),
    ],
}

NODES["L3_J"] = {
    "consequence": "You handled the situation with empathy and honesty -- the student corrected their work and learned from the experience.",
    "scene": (
        "Word spreads: 'The peer mentor is actually fair -- they will help you, "
        "not just report you.' Other students start coming to you with integrity questions.\n\n"
        "A student asks: 'If I cite a source wrong by accident, is that cheating?'\n\n"
        "What do you say?"
    ),
    "choices": [
        ("Give a nuanced, honest explanation and show them how to cite correctly.", "L4_A", 35),
        ("'It depends. Talk to your teacher -- transparency is always safer.'",    "L4_B", 25),
        ("'Just fix it before you turn it in and do not worry about it.'",         "L4_F", 10),
    ],
}

NODES["L3_K"] = {
    "consequence": "The situation was handled, but students sense you only follow the rulebook.",
    "scene": (
        "A student tells you: 'I do not feel like I can come to you with real "
        "questions -- you seem like you just enforce rules.'\n\n"
        "How do you take this feedback?"
    ),
    "choices": [
        ("Reflect honestly and ask what you could do better.", "L4_B", 25),
        ("Dismiss it -- rules exist for a reason.",            "L4_G", 10),
    ],
}

NODES["L3_L"] = {
    "consequence": "You let it slide. The student turned in the plagiarised essay and received full marks.",
    "scene": (
        "Another student finds out and confronts you:\n\n"
        "'You knew and did nothing? That is not fair to the rest of us "
        "who actually did our work.'\n\n"
        "What do you say?"
    ),
    "choices": [
        ("Acknowledge the lapse and report the original incident now.", "L4_C", 15),
        ("Defend your choice -- it was not your place to get involved.", "L4_D",  0),
    ],
}

NODES["L3_M"] = {
    "consequence": "You stood by your decision with calm honesty. Jordan was angry for a while -- but later admitted you were right.",
    "scene": (
        "End of year. Jordan nominates you for the school Integrity Award. "
        "At the assembly, you are asked to say a few words.\n\n"
        "What do you say?"
    ),
    "choices": [
        ("Speak honestly about what you learned from the experience -- mistakes and all.", "L4_A", 35),
        ("Give a short, gracious thank-you and sit down.",                                "L4_B", 20),
        ("Deflect: 'Jordan deserves this more than I do.'",                               "L4_B", 15),
    ],
}

NODES["L3_N"] = {
    "consequence": "You tried to avoid the consequences again. The situation came out anyway -- and the cover-up made things worse.",
    "scene": (
        "Your parents are called in. They ask you directly:\n\n"
        "'Why did you not just come clean sooner?'\n\n"
        "What do you say?"
    ),
    "choices": [
        ("'I was scared. And I kept making it worse trying to protect myself.'", "L4_C", 20),
        ("Make excuses and deflect blame onto others.",                          "L4_D",  0),
    ],
}

NODES["L3_O"] = {
    "consequence": "You finally confessed. The consequences were serious but the vice principal noted your honesty.",
    "scene": (
        "The vice principal tells you: 'Coming clean when cornered still matters -- "
        "but it is not the same as coming clean voluntarily. Remember that.'\n\n"
        "She gives you a chance to write a reflection essay instead of serving "
        "a full suspension. Do you take it seriously?"
    ),
    "choices": [
        ("Write a deeply honest essay about what integrity means to you.", "L4_C", 25),
        ("Write something decent but mostly to get through the punishment.", "L4_D",  8),
    ],
}

NODES["L3_P"] = {
    "consequence": "You held the lie. The investigation concluded with disciplinary action and lasting damage to your reputation.",
    "scene": (
        "At the start of next year, a new student asks you for advice on "
        "handling a similar situation they are facing.\n\n"
        "What do you tell them?"
    ),
    "choices": [
        ("Share what you went through honestly -- 'Do not do what I did.'", "L4_C", 20),
        ("Give vague advice and change the subject.",                       "L4_D",  0),
    ],
}

NODES["L3_Q"] = {
    "consequence": "You chose to use your experience to help others -- and it resonated deeply with students at the assembly.",
    "scene": (
        "After the assembly, a student approaches you:\n\n"
        "'That took guts. I am dealing with something similar. Can I talk to you?'\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Make time for them right now -- this matters.",                              "L4_A", 35),
        ("'Of course -- let us find a time this week with a counsellor too.'",        "L4_A", 30),
        ("Suggest they talk to a teacher instead -- you do not feel qualified.",       "L4_B", 15),
    ],
}

NODES["L3_R"] = {
    "consequence": "You processed privately and moved forward -- quieter about it, but inwardly changed.",
    "scene": (
        "Months later, you read your old journal entry about this moment. "
        "You realise you have grown. A friend is now facing a similar choice.\n\n"
        "Do you share what you went through?"
    ),
    "choices": [
        ("Yes -- you tell them honestly what happened and what you learned.", "L4_B", 30),
        ("No -- it still feels too personal to share.",                       "L4_F", 15),
    ],
}

NODES["L3_S"] = {
    "consequence": "You tried to move on, but unresolved guilt showed up in small ways -- in how you treated others, in moments of avoidance.",
    "scene": (
        "A year later, a totally different situation: you find a wallet with "
        "cash in it near school. No ID -- just the money.\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Turn it in to the main office.",                     "L4_E", 30),
        ("Keep it -- no way to find the owner anyway.",        "L4_G",  0),
        ("Leave it where you found it -- not your problem.",   "L4_G",  5),
    ],
}

# ════════════════════════════════════════════════════════
# LEVEL 5
# ════════════════════════════════════════════════════════
NODES["L4_A"] = {
    "consequence": "Your consistent integrity has built real trust with teachers, peers, and yourself.",
    "scene": (
        "It is college application season. An online forum is sharing leaked "
        "essay prompts from a top university -- ones that match this year's "
        "application exactly.\n\n"
        "Using them would be nearly undetectable. Thousands of students have "
        "already downloaded the thread.\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Do not use them. Write your essay from scratch, on principle.",               "END_5", 40),
        ("Report the leak to the university's admissions office.",                      "END_5", 35),
        ("Use them -- everyone else is. You have worked too hard not to get in.",      "END_2", 10),
        ("Download them 'just to look' but commit to not using them in your essay.",   "END_3", 20),
    ],
}

NODES["L4_B"] = {
    "consequence": "You have shown integrity in most situations -- sometimes inconsistently, but with genuine growth.",
    "scene": (
        "College application season. An online forum is sharing leaked essay "
        "prompts from a top university.\n\n"
        "Your counsellor says: 'I have heard rumours about a leak. I trust "
        "you will do the right thing.'\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Write your own essay -- her trust matters more than any shortcut.", "END_4", 35),
        ("Use the prompts but write every word yourself -- is that really wrong?", "END_3", 18),
        ("Use them fully. You will never get caught.",                        "END_2", 10),
    ],
}

NODES["L4_C"] = {
    "consequence": "You faced consequences for earlier lapses but showed the ability to learn and correct course.",
    "scene": (
        "College applications. You are writing your personal essay. "
        "A classmate offers to share their essay -- which got them into a top "
        "school last year -- 'just for inspiration.'\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Decline -- your story has to be your own.",                               "END_4", 35),
        ("Read it for structure only, then write completely independently.",         "END_3", 20),
        ("Borrow some of their phrasing -- lightly enough that it will not show.",  "END_2", 10),
    ],
}

NODES["L4_D"] = {
    "consequence": "A pattern of avoidance and dishonesty has accumulated, leaving you in a difficult place.",
    "scene": (
        "College applications. You discover your transcript has an error -- "
        "it shows a higher GPA than you actually earned. The registrar has not "
        "caught it yet.\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Report the error to the registrar immediately.",                       "END_3", 35),
        ("Say nothing -- it is their mistake, not yours.",                       "END_1",  0),
        ("Mention it only after you have been accepted -- to be safe.",          "END_2", 10),
    ],
}

NODES["L4_E"] = {
    "consequence": "You have built a pattern of honest choices even when they cost you something personally.",
    "scene": (
        "College application season. A tech glitch lets you see another "
        "applicant's financial aid package at the same school you are applying to.\n\n"
        "You did not do anything wrong to see it -- it just appeared.\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Close it immediately and report the glitch to the school.",          "END_5", 40),
        ("Close it without reporting -- you did not exploit it.",              "END_4", 25),
        ("Note the figure to help calibrate your own negotiation.",            "END_2", 10),
    ],
}

NODES["L4_F"] = {
    "consequence": "Your path has been mixed -- moments of growth alongside moments of giving in.",
    "scene": (
        "College application season. A friend group chat is openly sharing "
        "answers to a required application questionnaire. Everyone is doing it.\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Write your own answers -- this is supposed to reflect YOU.",             "END_4", 35),
        ("Use the chat as inspiration but rewrite everything in your own voice.",  "END_3", 20),
        ("Copy the popular answers -- they must be good ones.",                    "END_1",  5),
    ],
}

NODES["L4_G"] = {
    "consequence": "Repeated choices away from integrity have left a mark -- on relationships, reputation, and self-image.",
    "scene": (
        "College application season. You are running out of time on your essay. "
        "An AI tool offers to write it for you -- the application explicitly "
        "states: 'All submissions must be the student's own work.'\n\n"
        "What do you do?"
    ),
    "choices": [
        ("Submit whatever you can write yourself -- even if it is imperfect.",      "END_3", 30),
        ("Use the AI but heavily rewrite it until it sounds like you.",             "END_2", 10),
        ("Submit the AI essay as-is. You are out of options.",                      "END_1",  0),
    ],
}

# ════════════════════════════════════════════════════════
# FINAL OUTCOMES
# ════════════════════════════════════════════════════════
NODES["END_1"] = {
    "consequence": "",
    "outcome_label": "Least Optimal",
    "outcome_color": "#C62828",
    "scene": (
        "A pattern of avoiding hard truths finally catches up with you. "
        "The dishonesty that felt like protection turned into a wall between "
        "you and the people -- and opportunities -- you cared about most."
    ),
    "choices": [],
}

NODES["END_2"] = {
    "consequence": "",
    "outcome_label": "Below Average",
    "outcome_color": "#E65100",
    "scene": (
        "You made some honest choices, but shortcuts and self-protection "
        "shaped too many of your decisions. You avoided the worst outcomes -- "
        "but you also left a trail of small compromises you will have to live with."
    ),
    "choices": [],
}

NODES["END_3"] = {
    "consequence": "",
    "outcome_label": "Average",
    "outcome_color": "#F57F17",
    "scene": (
        "You navigated most situations with reasonable care. You were not "
        "always fully honest, but you were not dishonest either. You are in a "
        "solid place -- with room to push yourself further toward the person you want to be."
    ),
    "choices": [],
}

NODES["END_4"] = {
    "consequence": "",
    "outcome_label": "Above Average",
    "outcome_color": "#2E7D32",
    "scene": (
        "You made genuinely strong choices in most situations, especially when "
        "integrity cost you something. People around you have noticed. "
        "You have built something real -- a reputation and a self-image you can be proud of."
    ),
    "choices": [],
}

NODES["END_5"] = {
    "consequence": "",
    "outcome_label": "Most Optimal",
    "outcome_color": "#1565C0",
    "scene": (
        "Across five levels of difficult, real-world choices, you consistently "
        "chose honesty, accountability, and courage -- even when no one was "
        "watching. That is the definition of integrity. "
        "The world needs more people who choose it."
    ),
    "choices": [],
}


# ─────────────────────────────────────────────────────────────
#  Score label helper
# ─────────────────────────────────────────────────────────────
def score_label(score):
    if score >= 150: return ("Exceptional",   SCORE_HIGH)
    if score >= 110: return ("Strong",        SCORE_HIGH)
    if score >=  70: return ("Moderate",      SCORE_MED)
    if score >=  40: return ("Developing",    SCORE_MED)
    return                   ("Needs Growth", SCORE_LOW)


# ─────────────────────────────────────────────────────────────
#  Main application
# ─────────────────────────────────────────────────────────────
class IntegrityQuestApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Integrity Quest")
        self.configure(bg=BG)
        self.resizable(True, True)
        self.minsize(680, 560)

        self.current_node_id = "start"
        self.history = []
        self.total_score = 0
        self.level = 1

        self.f_title   = tkfont.Font(family="Segoe UI", size=15, weight="bold")
        self.f_level   = tkfont.Font(family="Segoe UI", size=10, weight="bold")
        self.f_conseq  = tkfont.Font(family="Segoe UI", size=10, slant="italic")
        self.f_scene   = tkfont.Font(family="Segoe UI", size=11)
        self.f_btn     = tkfont.Font(family="Segoe UI", size=10, weight="bold")
        self.f_small   = tkfont.Font(family="Segoe UI", size=9)
        self.f_outcome = tkfont.Font(family="Segoe UI", size=13, weight="bold")
        self.f_analysis= tkfont.Font(family="Segoe UI", size=10)

        self._build_ui()
        self._render_node("start")

        self.update_idletasks()
        w, h = 800, 650
        x = (self.winfo_screenwidth()  - w) // 2
        y = (self.winfo_screenheight() - h) // 2
        self.geometry(f"{w}x{h}+{x}+{y}")

    def _build_ui(self):
        # Header
        self.header = tk.Frame(self, bg=HEADER_BG, pady=10)
        self.header.pack(fill="x")
        tk.Label(self.header, text="Integrity Quest",
                 font=self.f_title, bg=HEADER_BG, fg=HEADER_FG).pack()
        self.lbl_level = tk.Label(self.header, text="Level 1 of 5",
                                  font=self.f_level, bg=HEADER_BG, fg="#FFE0B2")
        self.lbl_level.pack()

        # Progress bar
        prog_frame = tk.Frame(self, bg=BG, pady=6)
        prog_frame.pack(fill="x", padx=20)
        self.prog_canvas = tk.Canvas(prog_frame, height=10, bg=DIVIDER,
                                     highlightthickness=0)
        self.prog_canvas.pack(fill="x")

        # Scrollable area
        outer = tk.Frame(self, bg=BG)
        outer.pack(fill="both", expand=True, padx=20, pady=(0, 10))

        self.canvas = tk.Canvas(outer, bg=BG, highlightthickness=0)
        scrollbar = tk.Scrollbar(outer, orient="vertical",
                                 command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.content_frame = tk.Frame(self.canvas, bg=BG)
        self.canvas_window = self.canvas.create_window(
            (0, 0), window=self.content_frame, anchor="nw")

        self.content_frame.bind("<Configure>", self._on_frame_configure)
        self.canvas.bind("<Configure>",        self._on_canvas_configure)
        self.canvas.bind_all("<MouseWheel>",   self._on_mousewheel)

    def _on_frame_configure(self, _):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas_configure(self, event):
        self.canvas.itemconfig(self.canvas_window, width=event.width)

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")

    # ── Render a node ─────────────────────────────────────────
    def _render_node(self, node_id):
        for w in self.content_frame.winfo_children():
            w.destroy()
        self.canvas.yview_moveto(0)

        node = NODES[node_id]
        self.current_node_id = node_id
        is_final = not node["choices"]

        # Update header
        if not is_final:
            self.lbl_level.config(text=f"Level {self.level} of 5")
            frac = (self.level - 1) / 5
        else:
            self.lbl_level.config(text="Final Outcome")
            frac = 1.0

        self.prog_canvas.update_idletasks()
        W = self.prog_canvas.winfo_width()
        self.prog_canvas.delete("all")
        self.prog_canvas.create_rectangle(0, 0, int(W * frac), 10,
                                          fill=ACCENT, outline="")

        # Consequence banner
        if node.get("consequence"):
            cf = tk.Frame(self.content_frame, bg=CONSEQ_BG,
                          padx=12, pady=8)
            cf.pack(fill="x", pady=(8, 4), padx=4)
            tk.Label(cf, text=node["consequence"], font=self.f_conseq,
                     bg=CONSEQ_BG, fg=CONSEQ_FG,
                     wraplength=700, justify="left").pack(anchor="w")

        if is_final:
            self._render_final(node)
            return

        # Scene card
        card = tk.Frame(self.content_frame, bg=PANEL_BG,
                        padx=16, pady=14)
        card.pack(fill="x", pady=(4, 10), padx=4)
        card.config(highlightbackground=DIVIDER, highlightthickness=1)
        tk.Label(card, text=node["scene"], font=self.f_scene,
                 bg=PANEL_BG, fg=BODY_FG,
                 wraplength=700, justify="left").pack(anchor="w")

        # Choice buttons
        tk.Label(self.content_frame, text="Choose your response:",
                 font=self.f_level, bg=BG, fg=ACCENT).pack(
                 anchor="w", pady=(0, 4), padx=4)

        for idx, (label, next_id, delta) in enumerate(node["choices"]):
            btn = tk.Button(
                self.content_frame,
                text=f"  {chr(65+idx)}.  {label}",
                font=self.f_btn,
                bg=ACCENT, fg=BTN_FG,
                activebackground=ACCENT_HOV, activeforeground=BTN_FG,
                relief="flat", bd=0, cursor="hand2",
                anchor="w", padx=14, pady=10,
                wraplength=700, justify="left",
                command=lambda nid=next_id, dl=delta, lbl=label:
                        self._make_choice(nid, dl, lbl)
            )
            btn.pack(fill="x", padx=4, pady=3)
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=ACCENT_HOV))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg=ACCENT))

    def _make_choice(self, next_id, delta, choice_text):
        self.history.append((self.current_node_id, choice_text, delta))
        self.total_score += delta
        if NODES[next_id]["choices"]:
            self.level += 1
        self._render_node(next_id)

    def _render_final(self, node):
        outcome_label = node.get("outcome_label", "Complete")
        outcome_color = node.get("outcome_color", ACCENT)

        # Outcome badge
        badge = tk.Frame(self.content_frame, bg=outcome_color, padx=20, pady=12)
        badge.pack(fill="x", padx=4, pady=(8, 6))
        tk.Label(badge, text=f"OUTCOME:  {outcome_label.upper()}",
                 font=self.f_outcome, bg=outcome_color, fg="white").pack()

        # Outcome description
        card = tk.Frame(self.content_frame, bg=PANEL_BG, padx=16, pady=14)
        card.pack(fill="x", padx=4, pady=(0, 10))
        card.config(highlightbackground=DIVIDER, highlightthickness=1)
        tk.Label(card, text=node["scene"], font=self.f_scene,
                 bg=PANEL_BG, fg=BODY_FG,
                 wraplength=700, justify="left").pack(anchor="w")

        # Score
        label_text, label_color = score_label(self.total_score)
        score_frame = tk.Frame(self.content_frame, bg=PANEL_BG, padx=16, pady=12)
        score_frame.pack(fill="x", padx=4, pady=(0, 6))
        score_frame.config(highlightbackground=DIVIDER, highlightthickness=1)

        tk.Label(score_frame, text="YOUR INTEGRITY SCORE",
                 font=self.f_level, bg=PANEL_BG, fg=BODY_FG).pack(anchor="w")
        tk.Label(score_frame,
                 text=f"{self.total_score} points  --  {label_text}",
                 font=self.f_outcome, bg=PANEL_BG, fg=label_color).pack(
                 anchor="w", pady=(2, 8))

        # Choice path
        tk.Label(score_frame, text="YOUR CHOICE PATH:",
                 font=self.f_level, bg=PANEL_BG, fg=BODY_FG).pack(
                 anchor="w", pady=(4, 4))

        for i, (nid, choice_text, delta) in enumerate(self.history):
            if delta >= 25:
                dot_color = SCORE_HIGH
            elif delta >= 10:
                dot_color = SCORE_MED
            else:
                dot_color = SCORE_LOW

            row = tk.Frame(score_frame, bg=PANEL_BG, pady=2)
            row.pack(fill="x")
            tk.Label(row, text="●", font=self.f_small,
                     bg=PANEL_BG, fg=dot_color).pack(side="left", padx=(0, 4))
            tk.Label(row, text=f"Level {i+1}:", font=self.f_level,
                     bg=PANEL_BG, fg=BODY_FG).pack(side="left", padx=(0, 4))
            tk.Label(row, text=choice_text, font=self.f_analysis,
                     bg=PANEL_BG, fg=BODY_FG,
                     wraplength=540, justify="left").pack(side="left")
            tk.Label(row, text=f"(+{delta})", font=self.f_small,
                     bg=PANEL_BG, fg=dot_color).pack(side="right")

        # Reflection
        reflections = {
            "END_1": (
                "Integrity is not about being perfect -- it is about being honest, "
                "especially when it is hard. Every choice you make shapes who you "
                "become. It is never too late to start choosing differently."
            ),
            "END_2": (
                "You showed some real moments of honesty, but shortcuts pulled "
                "you off course more than once. The good news: integrity is a "
                "practice, not a fixed trait. You can strengthen it starting now."
            ),
            "END_3": (
                "You navigated most situations with care. Integrity often lives "
                "in the grey areas -- and you thought things through. Keep pushing "
                "yourself toward full honesty, even when it is uncomfortable."
            ),
            "END_4": (
                "You made strong, principled choices -- often at a real cost to "
                "yourself. That is the hardest and most meaningful kind of "
                "integrity. The people around you are lucky to have someone like you."
            ),
            "END_5": (
                "You demonstrated genuine, consistent integrity across every level "
                "-- not because it was easy, but because you chose it anyway. "
                "That kind of character is rare and it makes the world genuinely better."
            ),
        }

        ref_text = reflections.get(self.current_node_id,
            "Every choice is a chance to practise integrity. Keep going.")

        ref_frame = tk.Frame(self.content_frame, bg=CONSEQ_BG, padx=16, pady=12)
        ref_frame.pack(fill="x", padx=4, pady=(4, 6))
        tk.Label(ref_frame, text="Reflection", font=self.f_level,
                 bg=CONSEQ_BG, fg=CONSEQ_FG).pack(anchor="w")
        tk.Label(ref_frame, text=ref_text, font=self.f_analysis,
                 bg=CONSEQ_BG, fg=BODY_FG,
                 wraplength=700, justify="left").pack(anchor="w", pady=(4, 0))

        # Play again button
        tk.Button(
            self.content_frame,
            text="Play Again",
            font=self.f_btn,
            bg=ACCENT, fg=BTN_FG,
            activebackground=ACCENT_HOV, activeforeground=BTN_FG,
            relief="flat", bd=0, cursor="hand2",
            padx=24, pady=10,
            command=self._restart
        ).pack(pady=14)

    def _restart(self):
        self.current_node_id = "start"
        self.history.clear()
        self.total_score = 0
        self.level = 1
        self._render_node("start")


if __name__ == "__main__":
    app = IntegrityQuestApp()
    app.mainloop()
