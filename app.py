import streamlit as st
import pandas as pd
import re
from datetime import date
from io import BytesIO

# HerComeback AI — interactive career re-entry prototype
# Demo note: this prototype uses local sample data and transparent rule-based matching.
# Add production authentication, a database, live job APIs and an LLM provider before public launch.

st.set_page_config(page_title="HerComeback AI", page_icon="🌷", layout="wide")

PURPLE = "#7651A8"
SKILL_LIBRARY = {
    "Data Analyst": {
        "skills": ["Excel", "SQL", "Power BI", "Python", "Data Visualization", "Statistics"],
        "courses": [
            ("Excel Skills for Business", "Coursera", "https://www.coursera.org/specializations/excel"),
            ("SQL for Data Science", "Coursera", "https://www.coursera.org/learn/sql-for-data-science"),
            ("Power BI learning paths", "Microsoft Learn", "https://learn.microsoft.com/training/powerplatform/power-bi/"),
            ("Python for Everybody", "Coursera", "https://www.coursera.org/specializations/python"),
        ],
        "pivots": ["Business Intelligence Analyst", "Reporting Analyst", "Operations Analyst"]
    },
    "HR / Talent Acquisition": {
        "skills": ["Recruitment", "Communication", "Excel", "HR Analytics", "Interviewing", "HRIS"],
        "courses": [
            ("Human Resource Management", "Coursera", "https://www.coursera.org/learn/human-resources-management"),
            ("Excel Skills for Business", "Coursera", "https://www.coursera.org/specializations/excel"),
            ("People Analytics", "AIHR", "https://www.aihr.com/people-analytics/"),
        ],
        "pivots": ["Recruitment Coordinator", "People Operations Associate", "Learning & Development Coordinator"]
    },
    "Digital Marketing": {
        "skills": ["SEO", "Content Marketing", "Social Media", "Google Analytics", "Copywriting", "Campaign Management"],
        "courses": [
            ("Fundamentals of Digital Marketing", "Google", "https://skillshop.withgoogle.com/"),
            ("SEO Training", "HubSpot Academy", "https://academy.hubspot.com/courses/seo-training"),
            ("Social Media Marketing", "Coursera", "https://www.coursera.org/specializations/social-media-marketing"),
        ],
        "pivots": ["Content Strategist", "SEO Executive", "Social Media Manager"]
    },
    "Project Management": {
        "skills": ["Project Planning", "Stakeholder Management", "Agile", "Communication", "Risk Management", "Excel"],
        "courses": [
            ("Google Project Management", "Coursera", "https://www.coursera.org/professional-certificates/google-project-management"),
            ("Agile with Atlassian Jira", "Atlassian University", "https://university.atlassian.com/"),
        ],
        "pivots": ["Project Coordinator", "PMO Analyst", "Operations Coordinator"]
    },
    "Software / IT": {
        "skills": ["Python", "SQL", "Git", "Problem Solving", "HTML/CSS", "Cloud Fundamentals"],
        "courses": [
            ("Python for Everybody", "Coursera", "https://www.coursera.org/specializations/python"),
            ("GitHub Skills", "GitHub", "https://skills.github.com/"),
            ("Azure Fundamentals", "Microsoft Learn", "https://learn.microsoft.com/training/azure/"),
        ],
        "pivots": ["QA Analyst", "Technical Support Analyst", "Junior Python Developer"]
    },
    "Administration / Operations": {
        "skills": ["Excel", "Communication", "Documentation", "Scheduling", "Vendor Management", "Process Improvement"],
        "courses": [
            ("Excel Skills for Business", "Coursera", "https://www.coursera.org/specializations/excel"),
            ("Business Foundations", "Coursera", "https://www.coursera.org/specializations/wharton-business-foundations"),
        ],
        "pivots": ["Operations Executive", "Administrative Coordinator", "Customer Success Associate"]
    },
}

