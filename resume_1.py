import tkinter as tk
from tkinter import filedialog, messagebox
import re
from collections import Counter


# ============================================================
# RESUMEIQ
# Offline Explainable Resume Screening System
#
# ONLY PYTHON STANDARD LIBRARY
# No external packages
# No APIs
# No internet
# ============================================================


# ============================================================
# COLORS
# ============================================================

BG = "#080B18"
CARD = "#11172A"
CARD2 = "#151C32"

WHITE = "#FFFFFF"
TEXT = "#E8ECF7"
MUTED = "#8F9BB5"

BLUE = "#4F8CFF"
CYAN = "#22D3EE"
PURPLE = "#8B5CF6"
PINK = "#EC4899"

GREEN = "#22C55E"
RED = "#F43F5E"
ORANGE = "#F59E0B"

BORDER = "#26314D"


# ============================================================
# SKILL DATABASE
# ============================================================

SKILLS = {

    # Programming
    "python": "Programming",
    "java": "Programming",
    "c": "Programming",
    "c++": "Programming",
    "javascript": "Programming",
    "typescript": "Programming",

    # Web
    "html": "Web",
    "css": "Web",
    "react": "Web",
    "angular": "Web",
    "node.js": "Web",
    "nodejs": "Web",

    # AI / ML
    "machine learning": "AI / ML",
    "deep learning": "AI / ML",
    "artificial intelligence": "AI / ML",
    "natural language processing": "AI / ML",
    "nlp": "AI / ML",
    "computer vision": "AI / ML",
    "tensorflow": "AI / ML",
    "pytorch": "AI / ML",
    "keras": "AI / ML",
    "scikit-learn": "AI / ML",
    "pandas": "AI / ML",
    "numpy": "AI / ML",

    # Data
    "data science": "Data",
    "data analysis": "Data",
    "data analytics": "Data",
    "statistics": "Data",
    "excel": "Data",
    "power bi": "Data",
    "tableau": "Data",

    # Database
    "sql": "Database",
    "mysql": "Database",
    "postgresql": "Database",
    "mongodb": "Database",
    "oracle": "Database",
    "database": "Database",

    # Cloud
    "aws": "Cloud",
    "azure": "Cloud",
    "google cloud": "Cloud",

    # Tools
    "git": "Tools",
    "github": "Tools",
    "gitlab": "Tools",
    "docker": "Tools",
    "kubernetes": "Tools",
    "linux": "Tools",

    # Mobile
    "flutter": "Mobile",
    "dart": "Mobile",
    "android": "Mobile",
    "firebase": "Mobile",

    # Big Data
    "hadoop": "Big Data",
    "spark": "Big Data",
    "mapreduce": "Big Data",
    "hive": "Big Data",

    # Soft Skills
    "communication": "Soft Skills",
    "leadership": "Soft Skills",
    "teamwork": "Soft Skills",
    "problem solving": "Soft Skills",
    "problem-solving": "Soft Skills",
    "critical thinking": "Soft Skills",
    "time management": "Soft Skills",
    "adaptability": "Soft Skills",
    "creativity": "Soft Skills",
    "collaboration": "Soft Skills"
}


# ============================================================
# SAMPLE DATA
# ============================================================

SAMPLE_JD = """
PYTHON DATA SCIENCE INTERN

We are looking for a motivated Data Science Intern.

Requirements:

• Strong Python programming skills
• SQL and MySQL knowledge
• Machine Learning fundamentals
• Pandas and NumPy
• Data Analysis
• Git and GitHub
• Good communication and teamwork
• Bachelor's degree in Computer Science or Data Science
• 1 year of experience preferred
"""

SAMPLE_RESUME = """
KANAGAVALLI K

Email: candidate@example.com
Phone: +91 9876543210

EDUCATION
Bachelor of Engineering in Computer Science

SKILLS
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

EXPERIENCE
1 year experience working with Python and Data Analysis.

PROJECTS
Machine Learning Prediction System
Python Data Analysis Project
Database Management System
"""


# ============================================================
# TEXT FUNCTIONS
# ============================================================

