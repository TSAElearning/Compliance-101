"""
Compliance Route 101 - Puerto Rico edition: course content
------------------------------------------------------------------
Edit the text, questions and answers here. The map app (pr_compliance_map.py)
reads everything from this file.

Each agency is a simulated government building on the map. Clicking it opens
that agency's Learning Department: 3 short lessons + 2 knowledge-check
questions, then a badge.

PRODUCTION NOTE: agency names are used to set the scene of a training
simulation. The scenarios, policies, reporting channels and answers must be
reviewed and approved by subject-matter experts before release.
"""

COURSE = {
    "title": "Compliance Route 101",
    "subtitle": "Puerto Rico Agency Tour",
    "tagline": "Making responsible decisions at work",
    "intro": (
        "Explore a map of Puerto Rico. Each building represents a simulated "
        "government agency. Select one to enter its Learning Department, "
        "work through short lessons and a knowledge check, and earn the "
        "agency's badge. Visit all eight to earn your certificate."
    ),
    # Points: completing the lessons + each correct answer.
    "points_lessons": 40,
    "points_per_correct": 30,
    "levels": [
        (0, "Trainee Navigator"),
        (150, "Route Scout"),
        (350, "Checkpoint Specialist"),
        (550, "Compliance Pathfinder"),
        (750, "Integrity Guide"),
    ],
}