DEMO_JOBS = [
    {"title":"Junior Data Analyst","company":"Northstar Insights","role":"Data Analyst","location":"Remote / India","type":"Remote","skills":"Excel, SQL, Power BI, Data Visualization","platform":"LinkedIn","url":"https://www.linkedin.com/jobs/"},
    {"title":"Recruitment Coordinator","company":"PeopleFirst Services","role":"HR / Talent Acquisition","location":"Delhi NCR","type":"Hybrid","skills":"Recruitment, Communication, Excel, Interviewing","platform":"Naukri","url":"https://www.naukri.com/"},
    {"title":"Digital Marketing Executive","company":"BrightPath Media","role":"Digital Marketing","location":"Remote / India","type":"Remote","skills":"SEO, Content Marketing, Social Media, Copywriting","platform":"Indeed","url":"https://in.indeed.com/"},
    {"title":"Project Coordinator","company":"CivicWorks","role":"Project Management","location":"New Delhi","type":"Hybrid","skills":"Project Planning, Communication, Agile, Excel","platform":"LinkedIn","url":"https://www.linkedin.com/jobs/"},
    {"title":"Operations Associate","company":"SageBridge","role":"Administration / Operations","location":"Gurugram","type":"On-site","skills":"Excel, Documentation, Scheduling, Process Improvement","platform":"Foundit","url":"https://www.foundit.in/"},
    {"title":"QA Analyst - Entry Level","company":"CloudHarbor Tech","role":"Software / IT","location":"Remote / India","type":"Remote","skills":"Problem Solving, Git, SQL, Python","platform":"Wellfound","url":"https://wellfound.com/jobs"},
]

