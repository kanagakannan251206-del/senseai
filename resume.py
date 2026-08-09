import tkinter as tk
from tkinter import filedialog, messagebox
import re
import os
from collections import Counter


# ============================================================
#                 OFFLINE RESUME MATCHER
#          No external packages / APIs required
# ============================================================

APP_BG = "#F4F7FB"
CARD_BG = "#FFFFFF"
PRIMARY = "#2563EB"
PRIMARY_DARK = "#1D4ED8"
TEXT = "#172033"
MUTED = "#64748B"
GREEN = "#16A34A"
RED = "#DC2626"
ORANGE = "#EA580C"
BORDER = "#E2E8F0"


# ------------------------------------------------------------
# Built-in skill dictionary
# ------------------------------------------------------------

SKILLS = {
    "python": "Technical",
    "java": "Technical",
    "c": "Technical",
    "c++": "Technical",
    "javascript": "Technical",
    "typescript": "Technical",
    "sql": "Technical",
    "html": "Technical",
    "css": "Technical",
    "react": "Technical",
    "angular": "Technical",
    "node.js": "Technical",
    "nodejs": "Technical",

    "machine learning": "AI/ML",
    "deep learning": "AI/ML",
    "artificial intelligence": "AI/ML",
    "natural language processing": "AI/ML",
    "nlp": "AI/ML",
    "computer vision": "AI/ML",
    "tensorflow": "AI/ML",
    "pytorch": "AI/ML",
    "keras": "AI/ML",
    "scikit-learn": "AI/ML",
    "pandas": "AI/ML",
    "numpy": "AI/ML",

    "data science": "Data",
    "data analysis": "Data",
    "data analytics": "Data",
    "statistics": "Data",
    "power bi": "Data",
    "tableau": "Data",
    "excel": "Data",

    "mysql": "Database",
    "postgresql": "Database",
    "mongodb": "Database",
    "oracle": "Database",
    "database": "Database",

    "git": "Tools",
    "github": "Tools",
    "gitlab": "Tools",
    "docker": "Tools",
    "kubernetes": "Tools",
    "linux": "Tools",
    "aws": "Cloud",
    "azure": "Cloud",
    "google cloud": "Cloud",

    "flutter": "Development",
    "dart": "Development",
    "android": "Development",
    "firebase": "Development",

    "hadoop": "Big Data",
    "spark": "Big Data",
    "mapreduce": "Big Data",
    "hive": "Big Data",

    "communication": "Soft Skill",
    "leadership": "Soft Skill",
    "teamwork": "Soft Skill",
    "problem solving": "Soft Skill",
    "problem-solving": "Soft Skill",
    "critical thinking": "Soft Skill",
    "time management": "Soft Skill",
    "adaptability": "Soft Skill",
    "creativity": "Soft Skill",
    "collaboration": "Soft Skill",
}


# ------------------------------------------------------------
# Utility functions
# ------------------------------------------------------------

def normalize(text):
    text = text.lower()
    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def contains_skill(text, skill):
    """
    Avoids incorrect partial matches.
    Example:
    'c' should not match 'css'
    """
    text = normalize(text)

    if skill in ["c", "c++"]:
        pattern = r"(?<![a-z])" + re.escape(skill) + r"(?![a-z])"
    else:
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"

    return re.search(pattern, text) is not None


def extract_skills(text):
    found = []

    for skill in SKILLS:
        if contains_skill(text, skill):
            found.append(skill)

    return sorted(found)


def tokenize(text):
    return re.findall(r"[a-zA-Z][a-zA-Z0-9+#.-]{1,}", text.lower())


def keyword_frequency(text):
    words = tokenize(text)

    stop_words = {
        "the", "and", "for", "with", "that", "this", "from",
        "are", "you", "your", "our", "will", "have", "has",
        "job", "role", "work", "working", "using", "use",
        "required", "requirement", "candidate", "should",
        "must", "years", "experience", "responsible", "about",
        "into", "their", "they", "them", "who", "what",
        "where", "when", "which", "also", "can", "able",
        "good", "strong", "knowledge", "skills"
    }

    filtered = [w for w in words if w not in stop_words and len(w) > 2]

    return Counter(filtered)