def normalize(text):

    text = text.lower()
    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def contains_skill(text, skill):

    text = normalize(text)

    if skill in ["c", "c++"]:

        pattern = (
            r"(?<![a-z])" +
            re.escape(skill) +
            r"(?![a-z])"
        )

    else:

        pattern = (
            r"(?<![a-z0-9])" +
            re.escape(skill) +
            r"(?![a-z0-9])"
        )

    return re.search(pattern, text) is not None


def extract_skills(text):

    found = []

    for skill in SKILLS:

        if contains_skill(text, skill):

            found.append(skill)

    return sorted(found)


def tokenize(text):

    return re.findall(
        r"[a-zA-Z][a-zA-Z0-9+#.-]{1,}",
        text.lower()
    )


def keyword_frequency(text):

    words = tokenize(text)

    stop_words = {

        "the", "and", "for", "with",
        "this", "that", "from",
        "are", "you", "your", "our",
        "will", "have", "has",
        "job", "role", "work",
        "working", "using", "use",
        "required", "requirement",
        "candidate", "should",
        "must", "years", "year",
        "experience", "responsible",
        "about", "into", "their",
        "they", "them", "who",
        "what", "where", "when",
        "which", "also", "can",
        "able", "good", "strong",
        "knowledge", "skills"
    }

    words = [
        word
        for word in words
        if word not in stop_words
        and len(word) > 2
    ]

    return Counter(words)


def extract_years(text):

    matches = re.findall(
        r"(\d+)\s*\+?\s*(?:years?|yrs?)",
        text.lower()
    )

    if matches:

        return max(
            int(x)
            for x in matches
        )

    return 0


def extract_email(text):

    match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    return (
        match.group(0)
        if match
        else "Not detected"
    )


def extract_phone(text):

    match = re.search(
        r"(?:\+?\d[\d\s().-]{8,}\d)",
        text
    )

    return (
        match.group(0).strip()
        if match
        else "Not detected"
    )