def init_state():
    defaults = {
        "profile": {}, "resume_text": "", "completed": set(),
        "interview_answers": {}, "nav": "Dashboard"
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

def normalise(text):
    return re.sub(r"[^a-z0-9+#. ]", " ", str(text).lower())

def profile_skills():
    p = st.session_state.profile
    raw = p.get("skills", "")
    return {x.strip().lower() for x in re.split(r"[,;\n]", raw) if x.strip()}

def role_skills(role):
    return SKILL_LIBRARY.get(role, {}).get("skills", [])

def skill_analysis(role, extra_text=""):
    required = role_skills(role)
    existing = profile_skills()
    corpus = normalise(" ".join([st.session_state.profile.get("experience", ""),
                                st.session_state.profile.get("education", ""),
                                st.session_state.profile.get("skills", ""),
                                extra_text]))
    matched, gaps = [], []
    for skill in required:
        s = skill.lower()
        if s in existing or s in corpus:
            matched.append(skill)
        else:
            gaps.append(skill)
    return matched, gaps

def make_resume():
    p = st.session_state.profile
    full_name = p.get("name", "Your Name")
    target = p.get("target_role", "Target Role")
    skills = p.get("skills", "")
    experience = p.get("experience", "")
    education = p.get("education", "")
    summary = p.get("summary", "")
    return f"""{full_name.upper()}
{p.get('email','')} | {p.get('city','')} | {p.get('linkedin','')}

PROFESSIONAL SUMMARY
{summary or f"Motivated professional targeting a {target} role, bringing prior experience, transferable capabilities and a commitment to continuous learning."}

CORE SKILLS
{skills}

PROFESSIONAL EXPERIENCE
{experience or "Add your previous roles, responsibilities and measurable achievements here."}

EDUCATION
{education or "Add your education details here."}

CAREER RE-ENTRY
Career break: {p.get('break_duration','Not specified')}
Career direction: {target}
""".strip()

def text_download(name, content):
    st.download_button("⬇️ Download resume (.txt)", content, file_name=name, mime="text/plain", use_container_width=True)

init_state()

with st.sidebar:
    st.markdown(f"<h2 style='color:{PURPLE};margin-bottom:0'>🌷 HerComeback AI</h2><small>Career re-entry starts here</small>", unsafe_allow_html=True)
    st.divider()
    pages = ["Dashboard", "My Profile", "Upload Resume", "ATS Resume Builder",
             "Skill Gap Analysis", "Upskill & Career Pivots", "Find a Job",
             "Mock Interview", "My Progress"]
    selected = st.radio("Navigate", pages, index=pages.index(st.session_state.nav))
    st.session_state.nav = selected
    st.divider()
    st.caption("A supportive space to turn experience into your next opportunity.")
    st.caption("Prototype • Demo data")

st.markdown("""
<style>
:root { --primary-color: #7651A8; }
.block-container {padding-top: 1.8rem; padding-bottom: 3rem;}
.hero {background:linear-gradient(120deg,#f3eafa,#fff4f8);padding:26px 30px;border-radius:18px;border:1px solid #eadcf5;}
.hero h1 {color:#56377f;margin:0;font-size:2.15rem;}
.hero p {color:#594d63;margin:8px 0 0 0;font-size:1.02rem;}
div[data-testid="stMetric"] {background:#fbf8fe;border:1px solid #eee4f5;padding:14px;border-radius:14px;}
</style>
""", unsafe_allow_html=True)

page = st.session_state.nav
p = st.session_state.profile

if page == "Dashboard":
    st.markdown("<div class='hero'><h1>Your next chapter starts here. 🌷</h1><p>A practical, judgment-free companion for your career comeback.</p></div>", unsafe_allow_html=True)
    st.write("")
    name = p.get("name", "there")
    st.subheader(f"Welcome, {name}!" if p else "Welcome! Let's build your comeback plan.")
    c1,c2,c3 = st.columns(3)
    c1.metric("Profile", "Ready" if p else "Not started")
    c2.metric("Target role", p.get("target_role","Choose a role"))
    c3.metric("Milestones", f"{len(st.session_state.completed)}/5")
    st.subheader("Your career comeback journey")
    tasks = [
        ("Complete your profile","My Profile"),
        ("Upload or review your resume","Upload Resume"),
        ("Identify skill gaps","Skill Gap Analysis"),
        ("Explore learning pathways","Upskill & Career Pivots"),
        ("Practise an interview","Mock Interview")
    ]
    for label, destination in tasks:
        done = label in st.session_state.completed
        col1,col2 = st.columns([5,1])
        col1.write(("✅ " if done else "○ ") + label)
        if col2.button("Open", key="dash_"+destination):
            st.session_state.nav = destination
            st.rerun()
    st.info("Start with **My Profile**. Your details will personalise the recommendations across the prototype.")
    st.caption("Demo notice: this prototype stores information only in the current app session. It is not a production account system.")

elif page == "My Profile":
    st.title("My Profile")
    st.write("Tell us about your experience, career break and the role you want to pursue.")
    with st.form("profile_form"):
        a,b = st.columns(2)
        name = a.text_input("Full name", p.get("name",""))
        email = b.text_input("Email", p.get("email",""))
        city = a.text_input("City / preferred location", p.get("city",""))
        linkedin = b.text_input("LinkedIn URL (optional)", p.get("linkedin",""))
        education = st.text_area("Education", p.get("education",""), placeholder="Degree, institution, year...")
        experience = st.text_area("Previous work experience", p.get("experience",""), height=130,
                                   placeholder="Role, organisation, responsibilities, achievements...")
        skills = st.text_area("Current skills (comma-separated)", p.get("skills",""),
                              placeholder="Excel, communication, project coordination...")
        d,e = st.columns(2)
        break_duration = d.selectbox("Career break duration",
            ["Not on a break","Less than 1 year","1–3 years","3–5 years","5–10 years","More than 10 years"],
            index=["Not on a break","Less than 1 year","1–3 years","3–5 years","5–10 years","More than 10 years"].index(p.get("break_duration","Not on a break")))
        target_role = e.selectbox("Target career area", list(SKILL_LIBRARY.keys()),
            index=list(SKILL_LIBRARY.keys()).index(p.get("target_role","Data Analyst")))
        summary = st.text_area("Professional introduction (optional)", p.get("summary",""),
                               placeholder="A short description of your strengths and career interests...")
        submitted = st.form_submit_button("Save my profile", type="primary", use_container_width=True)
    if submitted:
        st.session_state.profile = {"name":name,"email":email,"city":city,"linkedin":linkedin,
            "education":education,"experience":experience,"skills":skills,
            "break_duration":break_duration,"target_role":target_role,"summary":summary}
        st.session_state.completed.add("Complete your profile")
        st.success("Profile saved for this session. Your recommendations are now personalised.")

elif page == "Upload Resume":
    st.title("Upload & Review Your Resume")
    st.write("Upload a PDF or DOCX resume, or paste its text below. The extracted text can support your skill analysis.")
    uploaded = st.file_uploader("Choose a resume", type=["pdf","docx","txt"])
    extracted = ""
    if uploaded:
        if uploaded.name.lower().endswith(".txt"):
            extracted = uploaded.getvalue().decode("utf-8", errors="ignore")
        elif uploaded.name.lower().endswith(".pdf"):
            try:
                from pypdf import PdfReader
                reader = PdfReader(uploaded)
                extracted = "\n".join(page.extract_text() or "" for page in reader.pages)
            except Exception as ex:
                st.error(f"Could not read this PDF: {ex}")
        elif uploaded.name.lower().endswith(".docx"):
            try:
                from docx import Document
                doc = Document(uploaded)
                extracted = "\n".join(par.text for par in doc.paragraphs)
            except Exception as ex:
                st.error(f"Could not read this DOCX: {ex}")
    pasted = st.text_area("Or paste resume text", value=extracted or st.session_state.resume_text, height=240)
    if st.button("Analyse and save resume text", type="primary"):
        st.session_state.resume_text = pasted
        st.session_state.completed.add("Upload or review your resume")
        st.success("Resume text saved in this session.")
    if st.session_state.resume_text:
        st.subheader("Resume text preview")
        st.text_area("Extracted content", st.session_state.resume_text, height=220, disabled=True)
        found = [s for roles in SKILL_LIBRARY.values() for s in roles["skills"]
                 if s.lower() in normalise(st.session_state.resume_text)]
        st.write("Potential skills detected:", ", ".join(sorted(set(found))) if found else "No catalogue skills detected yet.")
    st.caption("PDF extraction works for text-based PDFs. Scanned image PDFs may require OCR, which is not included in this prototype.")

elif page == "ATS Resume Builder":
    st.title("ATS-Friendly Resume Builder")
    st.write("Generate a clean, single-column resume draft using your profile. Review every detail before applying.")
    if not p:
        st.warning("Please complete My Profile first.")
    else:
        st.success(f"Draft tailored towards: {p.get('target_role')}")
        resume = make_resume()
        st.text_area("Resume preview", resume, height=420)
        text_download("HerComeback_ATS_Resume.txt", resume)
        st.caption("ATS tip: use standard headings, clear dates, relevant keywords and measurable achievements. Avoid tables, graphics and columns in the final resume.")
        if st.button("Mark resume milestone complete"):
            st.session_state.completed.add("Upload or review your resume")
            st.success("Milestone updated.")

elif page == "Skill Gap Analysis":
    st.title("Career & Skill-Gap Analysis")
    role = st.selectbox("Choose the role to compare against", list(SKILL_LIBRARY.keys()),
        index=list(SKILL_LIBRARY.keys()).index(p.get("target_role","Data Analyst")))
    extra = st.text_area("Optional: paste a target job description", height=120,
                         placeholder="Paste the responsibilities and requirements from a job description...")
    matched, gaps = skill_analysis(role, extra)
    total = max(len(matched)+len(gaps),1)
    score = round(100*len(matched)/total)
    x,y,z = st.columns(3)
    x.metric("Skills matched", len(matched))
    y.metric("Skills to build", len(gaps))
    z.metric("Current alignment", f"{score}%")
    st.progress(score/100)
    left,right = st.columns(2)
    with left:
        st.subheader("Your matching strengths")
        if matched:
            for s in matched: st.success("✓ "+s)
        else: st.info("Add skills and experience in My Profile to see matches.")
    with right:
        st.subheader("Suggested skills to develop")
        if gaps:
            for s in gaps: st.warning("＋ "+s)
        else: st.success("No catalogue gaps detected. Compare with a specific job description for a more detailed review.")
    st.caption("Prototype method: transparent keyword matching against a small role-skill catalogue. This is not a validated hiring assessment or a full transformer-based NLP model.")
    if st.button("Mark skill analysis complete"):
        st.session_state.completed.add("Identify skill gaps")
        st.success("Milestone updated.")

elif page == "Upskill & Career Pivots":
    st.title("Upskill & Explore Career Pivots")
    role = st.selectbox("Select your target career area", list(SKILL_LIBRARY.keys()),
        index=list(SKILL_LIBRARY.keys()).index(p.get("target_role","Data Analyst")))
    matched,gaps = skill_analysis(role)
    info = SKILL_LIBRARY[role]
    st.subheader("Recommended learning pathway")
    course_list = info["courses"]
    for course, provider, url in course_list:
        st.markdown(f"**{course}** — {provider}  \n[Explore course]({url})")
    st.subheader("Skills to prioritise")
    st.write(", ".join(gaps) if gaps else "Build depth in the role's core skills and compare against a real job description.")
    st.subheader("Potential career pivots")
    cols = st.columns(len(info["pivots"]))
    for col, pivot in zip(cols, info["pivots"]):
        with col:
            st.markdown(f"<div style='background:#f7f1fb;border:1px solid #eadcf5;border-radius:12px;padding:14px;min-height:95px'><b>{pivot}</b><br><small>Related pathway</small></div>", unsafe_allow_html=True)
    st.info("Course links lead to provider learning pages. Check current fees, eligibility and course availability before enrolling.")
    if st.button("Mark learning pathway explored"):
        st.session_state.completed.add("Explore learning pathways")
        st.success("Milestone updated.")

elif page == "Find a Job":
    st.title("Find Opportunities")
    st.write("Explore illustrative role matches and continue to job platforms to search current vacancies.")
    role_filter = st.selectbox("Career area", ["All"]+list(SKILL_LIBRARY.keys()),
        index=(["All"]+list(SKILL_LIBRARY.keys())).index(p.get("target_role","Data Analyst")) if p.get("target_role") else 0)
    work_filter = st.selectbox("Work arrangement", ["All","Remote","Hybrid","On-site"])
    jobs = pd.DataFrame(DEMO_JOBS)
    if role_filter != "All": jobs = jobs[jobs["role"] == role_filter]
    if work_filter != "All": jobs = jobs[jobs["type"] == work_filter]
    if jobs.empty:
        st.info("No sample roles match these filters. Try another career area or work arrangement.")
    for _, job in jobs.iterrows():
        with st.container(border=True):
            a,b = st.columns([4,1])
            a.subheader(job["title"])
            a.write(f"**{job['company']}** · {job['location']} · {job['type']}")
            a.caption(f"Skills: {job['skills']}")
            b.markdown(f"[Search on {job['platform']}]({job['url']})")
    st.caption("Important: these are illustrative sample role cards, not verified live vacancies or employer endorsements. The platform links open job-search portals, not specific vacancy applications.")
    st.subheader("Search more live vacancies")
    q = st.text_input("Role or keyword", p.get("target_role",""))
    if q:
        from urllib.parse import quote_plus
        query = quote_plus(q)
        st.markdown(f"- [LinkedIn jobs search](https://www.linkedin.com/jobs/search/?keywords={query})")
        st.markdown(f"- [Indeed India search](https://in.indeed.com/jobs?q={query})")
        st.markdown(f"- [Naukri search](https://www.naukri.com/{query.replace('+','-')}-jobs)")
    st.session_state.completed.add("Explore job opportunities")

elif page == "Mock Interview":
    st.title("Supportive Mock Interview")
    role = p.get("target_role","Data Analyst")
    questions = [
        "Tell me about your professional journey and the strengths you would bring to this role.",
        "What motivated you to return to work at this stage of your career?",
        "Describe a time you solved a problem or managed competing priorities.",
        f"What have you done recently to refresh your skills for a {role} role?",
        "How would you approach learning a new tool or process in your first month?"
    ]
    st.write(f"Practise for a **{role}** opportunity. Answer in your own words; your career break does not diminish the experience you bring.")
    q_index = st.selectbox("Choose a question", list(range(len(questions))), format_func=lambda i: f"Question {i+1}")
    st.info(questions[q_index])
    answer = st.text_area("Your answer", st.session_state.interview_answers.get(q_index,""), height=180,
                          placeholder="Write your answer using the situation, action and result structure...")
    if st.button("Save my practice answer", type="primary"):
        st.session_state.interview_answers[q_index] = answer
        st.session_state.completed.add("Practise an interview")
        st.success("Answer saved for this session.")
    if answer:
        st.subheader("Self-review checklist")
        st.write("- Did I explain the situation clearly?")
        st.write("- Did I describe my own actions and skills?")
        st.write("- Did I include an outcome or learning?")
        st.write("- Did I connect my example to the target role?")
        st.caption("This prototype provides a structured practice exercise, not automated AI scoring or hiring evaluation.")

elif page == "My Progress":
    st.title("My Comeback Progress")
    milestones = ["Complete your profile","Upload or review your resume","Identify skill gaps",
                  "Explore learning pathways","Practise an interview"]
    done = len([m for m in milestones if m in st.session_state.completed])
    st.metric("Milestones completed", f"{done} / {len(milestones)}")
    st.progress(done/len(milestones))
    for m in milestones:
        st.write(("✅ " if m in st.session_state.completed else "⬜ ") + m)
    st.subheader("Your next step")
    next_steps = [m for m in milestones if m not in st.session_state.completed]
    st.info(next_steps[0] if next_steps else "You have completed all prototype milestones. Keep refining your profile and practising.")
    st.caption("Progress is session-based and resets when the app session is cleared. Persistent accounts and database storage are future enhancements.")

st.divider()
st.caption("HerComeback AI • AI for Social Impact • Supporting SDG 5, SDG 8 and SDG 10")