AGENCIES = [
    # ──────────────────────────────── 1 ────────────────────────────────
    {
        "id": "hacienda",
        "short": "Hacienda",
        "name": "Department of the Treasury",
        "spanish": "Departamento de Hacienda",
        "city": "San Juan",
        "lonlat": (-66.08, 18.43),
        "color": (22, 128, 74),
        "topic": "Financial Integrity & Accurate Records",
        "badge": "Ledger Guardian",
        "lessons": [
            {
                "title": "Every record tells a story",
                "text": "Invoices, timesheets, expense reports and payment approvals are official records. They must be complete, accurate and created when the activity happens: never back-dated, rounded up or \"fixed later\".",
                "tip": "If a record doesn't match what really happened, it isn't a paperwork issue. It's a compliance issue.",
            },
            {
                "title": "Separation of duties",
                "text": "No single person should request, approve and pay the same transaction. Splitting these steps protects public funds, and it protects you from suspicion if something goes wrong.",
                "tip": "Controls aren't a sign of distrust. They are how trust is earned.",
            },
            {
                "title": "Red flags in the numbers",
                "text": "Watch for purchases split to stay just under approval limits, payments to unfamiliar vendors, missing receipts, or pressure to \"move money\" before a deadline.",
                "tip": "Pause, ask and document. Then raise the concern through the right channel.",
            },
        ],
        "quiz": [
            {
                "q": "Your supervisor asks you to date a purchase order last month so it fits an old budget. What should you do?",
                "options": [
                    "Do it. The purchase was planned last month anyway.",
                    "Explain that records must show the real date, and raise the concern if the pressure continues.",
                    "Date it today but leave the amount blank.",
                    "Ask a coworker to sign it instead.",
                ],
                "answer": 1,
                "feedback": "Records must show what actually happened and when. Back-dating misrepresents the record, even when the intent seems harmless.",
            },
            {
                "q": "Which situation is a red flag for potential fraud?",
                "options": [
                    "A vendor invoice that matches the signed contract.",
                    "Several $4,900 purchases from one vendor when the approval limit is $5,000.",
                    "A receipt attached to a travel expense.",
                    "A payment approved by two different people.",
                ],
                "answer": 1,
                "feedback": "Splitting purchases to stay under an approval threshold is a classic way to get around controls.",
            },
        ],
    },
    # ──────────────────────────────── 2 ────────────────────────────────
    {
        "id": "etica",
        "short": "Ética",
        "name": "Office of Government Ethics",
        "spanish": "Oficina de Ética Gubernamental",
        "city": "Caguas",
        "lonlat": (-66.04, 18.23),
        "color": (122, 72, 170),
        "topic": "Conflicts of Interest",
        "badge": "Integrity Compass",
        "lessons": [
            {
                "title": "What is a conflict of interest?",
                "text": "A conflict of interest happens when a personal interest (family, friends, finances or outside work) could influence your official decisions, or look like it does.",
                "tip": "Conflicts are common. Hiding them is the problem.",
            },
            {
                "title": "Appearance matters",
                "text": "Even if you would act fairly, a situation that looks biased damages public trust. If a reasonable person could question your objectivity, treat it as a potential conflict.",
                "tip": "Ask yourself: how would this look in tomorrow's newspaper?",
            },
            {
                "title": "Disclose and step aside",
                "text": "The right move is usually simple: disclose the relationship early, follow your agency's disclosure process, and step away from the decision until you receive guidance.",
                "tip": "Disclosure protects the process and it protects you.",
            },
        ],
        "quiz": [
            {
                "q": "Your cousin's company submits a bid on a contract you are evaluating. What is the best first step?",
                "options": [
                    "Score the bid fairly and say nothing.",
                    "Disclose the relationship and ask to be removed from the evaluation.",
                    "Give the bid a lower score so you don't look biased.",
                    "Tell your cousin how the other bids compare.",
                ],
                "answer": 1,
                "feedback": "Disclosing and stepping aside protects the process and you. Adjusting scores or sharing information would make things worse.",
            },
            {
                "q": "Which of these could be a conflict of interest?",
                "options": [
                    "Volunteering at a community event on the weekend.",
                    "Holding a side job with a company your unit regulates.",
                    "Taking an online course on your own time.",
                    "Reading industry news.",
                ],
                "answer": 1,
                "feedback": "Outside work for an organization your agency oversees can influence your decisions, or appear to. Disclose it and seek approval.",
            },
        ],
    },
    # ──────────────────────────────── 3 ────────────────────────────────
    {
        "id": "salud",
        "short": "Salud",
        "name": "Department of Health",
        "spanish": "Departamento de Salud",
        "city": "Ponce",
        "lonlat": (-66.62, 18.04),
        "color": (210, 58, 82),
        "topic": "Privacy & Confidential Information",
        "badge": "Privacy Protector",
        "lessons": [
            {
                "title": "Need to know",
                "text": "Access only the health and personal information you need to do your job. Curiosity is not a business reason: looking up a neighbor's, a celebrity's or a relative's record is a privacy violation.",
                "tip": "Having access is not the same as having permission.",
            },
            {
                "title": "Protect it everywhere",
                "text": "Lock your screen when you step away, never share passwords, use approved systems to send sensitive data, and don't discuss cases in hallways, elevators or on social media.",
                "tip": "Privacy applies to paper, screens and conversations.",
            },
            {
                "title": "Report incidents fast",
                "text": "A misdirected email, a lost device or a document left at the printer can be a privacy incident. Report it right away so it can be contained.",
                "tip": "Speed limits the harm. Report first, worry later.",
            },
        ],
        "quiz": [
            {
                "q": "A friend is admitted to a clinic you support, and you have system access. May you check their record to see how they're doing?",
                "options": [
                    "Yes, because you already have access.",
                    "Yes, as long as you don't tell anyone what you see.",
                    "No. Access is only for job duties that require it.",
                    "Only after work hours.",
                ],
                "answer": 2,
                "feedback": "Access is granted for specific job duties. Viewing a record out of personal concern is still unauthorized access.",
            },
            {
                "q": "You email a patient report to the wrong address. What now?",
                "options": [
                    "Hope the recipient deletes it.",
                    "Report it immediately through your agency's incident process.",
                    "Send a second email asking them to ignore it, then move on.",
                    "Wait to see if anyone complains.",
                ],
                "answer": 1,
                "feedback": "Reporting quickly lets the privacy team contain the incident and meet any notification duties.",
            },
        ],
    },
    # ──────────────────────────────── 4 ────────────────────────────────
    {
        "id": "educacion",
        "short": "Educación",
        "name": "Department of Education",
        "spanish": "Departamento de Educación",
        "city": "Mayagüez",
        "lonlat": (-67.10, 18.20),
        "color": (232, 134, 26),
        "topic": "Gifts, Favors & Hospitality",
        "badge": "Fair Play Mentor",
        "lessons": [
            {
                "title": "Why gifts matter",
                "text": "Gifts, meals, tickets and favors from people who do business with your agency can create a sense of obligation, or look like a reward for a decision.",
                "tip": "The question isn't \"will it change my decision?\" but \"could it look like it did?\"",
            },
            {
                "title": "Know the rules before you accept",
                "text": "Public employees are generally prohibited from accepting gifts connected to their official role. When in doubt, politely decline and check your agency's ethics guidance.",
                "tip": "Your ethics contact would rather answer a question than investigate a gift.",
            },
            {
                "title": "How to say no gracefully",
                "text": "\"Thank you, but our rules don't allow me to accept this.\" A clear, friendly decline protects the relationship and your integrity. Report offers that are repeated or come with pressure.",
                "tip": "A gracious no is still a no.",
            },
        ],
        "quiz": [
            {
                "q": "A textbook vendor bidding on a contract offers you concert tickets. What's the best response?",
                "options": [
                    "Accept. The concert has nothing to do with books.",
                    "Accept, and pay them back later.",
                    "Politely decline and inform your supervisor or ethics contact.",
                    "Give the tickets to a colleague.",
                ],
                "answer": 2,
                "feedback": "An offer from an active bidder can look like an attempt to influence the decision. Decline and let your ethics contact know.",
            },
            {
                "q": "Which statement is true?",
                "options": [
                    "Small gifts are always fine.",
                    "A gift can create a conflict even if it doesn't change your decision.",
                    "Gifts are OK if nobody finds out.",
                    "Only cash counts as a gift.",
                ],
                "answer": 1,
                "feedback": "The appearance of influence matters as much as actual influence. Favors, meals and services can all be gifts.",
            },
        ],
    },
    # ──────────────────────────────── 5 ────────────────────────────────
    {
        "id": "justicia",
        "short": "Justicia",
        "name": "Department of Justice",
        "spanish": "Departamento de Justicia",
        "city": "Arecibo",
        "lonlat": (-66.72, 18.43),
        "color": (32, 64, 140),
        "topic": "Speaking Up & Non-Retaliation",
        "badge": "Voice of Integrity",
        "lessons": [
            {
                "title": "When to speak up",
                "text": "If you see something that may violate the law, a policy or ethical standards, raise it. You don't need proof: a good-faith concern is enough to start the conversation.",
                "tip": "Good faith means you honestly believe there may be a problem.",
            },
            {
                "title": "Where to go",
                "text": "Talk to your supervisor, another manager, your compliance or ethics officer, human resources, or an available hotline. If one channel doesn't feel safe, use another.",
                "tip": "There is always more than one door.",
            },
            {
                "title": "No retaliation",
                "text": "Retaliating against someone who raises a concern in good faith is prohibited. Being excluded, reassigned or threatened for speaking up should itself be reported.",
                "tip": "Protecting people who speak up is what makes speaking up possible.",
            },
        ],
        "quiz": [
            {
                "q": "You suspect, but can't prove, that a colleague is falsifying reports. What should you do?",
                "options": [
                    "Gather evidence on your own first.",
                    "Stay quiet until you're certain.",
                    "Raise the concern in good faith through an appropriate channel.",
                    "Confront the colleague in front of the team.",
                ],
                "answer": 2,
                "feedback": "You don't need proof. Investigating on your own can harm the process, so share what you know with the right channel.",
            },
            {
                "q": "After reporting a concern, a coworker is suddenly left out of meetings and given worse shifts. This may be:",
                "options": [
                    "Normal schedule changes.",
                    "Retaliation that should be reported.",
                    "Fine, as long as their pay stays the same.",
                    "The coworker's own fault for reporting.",
                ],
                "answer": 1,
                "feedback": "Retaliation includes subtle actions like exclusion or worse assignments, not only firing or pay cuts.",
            },
        ],
    },
    # ──────────────────────────────── 6 ────────────────────────────────
    {
        "id": "trabajo",
        "short": "Trabajo",
        "name": "Department of Labor and Human Resources",
        "spanish": "Departamento del Trabajo y Recursos Humanos",
        "city": "Humacao",
        "lonlat": (-65.83, 18.15),
        "color": (150, 96, 44),
        "topic": "Respectful & Safe Workplace",
        "badge": "Safe Harbor Leader",
        "lessons": [
            {
                "title": "Respect is the standard",
                "text": "Harassment and discrimination based on sex, race, religion, age, disability, national origin or other protected characteristics are not tolerated, in person, online or at work events.",
                "tip": "Impact matters more than intent.",
            },
            {
                "title": "Safety is everyone's job",
                "text": "Follow safety procedures, use required protective equipment, and report hazards, injuries and near-misses.",
                "tip": "A near-miss today is a warning about tomorrow.",
            },
            {
                "title": "Act on what you see",
                "text": "If you witness disrespectful behavior or a hazard, you can step in safely, support the person affected and report it.",
                "tip": "Silence can look like approval.",
            },
        ],
        "quiz": [
            {
                "q": "A coworker keeps making jokes about a colleague's accent, and the colleague looks uncomfortable. What's the best response?",
                "options": [
                    "Ignore it. It's just humor.",
                    "Laugh along so you're not left out.",
                    "Speak up or report it. The behavior may be harassment.",
                    "Tell the colleague to toughen up.",
                ],
                "answer": 2,
                "feedback": "Repeated jokes about someone's national origin or accent can create a hostile environment. Speaking up or reporting helps stop it.",
            },
            {
                "q": "You almost slip on a leak in a storage room, but you don't fall. What should you do?",
                "options": [
                    "Nothing. Nobody got hurt.",
                    "Report the hazard so it can be fixed.",
                    "Put a box over it.",
                    "Mention it at next year's review.",
                ],
                "answer": 1,
                "feedback": "Near-misses are reported so hazards are fixed before someone gets hurt.",
            },
        ],
    },
    # ──────────────────────────────── 7 ────────────────────────────────
    {
        "id": "contralor",
        "short": "Contralor",
        "name": "Office of the Comptroller",
        "spanish": "Oficina del Contralor",
        "city": "Aguadilla",
        "lonlat": (-67.10, 18.41),
        "color": (14, 128, 160),
        "topic": "Procurement & Anti-Corruption",
        "badge": "Public Trust Auditor",
        "lessons": [
            {
                "title": "Public money, public trust",
                "text": "Every purchase made with public funds must follow the approved procurement process: fair competition, documented decisions and the right approvals.",
                "tip": "Shortcuts in procurement become findings in audits.",
            },
            {
                "title": "Bribery has many faces",
                "text": "Cash, kickbacks, \"consulting fees\", jobs for relatives or favors in exchange for a contract decision are all forms of corruption. Offering, asking for or accepting them is prohibited.",
                "tip": "If it's offered because of your role, it's about your role.",
            },
            {
                "title": "Be audit-ready",
                "text": "Keep complete files: quotes, evaluations, approvals and contracts. If an auditor can't follow the decision trail, the decision can't be defended.",
                "tip": "Document as you go, not when the auditor calls.",
            },
        ],
        "quiz": [
            {
                "q": "A contractor suggests a \"consulting fee\" for your brother if their bid wins. This is:",
                "options": [
                    "A normal business practice.",
                    "A potential bribe that must be refused and reported.",
                    "Fine if your brother really is a consultant.",
                    "Acceptable once the contract is signed.",
                ],
                "answer": 1,
                "feedback": "A benefit to a relative in exchange for a contract decision is a kickback. Refuse it and report it.",
            },
            {
                "q": "Why keep complete procurement files?",
                "options": [
                    "To show auditors that the decision was fair and properly approved.",
                    "Because paper is cheap.",
                    "It's optional when a deadline is close.",
                    "Only large contracts need records.",
                ],
                "answer": 0,
                "feedback": "Complete files let anyone follow the decision trail and confirm it was fair.",
            },
        ],
    },
    # ──────────────────────────────── 8 ────────────────────────────────
    {
        "id": "tecnologia",
        "short": "PRITS",
        "name": "Innovation & Technology Service",
        "spanish": "Servicio de Innovación y Tecnología",
        "city": "Guayama",
        "lonlat": (-66.11, 18.00),
        "color": (88, 96, 220),
        "topic": "Cybersecurity & Data Protection",
        "badge": "Cyber Sentinel",
        "lessons": [
            {
                "title": "Spot the phish",
                "text": "Phishing emails create urgency, impersonate trusted senders and push you to click links, open attachments or share credentials. Check the sender, hover before clicking, and verify by another channel.",
                "tip": "Urgency is the attacker's favorite tool.",
            },
            {
                "title": "Strong access habits",
                "text": "Use unique passphrases, turn on multi-factor authentication and never share accounts.",
                "tip": "Your login is your signature in every system you use.",
            },
            {
                "title": "Use approved tools",
                "text": "Store and share government data only in approved systems. Personal email, USB drives and unapproved apps can expose sensitive information.",
                "tip": "Convenient is not the same as approved.",
            },
        ],
        "quiz": [
            {
                "q": "An urgent email \"from IT\" asks you to confirm your password through a link. What do you do?",
                "options": [
                    "Click quickly so your account isn't locked.",
                    "Reply with your password.",
                    "Don't click. Report it as phishing through the approved process.",
                    "Forward it to colleagues to warn them.",
                ],
                "answer": 2,
                "feedback": "IT will never ask for your password. Reporting it lets the security team block it for everyone; forwarding can spread it.",
            },
            {
                "q": "Where should you save a spreadsheet with citizens' personal data?",
                "options": [
                    "Your personal cloud drive.",
                    "A USB stick, so you can work from home.",
                    "An agency-approved, access-controlled system.",
                    "Email it to yourself.",
                ],
                "answer": 2,
                "feedback": "Approved systems have the access controls, backups and monitoring that personal tools lack.",
            },
        ],
    },
]