def extract_years(text):
    """
    Detect phrases such as:
    2 years
    3+ years
    5 yrs
    """

    matches = re.findall(
        r"(\d+)\s*\+?\s*(?:years?|yrs?)",
        text.lower()
    )

    if matches:
        return max(int(x) for x in matches)

    return 0


def extract_education(text):
    education_terms = [
        "b.e",
        "be",
        "b.tech",
        "btech",
        "m.e",
        "me",
        "m.tech",
        "mtech",
        "b.sc",
        "bsc",
        "m.sc",
        "msc",
        "bca",
        "mca",
        "bachelor",
        "master",
        "phd",
        "degree",
        "engineering"
    ]

    result = []

    lower = normalize(text)

    for item in education_terms:
        if contains_skill(lower, item):
            result.append(item.upper())

    return sorted(set(result))


def extract_email(text):
    match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    return match.group(0) if match else "Not detected"


def extract_phone(text):
    match = re.search(
        r"(?:\+?\d[\d\s().-]{8,}\d)",
        text
    )

    return match.group(0).strip() if match else "Not detected"


# ------------------------------------------------------------
# Core Resume Analysis
# ------------------------------------------------------------

def analyze_resume(jd, resume):

    jd_norm = normalize(jd)
    resume_norm = normalize(resume)

    jd_skills = extract_skills(jd)
    resume_skills = extract_skills(resume)

    matched = [
        skill for skill in jd_skills
        if skill in resume_skills
    ]

    missing = [
        skill for skill in jd_skills
        if skill not in resume_skills
    ]

    # --------------------------------------------------------
    # Skill Score
    # --------------------------------------------------------

    if len(jd_skills) > 0:
        skill_score = (len(matched) / len(jd_skills)) * 100
    else:
        skill_score = 0

    # --------------------------------------------------------
    # Keyword Similarity
    # --------------------------------------------------------

    jd_freq = keyword_frequency(jd)
    resume_freq = keyword_frequency(resume)

    important_words = [
        word for word in jd_freq
        if len(word) > 3
    ]

    matched_keywords = [
        word for word in important_words
        if word in resume_freq
    ]

    if important_words:
        keyword_score = (
            len(matched_keywords) /
            len(important_words)
        ) * 100
    else:
        keyword_score = 0

    # --------------------------------------------------------
    # Experience Score
    # --------------------------------------------------------

    required_years = extract_years(jd)
    candidate_years = extract_years(resume)

    if required_years == 0:
        experience_score = 100
    elif candidate_years >= required_years:
        experience_score = 100
    elif candidate_years > 0:
        experience_score = (
            candidate_years / required_years
        ) * 100
    else:
        experience_score = 0

    # --------------------------------------------------------
    # Education Score
    # --------------------------------------------------------

    jd_education = extract_education(jd)
    resume_education = extract_education(resume)

    if not jd_education:
        education_score = 100
    else:
        education_score = 0

        for edu in jd_education:
            if edu in resume_education:
                education_score = 100
                break

    # --------------------------------------------------------
    # Category Analysis
    # --------------------------------------------------------

    categories = {}

    for skill in jd_skills:

        category = SKILLS[skill]

        if category not in categories:
            categories[category] = {
                "required": [],
                "matched": [],
                "missing": []
            }

        categories[category]["required"].append(skill)

        if skill in resume_skills:
            categories[category]["matched"].append(skill)
        else:
            categories[category]["missing"].append(skill)

    # --------------------------------------------------------
    # Final Weighted Score
    # --------------------------------------------------------

    final_score = (
        skill_score * 0.55 +
        keyword_score * 0.20 +
        experience_score * 0.15 +
        education_score * 0.10
    )

    final_score = round(min(final_score, 100), 1)

    # --------------------------------------------------------
    # Recommendation
    # --------------------------------------------------------

    if final_score >= 80:
        recommendation = "HIGHLY RECOMMENDED"
        recommendation_color = GREEN
    elif final_score >= 65:
        recommendation = "RECOMMENDED"
        recommendation_color = PRIMARY
    elif final_score >= 50:
        recommendation = "REVIEW MANUALLY"
        recommendation_color = ORANGE
    else:
        recommendation = "LOW MATCH"
        recommendation_color = RED

    # --------------------------------------------------------
    # Strengths
    # --------------------------------------------------------

    strengths = []

    if skill_score >= 80:
        strengths.append(
            "Strong coverage of required technical skills."
        )
    elif skill_score >= 60:
        strengths.append(
            "Good coverage of the required skill set."
        )

    if experience_score >= 100:
        strengths.append(
            "Experience requirement appears to be satisfied."
        )

    if education_score >= 100:
        strengths.append(
            "Education requirement appears to be satisfied."
        )

    if keyword_score >= 60:
        strengths.append(
            "Resume contains many job-relevant keywords."
        )

    if not strengths:
        strengths.append(
            "Some relevant information was detected."
        )

    # --------------------------------------------------------
    # Risks / Gaps
    # --------------------------------------------------------

    risks = []

    if missing:
        risks.append(
            "Missing skills: " +
            ", ".join(missing)
        )

    if required_years > candidate_years:
        risks.append(
            f"Experience gap: required {required_years} "
            f"years, detected {candidate_years} years."
        )

    if jd_education and education_score == 0:
        risks.append(
            "Required education qualification was not detected."
        )

    if keyword_score < 40:
        risks.append(
            "Low overlap with important JD keywords."
        )

    if not risks:
        risks.append(
            "No major automated gaps detected."
        )

    return {
        "score": final_score,
        "recommendation": recommendation,
        "recommendation_color": recommendation_color,

        "jd_skills": jd_skills,
        "resume_skills": resume_skills,

        "matched": matched,
        "missing": missing,

        "skill_score": round(skill_score, 1),
        "keyword_score": round(keyword_score, 1),
        "experience_score": round(experience_score, 1),
        "education_score": round(education_score, 1),

        "required_years": required_years,
        "candidate_years": candidate_years,

        "jd_education": jd_education,
        "resume_education": resume_education,

        "categories": categories,

        "strengths": strengths,
        "risks": risks,

        "email": extract_email(resume),
        "phone": extract_phone(resume),

        "matched_keywords": matched_keywords[:20]
    }