def extract_education(text):

    terms = [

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

    found = []

    lower = normalize(text)

    for term in terms:

        if contains_skill(lower, term):

            found.append(term.upper())

    return sorted(
        set(found)
    )


# ============================================================
# CORE ANALYSIS ENGINE
# ============================================================

def analyze_resume(jd, resume):

    jd_skills = extract_skills(jd)

    resume_skills = extract_skills(
        resume
    )

    # --------------------------------------------------------
    # MATCHED SKILLS
    # --------------------------------------------------------

    matched = [
        skill
        for skill in jd_skills
        if skill in resume_skills
    ]

    missing = [
        skill
        for skill in jd_skills
        if skill not in resume_skills
    ]

    # --------------------------------------------------------
    # SKILL SCORE
    # --------------------------------------------------------

    if jd_skills:

        skill_score = (
            len(matched) /
            len(jd_skills)
        ) * 100

    else:

        skill_score = 0

    # --------------------------------------------------------
    # KEYWORD SCORE
    # --------------------------------------------------------

    jd_words = keyword_frequency(jd)

    resume_words = keyword_frequency(
        resume
    )

    important_words = [
        word
        for word in jd_words
        if len(word) > 3
    ]

    matched_keywords = [

        word
        for word in important_words
        if word in resume_words
    ]

    if important_words:

        keyword_score = (
            len(matched_keywords) /
            len(important_words)
        ) * 100

    else:

        keyword_score = 0

    # --------------------------------------------------------
    # EXPERIENCE
    # --------------------------------------------------------

    required_years = extract_years(jd)

    candidate_years = extract_years(
        resume
    )

    if required_years == 0:

        experience_score = 100

    elif candidate_years >= required_years:

        experience_score = 100

    elif candidate_years > 0:

        experience_score = (
            candidate_years /
            required_years
        ) * 100

    else:

        experience_score = 0

    # --------------------------------------------------------
    # EDUCATION
    # --------------------------------------------------------

    jd_education = extract_education(jd)

    resume_education = extract_education(
        resume
    )

    if not jd_education:

        education_score = 100

    else:

        education_score = 0

        for edu in jd_education:

            if edu in resume_education:

                education_score = 100

                break

    # --------------------------------------------------------
    # CATEGORY ANALYSIS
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

        categories[
            category
        ]["required"].append(skill)

        if skill in resume_skills:

            categories[
                category
            ]["matched"].append(skill)

        else:

            categories[
                category
            ]["missing"].append(skill)

    # --------------------------------------------------------
    # FINAL SCORE
    # --------------------------------------------------------

    final_score = (

        skill_score * 0.55 +

        keyword_score * 0.20 +

        experience_score * 0.15 +

        education_score * 0.10

    )

    final_score = round(
        min(final_score, 100),
        1
    )

    # --------------------------------------------------------
    # RECOMMENDATION
    # --------------------------------------------------------

    if final_score >= 80:

        recommendation = "HIGHLY RECOMMENDED"

        recommendation_color = GREEN

    elif final_score >= 65:

        recommendation = "RECOMMENDED"

        recommendation_color = BLUE

    elif final_score >= 50:

        recommendation = "MANUAL REVIEW"

        recommendation_color = ORANGE

    else:

        recommendation = "LOW MATCH"

        recommendation_color = RED

    # --------------------------------------------------------
    # STRENGTHS
    # --------------------------------------------------------

    strengths = []

    if skill_score >= 80:

        strengths.append(
            "Strong coverage of required skills."
        )

    elif skill_score >= 60:

        strengths.append(
            "Good coverage of required skills."
        )

    if experience_score >= 100:

        strengths.append(
            "Experience requirement appears satisfied."
        )

    if education_score >= 100:

        strengths.append(
            "Education requirement appears satisfied."
        )

    if keyword_score >= 60:

        strengths.append(
            "Strong overlap with important JD keywords."
        )

    if not strengths:

        strengths.append(
            "Some relevant information was detected."
        )

    # --------------------------------------------------------
    # RISKS
    # --------------------------------------------------------

    risks = []

    if missing:

        risks.append(
            "Missing: " +
            ", ".join(missing)
        )

    if required_years > candidate_years:

        risks.append(
            f"Experience gap: "
            f"{required_years} years required, "
            f"{candidate_years} detected."
        )

    if (
        jd_education
        and education_score == 0
    ):

        risks.append(
            "Required education was not detected."
        )

    if keyword_score < 40:

        risks.append(
            "Low JD keyword overlap."
        )

    if not risks:

        risks.append(
            "No major automated gaps detected."
        )

    return {

        "score": final_score,

        "recommendation":
            recommendation,

        "recommendation_color":
            recommendation_color,

        "jd_skills":
            jd_skills,

        "resume_skills":
            resume_skills,

        "matched":
            matched,

        "missing":
            missing,

        "skill_score":
            round(skill_score, 1),

        "keyword_score":
            round(keyword_score, 1),

        "experience_score":
            round(experience_score, 1),

        "education_score":
            round(education_score, 1),

        "required_years":
            required_years,

        "candidate_years":
            candidate_years,

        "jd_education":
            jd_education,

        "resume_education":
            resume_education,

        "categories":
            categories,

        "strengths":
            strengths,

        "risks":
            risks,

        "email":
            extract_email(resume),

        "phone":
            extract_phone(resume),

        "matched_keywords":
            matched_keywords[:20]
    }


# ============================================================
# GRADIENT CANVAS
# ============================================================

class GradientCanvas(tk.Canvas):

    def __init__(
        self,
        parent,
        color1,
        color2,
        **kwargs
    ):

        super().__init__(
            parent,
            highlightthickness=0,
            **kwargs
        )

        self.color1 = color1
        self.color2 = color2

        self.bind(
            "<Configure>",
            self.draw_gradient
        )

    def draw_gradient(self, event=None):

        width = self.winfo_width()
        height = self.winfo_height()

        if width <= 1 or height <= 1:

            return

        self.delete(
            "gradient"
        )

        r1, g1, b1 = self.winfo_rgb(
            self.color1
        )

        r2, g2, b2 = self.winfo_rgb(
            self.color2
        )

        r1 //= 256
        g1 //= 256
        b1 //= 256

        r2 //= 256
        g2 //= 256
        b2 //= 256

        for i in range(height):

            ratio = i / max(
                height - 1,
                1
            )

            r = int(
                r1 + (r2 - r1) * ratio
            )

            g = int(
                g1 + (g2 - g1) * ratio
            )

            b = int(
                b1 + (b2 - b1) * ratio
            )

            color = (
                f"#{r:02x}"
                f"{g:02x}"
                f"{b:02x}"
            )

            self.create_line(
                0,
                i,
                width,
                i,
                fill=color,
                tags="gradient"
            )

        self.tag_lower(
            "gradient"
        )


# ============================================================
# MAIN APPLICATION
# ============================================================

class ResumeIQ:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "ResumeIQ | Offline Resume Intelligence"
        )

        self.root.geometry(
            "1250x800"
        )

        self.root.minsize(
            1050,
            700
        )

        self.root.configure(
            bg=BG
        )

        self.build_ui()

    # ========================================================
    # MAIN UI
    # ========================================================

    def build_ui(self):

        # Header gradient
        header = GradientCanvas(
            self.root,
            "#111C45",
            "#32135E",
            height=100
        )

        header.pack(
            fill="x"
        )

        header.create_text(
            40,
            32,
            text="ResumeIQ",
            anchor="w",
            fill=WHITE,
            font=("Segoe UI", 25, "bold")
        )

        header.create_text(
            40,
            68,
            text="Offline • Explainable • Intelligent Candidate Screening",
            anchor="w",
            fill="#B9C6E4",
            font=("Segoe UI", 10)
        )

        header.create_text(
            1190,
            32,
            text="PRIVATE",
            anchor="e",
            fill=CYAN,
            font=("Segoe UI", 10, "bold")
        )

        header.create_text(
            1190,
            62,
            text="NO API • NO INTERNET",
            anchor="e",
            fill="#CBD5E1",
            font=("Segoe UI", 9)
        )

        # Main area
        body = tk.Frame(
            self.root,
            bg=BG
        )

        body.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        # Left
        left = tk.Frame(
            body,
            bg=BG
        )

        left.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 10)
        )

        # Right
        right = tk.Frame(
            body,
            bg=BG
        )

        right.pack(
            side="right",
            fill="both",
            expand=True,
            padx=(10, 0)
        )

        self.build_jd(left)

        self.build_resume(left)

        self.build_buttons(left)

        self.build_dashboard(right)

    # ========================================================
    # JOB DESCRIPTION
    # ========================================================

    def build_jd(self, parent):

        card = self.card(parent)

        card.pack(
            fill="both",
            expand=True,
            pady=(0, 12)
        )

        tk.Label(
            card,
            text="01",
            font=("Segoe UI", 10, "bold"),
            fg=CYAN,
            bg=CARD
        ).pack(
            anchor="w",
            padx=20,
            pady=(18, 0)
        )

        tk.Label(
            card,
            text="Job Description",
            font=("Segoe UI", 15, "bold"),
            fg=WHITE,
            bg=CARD
        ).pack(
            anchor="w",
            padx=20
        )

        tk.Label(
            card,
            text="Paste the requirements for the position",
            font=("Segoe UI", 9),
            fg=MUTED,
            bg=CARD
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 8)
        )

        self.jd_text = tk.Text(
            card,
            height=10,
            wrap="word",
            bg="#0B1020",
            fg=TEXT,
            insertbackground=WHITE,
            selectbackground=PURPLE,
            relief="flat",
            font=("Segoe UI", 10),
            padx=14,
            pady=12
        )

        self.jd_text.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(5, 20)
        )

    # ========================================================
    # RESUME
    # ========================================================

    def build_resume(self, parent):

        card = self.card(parent)

        card.pack(
            fill="both",
            expand=True,
            pady=(0, 12)
        )

        top = tk.Frame(
            card,
            bg=CARD
        )

        top.pack(
            fill="x",
            padx=20,
            pady=(18, 5)
        )

        tk.Label(
            top,
            text="02",
            font=("Segoe UI", 10, "bold"),
            fg=PURPLE,
            bg=CARD
        ).pack(
            side="left"
        )

        tk.Label(
            top,
            text="Candidate Resume",
            font=("Segoe UI", 15, "bold"),
            fg=WHITE,
            bg=CARD
        ).pack(
            side="left",
            padx=(10, 0)
        )

        load = tk.Button(
            top,
            text="LOAD .TXT",
            command=self.load_resume,
            bg="#242D4B",
            fg=CYAN,
            activebackground="#313B5D",
            activeforeground=WHITE,
            relief="flat",
            font=("Segoe UI", 9, "bold"),
            padx=12,
            pady=6,
            cursor="hand2"
        )

        load.pack(
            side="right"
        )

        tk.Label(
            card,
            text="Paste resume text or load a TXT file",
            font=("Segoe UI", 9),
            fg=MUTED,
            bg=CARD
        ).pack(
            anchor="w",
            padx=20
        )

        self.resume_text = tk.Text(
            card,
            height=10,
            wrap="word",
            bg="#0B1020",
            fg=TEXT,
            insertbackground=WHITE,
            selectbackground=PURPLE,
            relief="flat",
            font=("Segoe UI", 10),
            padx=14,
            pady=12
        )

        self.resume_text.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(5, 20)
        )

    # ========================================================
    # BUTTONS
    # ========================================================

    def build_buttons(self, parent):

        frame = tk.Frame(
            parent,
            bg=BG
        )

        frame.pack(
            fill="x"
        )

        analyze = tk.Button(
            frame,
            text="✦  ANALYZE CANDIDATE",
            command=self.analyze,
            bg=BLUE,
            fg=WHITE,
            activebackground=PURPLE,
            activeforeground=WHITE,
            relief="flat",
            font=("Segoe UI", 11, "bold"),
            padx=25,
            pady=13,
            cursor="hand2"
        )

        analyze.pack(
            side="left"
        )

        clear = tk.Button(
            frame,
            text="CLEAR",
            command=self.clear,
            bg=CARD2,
            fg=MUTED,
            activebackground="#202944",
            activeforeground=WHITE,
            relief="flat",
            font=("Segoe UI", 10, "bold"),
            padx=20,
            pady=13,
            cursor="hand2"
        )

        clear.pack(
            side="left",
            padx=10
        )

    # ========================================================
    # RIGHT DASHBOARD
    # ========================================================

    def build_dashboard(self, parent):

        card = self.card(parent)

        card.pack(
            fill="both",
            expand=True
        )

        tk.Label(
            card,
            text="SCREENING DASHBOARD",
            font=("Segoe UI", 10, "bold"),
            fg=CYAN,
            bg=CARD
        ).pack(
            anchor="w",
            padx=25,
            pady=(30, 5)
        )

        tk.Label(
            card,
            text="Intelligent Candidate Analysis",
            font=("Segoe UI", 20, "bold"),
            fg=WHITE,
            bg=CARD
        ).pack(
            anchor="w",
            padx=25
        )

        tk.Label(
            card,
            text="Transparent scoring without external AI services",
            font=("Segoe UI", 9),
            fg=MUTED,
            bg=CARD
        ).pack(
            anchor="w",
            padx=25,
            pady=(3, 20)
        )

        # Decorative gradient
        gradient = GradientCanvas(
            card,
            "#182A66",
            "#30134D",
            height=140
        )

        gradient.pack(
            fill="x",
            padx=25,
            pady=10
        )

        gradient.create_text(
            20,
            30,
            text="READY TO ANALYZE",
            anchor="w",
            fill=CYAN,
            font=("Segoe UI", 10, "bold")
        )

        gradient.create_text(
            20,
            65,
            text="Paste a JD + resume",
            anchor="w",
            fill=WHITE,
            font=("Segoe UI", 17, "bold")
        )

        gradient.create_text(
            20,
            100,
            text="Then click Analyze Candidate",
            anchor="w",
            fill="#C5D0EA",
            font=("Segoe UI", 10)
        )

        # Feature boxes
        features = tk.Frame(
            card,
            bg=CARD
        )

        features.pack(
            fill="x",
            padx=25,
            pady=20
        )

        self.feature(
            features,
            "SKILLS",
            "Required skill matching"
        )

        self.feature(
            features,
            "SCORE",
            "Weighted candidate score"
        )

        self.feature(
            features,
            "GAPS",
            "Missing requirement detection"
        )

        self.feature(
            features,
            "WHY",
            "Explainable recommendation"
        )

    # ========================================================
    # FEATURE BOX
    # ========================================================

    def feature(
        self,
        parent,
        title,
        text
    ):

        box = tk.Frame(
            parent,
            bg=CARD2
        )

        box.pack(
            fill="x",
            pady=5
        )

        tk.Label(
            box,
            text=title,
            font=("Segoe UI", 9, "bold"),
            fg=CYAN,
            bg=CARD2
        ).pack(
            anchor="w",
            padx=15,
            pady=(10, 2)
        )

        tk.Label(
            box,
            text=text,
            font=("Segoe UI", 9),
            fg=MUTED,
            bg=CARD2
        ).pack(
            anchor="w",
            padx=15,
            pady=(0, 10)
        )

    # ========================================================
    # CARD
    # ========================================================

    def card(self, parent):

        return tk.Frame(
            parent,
            bg=CARD,
            highlightbackground=BORDER,
            highlightthickness=1
        )

    # ========================================================
    # LOAD RESUME
    # ========================================================

    def load_resume(self):

        path = filedialog.askopenfilename(
            title="Select Resume",
            filetypes=[
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )

        if not path:

            return

        try:

            with open(
                path,
                "r",
                encoding="utf-8",
                errors="ignore"
            ) as file:

                content = file.read()

            self.resume_text.delete(
                "1.0",
                "end"
            )

            self.resume_text.insert(
                "1.0",
                content
            )

        except Exception as error:

            messagebox.showerror(
                "File Error",
                str(error)
            )

    # ========================================================
    # CLEAR
    # ========================================================

    def clear(self):

        self.jd_text.delete(
            "1.0",
            "end"
        )

        self.resume_text.delete(
            "1.0",
            "end"
        )

    # ========================================================
    # ANALYZE
    # ========================================================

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

        self.show_results(
            result
        )

    # ========================================================
    # RESULTS WINDOW
    # ========================================================

    def show_results(self, result):

        window = tk.Toplevel(
            self.root
        )

        window.title(
            "ResumeIQ | Candidate Report"
        )

        window.geometry(
            "1200x850"
        )

        window.minsize(
            1000,
            700
        )

        window.configure(
            bg=BG
        )

        # ----------------------------------------------------
        # Header
        # ----------------------------------------------------

        header = GradientCanvas(
            window,
            "#121F50",
            "#35115C",
            height=95
        )

        header.pack(
            fill="x"
        )

        header.create_text(
            35,
            32,
            text="Candidate Analysis",
            anchor="w",
            fill=WHITE,
            font=("Segoe UI", 22, "bold")
        )

        header.create_text(
            35,
            67,
            text="Explainable Resume Intelligence Report",
            anchor="w",
            fill="#B8C5E4",
            font=("Segoe UI", 10)
        )

        # ----------------------------------------------------
        # Scrollable area
        # ----------------------------------------------------

        canvas = tk.Canvas(
            window,
            bg=BG,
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
            bg=BG
        )

        canvas.create_window(
            (0, 0),
            window=content,
            anchor="nw"
        )

        def update_scroll(event):

            canvas.configure(
                scrollregion=canvas.bbox(
                    "all"
                )
            )

        content.bind(
            "<Configure>",
            update_scroll
        )

        # ----------------------------------------------------
        # Score Hero
        # ----------------------------------------------------

        hero = GradientCanvas(
            content,
            "#10275D",
            "#36105A",
            height=190
        )

        hero.pack(
            fill="x",
            padx=25,
            pady=25
        )

        score = result["score"]

        hero.create_text(
            35,
            35,
            text="OVERALL MATCH",
            anchor="w",
            fill=CYAN,
            font=("Segoe UI", 10, "bold")
        )

        hero.create_text(
            35,
            92,
            text=f"{score}%",
            anchor="w",
            fill=WHITE,
            font=("Segoe UI", 44, "bold")
        )

        hero.create_text(
            35,
            145,
            text="Resume-to-JD compatibility score",
            anchor="w",
            fill="#B9C6E4",
            font=("Segoe UI", 10)
        )

        # Recommendation
        hero.create_text(
            1000,
            65,
            text=result["recommendation"],
            anchor="e",
            fill=WHITE,
            font=("Segoe UI", 14, "bold")
        )

        hero.create_text(
            1000,
            95,
            text=self.short_recommendation(
                result["score"]
            ),
            anchor="e",
            fill="#C9D3EA",
            font=("Segoe UI", 9)
        )

        # ----------------------------------------------------
        # Metrics
        # ----------------------------------------------------

        metrics = tk.Frame(
            content,
            bg=BG
        )

        metrics.pack(
            fill="x",
            padx=25
        )

        self.result_metric(
            metrics,
            "SKILL MATCH",
            result["skill_score"]
        )

        self.result_metric(
            metrics,
            "KEYWORDS",
            result["keyword_score"]
        )

        self.result_metric(
            metrics,
            "EXPERIENCE",
            result["experience_score"]
        )

        self.result_metric(
            metrics,
            "EDUCATION",
            result["education_score"]
        )

        # ----------------------------------------------------
        # Candidate info
        # ----------------------------------------------------

        info = self.result_card(
            content,
            "Candidate Snapshot"
        )

        self.result_text(
            info,
            "EMAIL",
            result["email"]
        )

        self.result_text(
            info,
            "PHONE",
            result["phone"]
        )

        self.result_text(
            info,
            "EXPERIENCE",
            f"{result['candidate_years']} years detected"
        )

        # ----------------------------------------------------
        # Skills
        # ----------------------------------------------------

        matched_card = self.result_card(
            content,
            "Matched Skills"
        )

        if result["matched"]:

            self.result_text(
                matched_card,
                "MATCHED",
                "  •  ".join(
                    result["matched"]
                ),
                GREEN
            )

        else:

            self.result_text(
                matched_card,
                "MATCHED",
                "No matching skills found.",
                RED
            )

        missing_card = self.result_card(
            content,
            "Skill Gaps"
        )

        if result["missing"]:

            self.result_text(
                missing_card,
                "MISSING",
                "  •  ".join(
                    result["missing"]
                ),
                RED
            )

        else:

            self.result_text(
                missing_card,
                "MISSING",
                "No required skills appear to be missing.",
                GREEN
            )

        # ----------------------------------------------------
        # Category bars
        # ----------------------------------------------------

        category_card = self.result_card(
            content,
            "Skill Category Breakdown"
        )

        for category, data in result[
            "categories"
        ].items():

            required = len(
                data["required"]
            )

            matched = len(
                data["matched"]
            )

            percentage = (
                matched / required * 100
                if required
                else 0
            )

            row = tk.Frame(
                category_card,
                bg=CARD
            )

            row.pack(
                fill="x",
                padx=20,
                pady=7
            )

            tk.Label(
                row,
                text=category,
                width=15,
                anchor="w",
                fg=WHITE,
                bg=CARD,
                font=("Segoe UI", 9, "bold")
            ).pack(
                side="left"
            )

            bar_bg = tk.Frame(
                row,
                bg="#252F49",
                height=10
            )

            bar_bg.pack(
                side="left",
                fill="x",
                expand=True,
                padx=10
            )

            bar_bg.pack_propagate(
                False
            )

            bar = tk.Frame(
                bar_bg,
                bg=BLUE,
                width=int(
                    percentage * 4
                ),
                height=10
            )

            bar.pack(
                side="left"
            )

            tk.Label(
                row,
                text=f"{percentage:.0f}%",
                width=6,
                anchor="e",
                fg=CYAN,
                bg=CARD,
                font=("Segoe UI", 9, "bold")
            ).pack(
                side="right"
            )

        # ----------------------------------------------------
        # Strengths
        # ----------------------------------------------------

        strengths = self.result_card(
            content,
            "Why This Candidate Matches"
        )

        for item in result[
            "strengths"
        ]:

            self.result_text(
                strengths,
                "✓",
                item,
                GREEN
            )

        # ----------------------------------------------------
        # Risks
        # ----------------------------------------------------

        risks = self.result_card(
            content,
            "Recruiter Attention Points"
        )

        for item in result[
            "risks"
        ]:

            self.result_text(
                risks,
                "!",
                item,
                ORANGE
            )

        # ----------------------------------------------------
        # Keywords
        # ----------------------------------------------------

        keywords = self.result_card(
            content,
            "Important JD Keywords Detected"
        )

        self.result_text(
            keywords,
            "KEYWORDS",
            ", ".join(
                result["matched_keywords"]
            )
            if result["matched_keywords"]
            else "No significant overlap detected."
        )

        # ----------------------------------------------------
        # Explanation
        # ----------------------------------------------------

        explanation = self.result_card(
            content,
            "Explainable Decision"
        )

        tk.Label(
            explanation,
            text=self.explanation(result),
            bg=CARD,
            fg=TEXT,
            font=("Segoe UI", 10),
            wraplength=1000,
            justify="left"
        ).pack(
            anchor="w",
            padx=20,
            pady=(5, 20)
        )

        # ----------------------------------------------------
        # Footer
        # ----------------------------------------------------

        footer = tk.Label(
            content,
            text=(
                "ResumeIQ • Offline Screening Engine • "
                "Python Standard Library"
            ),
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 9)
        )

        footer.pack(
            pady=25
        )

    # ========================================================
    # RESULT METRIC
    # ========================================================

    def result_metric(
        self,
        parent,
        title,
        value
    ):

        box = tk.Frame(
            parent,
            bg=CARD,
            highlightbackground=BORDER,
            highlightthickness=1
        )

        box.pack(
            side="left",
            fill="x",
            expand=True,
            padx=5,
            pady=10
        )

        tk.Label(
            box,
            text=f"{value:.0f}%",
            bg=CARD,
            fg=WHITE,
            font=("Segoe UI", 20, "bold")
        ).pack(
            pady=(14, 2)
        )

        tk.Label(
            box,
            text=title,
            bg=CARD,
            fg=MUTED,
            font=("Segoe UI", 8, "bold")
        ).pack(
            pady=(0, 14)
        )

    # ========================================================
    # RESULT CARD
    # ========================================================

    def result_card(
        self,
        parent,
        title
    ):

        card = tk.Frame(
            parent,
            bg=CARD,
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
            bg=CARD,
            fg=WHITE,
            font=("Segoe UI", 13, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=(17, 10)
        )

        return card

    # ========================================================
    # RESULT TEXT
    # ========================================================

    def result_text(
        self,
        parent,
        label,
        text,
        color=TEXT
    ):

        row = tk.Frame(
            parent,
            bg=CARD
        )

        row.pack(
            fill="x",
            padx=20,
            pady=4
        )

        tk.Label(
            row,
            text=label,
            width=12,
            anchor="w",
            bg=CARD,
            fg=MUTED,
            font=("Segoe UI", 8, "bold")
        ).pack(
            side="left"
        )

        tk.Label(
            row,
            text=text,
            anchor="w",
            justify="left",
            bg=CARD,
            fg=color,
            font=("Segoe UI", 10),
            wraplength=900
        ).pack(
            side="left",
            fill="x",
            expand=True
        )

    # ========================================================
    # RECOMMENDATION
    # ========================================================

    def short_recommendation(
        self,
        score
    ):

        if score >= 80:

            return "Strong candidate alignment"

        elif score >= 65:

            return "Good candidate alignment"

        elif score >= 50:

            return "Requires manual review"

        return "Low requirement alignment"

    # ========================================================
    # EXPLANATION
    # ========================================================

    def explanation(
        self,
        result
    ):

        score = result["score"]

        text = (
            f"The candidate received an overall score of "
            f"{score}%. "
        )

        text += (
            f"The resume matches "
            f"{result['skill_score']:.0f}% of the "
            f"identified job skills. "
        )

        text += (
            f"Keyword relevance is "
            f"{result['keyword_score']:.0f}%. "
        )

        if result[
            "experience_score"
        ] >= 100:

            text += (
                "The detected experience satisfies "
                "the stated requirement. "
            )

        else:

            text += (
                "The experience requirement may need "
                "additional verification. "
            )

        if result[
            "missing"
        ]:

            text += (
                "The main gaps identified are: "
                + ", ".join(
                    result["missing"]
                )
                + "."
            )

        else:

            text += (
                "No major skill gaps were identified."
            )

        return text

    # ========================================================
    # CLEAR
    # ========================================================

    # already defined above


# ============================================================
# START APPLICATION
# ============================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = ResumeIQ(
        root
    )

    # Load demonstration data
    app.jd_text.insert(
        "1.0",
        SAMPLE_JD
    )

    app.resume_text.insert(
        "1.0",
        SAMPLE_RESUME
    )

    root.mainloop()