# ============================================================
#                    GUI APPLICATION
# ============================================================

class ResumeMatcherApp:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "ResumeIQ - Offline Resume Intelligence"
        )

        self.root.geometry("1200x760")
        self.root.minsize(1000, 650)

        self.root.configure(bg=APP_BG)

        self.build_header()
        self.build_main()

    # --------------------------------------------------------
    # Header
    # --------------------------------------------------------

    def build_header(self):

        header = tk.Frame(
            self.root,
            bg=TEXT,
            height=82
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        title = tk.Label(
            header,
            text="ResumeIQ",
            font=("Segoe UI", 24, "bold"),
            fg="white",
            bg=TEXT
        )

        title.pack(
            side="left",
            padx=30,
            pady=18
        )

        subtitle = tk.Label(
            header,
            text="Offline • Explainable • Private Resume Screening",
            font=("Segoe UI", 11),
            fg="#CBD5E1",
            bg=TEXT
        )

        subtitle.pack(
            side="left",
            padx=0,
            pady=24
        )

        badge = tk.Label(
            header,
            text="NO API  •  NO INTERNET",
            font=("Segoe UI", 9, "bold"),
            fg="#BFDBFE",
            bg="#1E3A8A",
            padx=12,
            pady=6
        )

        badge.pack(
            side="right",
            padx=30
        )

    # --------------------------------------------------------
    # Main screen
    # --------------------------------------------------------

    def build_main(self):

        container = tk.Frame(
            self.root,
            bg=APP_BG
        )

        container.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        # Left side
        left = tk.Frame(
            container,
            bg=APP_BG
        )

        left.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 10)
        )

        # Right side
        right = tk.Frame(
            container,
            bg=APP_BG
        )

        right.pack(
            side="right",
            fill="both",
            expand=True,
            padx=(10, 0)
        )

        self.build_jd_card(left)
        self.build_resume_card(left)
        self.build_action_buttons(left)

        self.build_info_card(right)

    # --------------------------------------------------------
    # JD Card
    # --------------------------------------------------------

    def build_jd_card(self, parent):

        card = tk.Frame(
            parent,
            bg=CARD_BG,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        card.pack(
            fill="both",
            expand=True,
            pady=(0, 12)
        )

        label = tk.Label(
            card,
            text="1  |  Job Description",
            font=("Segoe UI", 14, "bold"),
            fg=TEXT,
            bg=CARD_BG
        )

        label.pack(
            anchor="w",
            padx=18,
            pady=(15, 5)
        )

        hint = tk.Label(
            card,
            text="Paste the job description below",
            font=("Segoe UI", 9),
            fg=MUTED,
            bg=CARD_BG
        )

        hint.pack(
            anchor="w",
            padx=18
        )

        self.jd_text = tk.Text(
            card,
            height=11,
            wrap="word",
            font=("Segoe UI", 10),
            bg="#F8FAFC",
            fg=TEXT,
            relief="flat",
            padx=12,
            pady=10,
            insertbackground=TEXT
        )

        self.jd_text.pack(
            fill="both",
            expand=True,
            padx=18,
            pady=12
        )

    # --------------------------------------------------------
    # Resume Card
    # --------------------------------------------------------

    def build_resume_card(self, parent):

        card = tk.Frame(
            parent,
            bg=CARD_BG,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        card.pack(
            fill="both",
            expand=True,
            pady=(0, 12)
        )

        top = tk.Frame(
            card,
            bg=CARD_BG
        )

        top.pack(
            fill="x",
            padx=18,
            pady=(15, 5)
        )

        label = tk.Label(
            top,
            text="2  |  Candidate Resume",
            font=("Segoe UI", 14, "bold"),
            fg=TEXT,
            bg=CARD_BG
        )

        label.pack(side="left")

        load_btn = tk.Button(
            top,
            text="Load .TXT Resume",
            command=self.load_resume,
            font=("Segoe UI", 9, "bold"),
            bg="#E0E7FF",
            fg=PRIMARY_DARK,
            relief="flat",
            padx=12,
            pady=6,
            cursor="hand2"
        )

        load_btn.pack(side="right")

        self.resume_text = tk.Text(
            card,
            height=11,
            wrap="word",
            font=("Segoe UI", 10),
            bg="#F8FAFC",
            fg=TEXT,
            relief="flat",
            padx=12,
            pady=10,
            insertbackground=TEXT
        )

        self.resume_text.pack(
            fill="both",
            expand=True,
            padx=18,
            pady=12
        )

    # --------------------------------------------------------
    # Buttons
    # --------------------------------------------------------

    def build_action_buttons(self, parent):

        frame = tk.Frame(
            parent,
            bg=APP_BG
        )

        frame.pack(fill="x")

        analyze_btn = tk.Button(
            frame,
            text="ANALYZE RESUME",
            command=self.analyze,
            font=("Segoe UI", 11, "bold"),
            bg=PRIMARY,
            fg="white",
            activebackground=PRIMARY_DARK,
            activeforeground="white",
            relief="flat",
            padx=25,
            pady=12,
            cursor="hand2"
        )

        analyze_btn.pack(
            side="left"
        )

        clear_btn = tk.Button(
            frame,
            text="Clear",
            command=self.clear,
            font=("Segoe UI", 10),
            bg=CARD_BG,
            fg=TEXT,
            relief="flat",
            padx=20,
            pady=12,
            cursor="hand2"
        )

        clear_btn.pack(
            side="left",
            padx=10
        )

    # --------------------------------------------------------
    # Info Card
    # --------------------------------------------------------

    def build_info_card(self, parent):

        card = tk.Frame(
            parent,
            bg=CARD_BG,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        card.pack(
            fill="both",
            expand=True
        )

        title = tk.Label(
            card,
            text="ResumeIQ Analysis",
            font=("Segoe UI", 17, "bold"),
            fg=TEXT,
            bg=CARD_BG
        )

        title.pack(
            anchor="w",
            padx=22,
            pady=(20, 5)
        )

        subtitle = tk.Label(
            card,
            text="Your results will appear here",
            font=("Segoe UI", 10),
            fg=MUTED,
            bg=CARD_BG
        )

        subtitle.pack(
            anchor="w",
            padx=22
        )

        self.placeholder = tk.Label(
            card,
            text=(
                "\n\nPaste a Job Description and Resume\n"
                "then click ANALYZE RESUME.\n\n"
                "The system will calculate:\n\n"
                "• Skill Match\n"
                "• Keyword Relevance\n"
                "• Experience Match\n"
                "• Education Match\n"
                "• Missing Skills\n"
                "• Explainable Recommendation"
            ),
            font=("Segoe UI", 11),
            fg=MUTED,
            bg=CARD_BG,
            justify="center"
        )

        self.placeholder.pack(
            expand=True
        )

    # --------------------------------------------------------
    # Load resume
    # --------------------------------------------------------

    def load_resume(self):

        file_path = filedialog.askopenfilename(
            title="Select Resume",
            filetypes=[
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )

        if not file_path:
            return

        try:

            with open(
                file_path,
                "r",
                encoding="utf-8",
                errors="ignore"
            ) as file:

                content = file.read()

            self.resume_text.delete("1.0", "end")
            self.resume_text.insert(
                "1.0",
                content
            )

        except Exception as e:

            messagebox.showerror(
                "File Error",
                str(e)
            )

    # --------------------------------------------------------
    # Clear
    # --------------------------------------------------------

    def clear(self):

        self.jd_text.delete(
            "1.0",
            "end"
        )

        self.resume_text.delete(
            "1.0",
            "end"
        )

    # --------------------------------------------------------
    # Analyze
    # --------------------------------------------------------

    def analyze(self):

        jd = self.jd_text.get(
            "1.0",
            "end"
        ).strip()

        resume = self.resume_text.get(
            "1.0",
            "end"
        ).strip()

        if not jd:

            messagebox.showwarning(
                "Missing Job Description",
                "Please enter the Job Description."
            )

            return

        if not resume:

            messagebox.showwarning(
                "Missing Resume",
                "Please enter or load a resume."
            )

            return

        result = analyze_resume(
            jd,
            resume
        )

        self.show_results(result)

    # --------------------------------------------------------
    # Results Window
    # --------------------------------------------------------

    def show_results(self, result):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "ResumeIQ - Candidate Analysis"
        )

        window.geometry(
            "1150x780"
        )

        window.minsize(
            950,
            650
        )

        window.configure(
            bg=APP_BG
        )

        # Header
        header = tk.Frame(
            window,
            bg=TEXT,
            height=75
        )

        header.pack(
            fill="x"
        )

        header.pack_propagate(False)

        tk.Label(
            header,
            text="Candidate Analysis Report",
            font=("Segoe UI", 21, "bold"),
            fg="white",
            bg=TEXT
        ).pack(
            side="left",
            padx=25,
            pady=20
        )

        tk.Label(
            header,
            text=result["recommendation"],
            font=("Segoe UI", 10, "bold"),
            fg="white",
            bg=result["recommendation_color"],
            padx=12,
            pady=6
        ).pack(
            side="right",
            padx=25
        )

        # Scrollable area
        canvas = tk.Canvas(
            window,
            bg=APP_BG,
            highlightthickness=0
        )

        scrollbar = tk.Scrollbar(
            window,
            orient="vertical",
            command=canvas.yview
        )

        canvas.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        content = tk.Frame(
            canvas,
            bg=APP_BG
        )

        canvas_window = canvas.create_window(
            (0, 0),
            window=content,
            anchor="nw"
        )

        def configure_scroll(event):

            canvas.configure(
                scrollregion=canvas.bbox("all")
            )

            canvas.itemconfig(
                canvas_window,
                width=event.width
            )

        content.bind(
            "<Configure>",
            configure_scroll
        )

        canvas.bind(
            "<Configure>",
            configure_scroll
        )

        # ----------------------------------------------------
        # Score section
        # ----------------------------------------------------

        score_card = tk.Frame(
            content,
            bg=CARD_BG,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        score_card.pack(
            fill="x",
            padx=25,
            pady=20
        )

        left_score = tk.Frame(
            score_card,
            bg=CARD_BG
        )

        left_score.pack(
            side="left",
            padx=30,
            pady=20
        )

        tk.Label(
            left_score,
            text=f"{result['score']}%",
            font=("Segoe UI", 40, "bold"),
            fg=PRIMARY,
            bg=CARD_BG
        ).pack()

        tk.Label(
            left_score,
            text="Overall Match",
            font=("Segoe UI", 10),
            fg=MUTED,
            bg=CARD_BG
        ).pack()

        metrics = tk.Frame(
            score_card,
            bg=CARD_BG
        )

        metrics.pack(
            side="left",
            fill="x",
            expand=True,
            padx=20
        )

        self.metric(
            metrics,
            "Skill Match",
            result["skill_score"]
        )

        self.metric(
            metrics,
            "Keyword Relevance",
            result["keyword_score"]
        )

        self.metric(
            metrics,
            "Experience",
            result["experience_score"]
        )

        self.metric(
            metrics,
            "Education",
            result["education_score"]
        )

        # ----------------------------------------------------
        # Candidate details
        # ----------------------------------------------------

        details = self.make_card(
            content,
            "Candidate Information"
        )

        self.add_text(
            details,
            "Email: " + result["email"]
        )

        self.add_text(
            details,
            "Phone: " + result["phone"]
        )

        self.add_text(
            details,
            f"Detected Experience: "
            f"{result['candidate_years']} years"
        )

        # ----------------------------------------------------
        # Matched skills
        # ----------------------------------------------------

        matched_card = self.make_card(
            content,
            "Matched Skills"
        )

        if result["matched"]:

            self.add_text(
                matched_card,
                "  •  " + "   •   ".join(
                    result["matched"]
                ),
                GREEN
            )

        else:

            self.add_text(
                matched_card,
                "No matching skills detected.",
                RED
            )

        # ----------------------------------------------------
        # Missing skills
        # ----------------------------------------------------

        missing_card = self.make_card(
            content,
            "Skill Gaps / Missing Requirements"
        )

        if result["missing"]:

            self.add_text(
                missing_card,
                "  •  " + "   •   ".join(
                    result["missing"]
                ),
                RED
            )

        else:

            self.add_text(
                missing_card,
                "No required skills appear to be missing.",
                GREEN
            )

        # ----------------------------------------------------
        # Strengths and Risks
        # ----------------------------------------------------

        strength_card = self.make_card(
            content,
            "Why This Candidate Matches"
        )

        for item in result["strengths"]:

            self.add_text(
                strength_card,
                "✓  " + item,
                GREEN
            )

        risk_card = self.make_card(
            content,
            "Things Recruiter Should Review"
        )

        for item in result["risks"]:

            self.add_text(
                risk_card,
                "⚠  " + item,
                ORANGE
            )

        # ----------------------------------------------------
        # Category analysis
        # ----------------------------------------------------

        category_card = self.make_card(
            content,
            "Skill Category Analysis"
        )

        for category, data in result["categories"].items():

            required = len(
                data["required"]
            )

            matched = len(
                data["matched"]
            )

            percent = (
                matched / required * 100
                if required else 0
            )

            self.add_text(
                category_card,
                f"{category}: "
                f"{matched}/{required} "
                f"({percent:.0f}%)",
                PRIMARY
            )

            if data["missing"]:

                self.add_text(
                    category_card,
                    "    Missing → " +
                    ", ".join(data["missing"]),
                    RED
                )

        # ----------------------------------------------------
        # Matched keywords
        # ----------------------------------------------------

        keyword_card = self.make_card(
            content,
            "Relevant JD Keywords Found"
        )

        if result["matched_keywords"]:

            self.add_text(
                keyword_card,
                ", ".join(
                    result["matched_keywords"]
                ),
                TEXT
            )

        else:

            self.add_text(
                keyword_card,
                "No significant keyword overlap detected.",
                RED
            )

        # ----------------------------------------------------
        # Recommendation
        # ----------------------------------------------------

        rec_card = tk.Frame(
            content,
            bg=result["recommendation_color"]
        )

        rec_card.pack(
            fill="x",
            padx=25,
            pady=(5, 25)
        )

        tk.Label(
            rec_card,
            text=result["recommendation"],
            font=("Segoe UI", 17, "bold"),
            fg="white",
            bg=result["recommendation_color"]
        ).pack(
            pady=(15, 5)
        )

        explanation = self.get_explanation(
            result
        )

        tk.Label(
            rec_card,
            text=explanation,
            font=("Segoe UI", 10),
            fg="white",
            bg=result["recommendation_color"],
            wraplength=900,
            justify="center"
        ).pack(
            padx=20,
            pady=(0, 18)
        )

    # --------------------------------------------------------
    # Metric
    # --------------------------------------------------------

    def metric(
        self,
        parent,
        title,
        value
    ):

        frame = tk.Frame(
            parent,
            bg=CARD_BG
        )

        frame.pack(
            side="left",
            expand=True,
            padx=10,
            pady=20
        )

        tk.Label(
            frame,
            text=f"{value:.0f}%",
            font=("Segoe UI", 19, "bold"),
            fg=TEXT,
            bg=CARD_BG
        ).pack()

        tk.Label(
            frame,
            text=title,
            font=("Segoe UI", 9),
            fg=MUTED,
            bg=CARD_BG
        ).pack()

    # --------------------------------------------------------
    # Card helper
    # --------------------------------------------------------

    def make_card(
        self,
        parent,
        title
    ):

        card = tk.Frame(
            parent,
            bg=CARD_BG,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        card.pack(
            fill="x",
            padx=25,
            pady=7
        )

        tk.Label(
            card,
            text=title,
            font=("Segoe UI", 13, "bold"),
            fg=TEXT,
            bg=CARD_BG
        ).pack(
            anchor="w",
            padx=18,
            pady=(15, 8)
        )

        return card

    # --------------------------------------------------------
    # Text helper
    # --------------------------------------------------------

    def add_text(
        self,
        parent,
        text,
        color=TEXT
    ):

        tk.Label(
            parent,
            text=text,
            font=("Segoe UI", 10),
            fg=color,
            bg=CARD_BG,
            wraplength=950,
            justify="left"
        ).pack(
            anchor="w",
            padx=18,
            pady=3
        )

    # --------------------------------------------------------
    # Explanation
    # --------------------------------------------------------

    def get_explanation(
        self,
        result
    ):

        score = result["score"]

        if score >= 80:

            return (
                "The candidate has strong alignment with the "
                "job requirements. Most required skills and "
                "important job keywords were detected. "
                "The candidate is suitable for the next "
                "recruitment stage."
            )

        if score >= 65:

            return (
                "The candidate shows good alignment with the "
                "job description. Some requirements may need "
                "manual verification before moving forward."
            )

        if score >= 50:

            return (
                "The candidate has partial alignment. "
                "A recruiter should manually review the "
                "identified skill gaps and experience before "
                "making a decision."
            )

        return (
            "The resume has limited alignment with the "
            "specified job requirements. Several important "
            "requirements appear to be missing."
        )


# ============================================================
# SAMPLE DATA
# ============================================================

SAMPLE_JD = """
We are looking for a Python Data Science Intern.

Requirements:
- Strong knowledge of Python
- Knowledge of SQL and MySQL
- Machine Learning fundamentals
- Pandas and NumPy
- Data Analysis
- Git and GitHub
- Good communication and teamwork
- Bachelor's degree in Computer Science, Data Science
- 1 year of experience is preferred
"""


SAMPLE_RESUME = """
KANAGAVALLI

Email: candidate@example.com
Phone: +91 9876543210

Education:
Bachelor of Engineering in Computer Science

Skills:
Python
SQL
MySQL
Machine Learning
Pandas
NumPy
Data Analysis
Git
GitHub
Communication
Teamwork

Experience:
1 year experience in Python and Data Analysis.

Projects:
Machine Learning Prediction System
Python Data Analysis Project
Database Management System
"""


# ============================================================
# Main
# ============================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = ResumeMatcherApp(root)

    # Load sample data automatically
    app.jd_text.insert(
        "1.0",
        SAMPLE_JD
    )

    app.resume_text.insert(
        "1.0",
        SAMPLE_RESUME
    )

    root.mainloop()