import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import plotly.express as px
from datetime import date

st.set_page_config(page_title="SkillBridge AI | Career Readiness", page_icon="🌱", layout="wide", initial_sidebar_state="expanded")

TECH = {
    "Python": ("Can you use variables, conditions, loops, functions and basic collections?", "Practise Python fundamentals, solve small problems and build a command-line project."),
    "Java": ("Can you write classes, methods, loops and simple object-oriented programs?", "Practise OOP, collections and exception handling; build a small student-management program."),
    "C / C++": ("Can you use data types, functions, arrays, pointers or references and basic OOP?", "Practise core syntax and memory concepts, then implement small algorithms."),
    "JavaScript": ("Can you use variables, functions, arrays, objects and asynchronous basics?", "Build interactive browser features and practise DOM events and fetch requests."),
    "HTML & CSS": ("Can you structure a webpage and style a responsive layout?", "Create a responsive portfolio page using semantic HTML, Flexbox and Grid."),
    "React": ("Can you build reusable components and manage props, state and events?", "Build a small multi-page interface and practise components, hooks and forms."),
    "SQL & Databases": ("Can you query, filter, join and group relational data?", "Practise SELECT, JOIN, GROUP BY and database design using sample datasets."),
    "Data Structures & Algorithms": ("Can you work with arrays, strings, stacks, queues, trees and searching/sorting?", "Solve beginner problems regularly and explain time and space complexity."),
    "Statistics & Probability": ("Can you interpret averages, variation, probability and distributions?", "Revise descriptive statistics and probability using a real dataset."),
    "Machine Learning": ("Can you explain features, labels, training, testing and model evaluation?", "Build a small supervised-learning project and explain its evaluation metrics."),
    "Data Analysis": ("Can you clean, explore and interpret a dataset?", "Use a public dataset to clean missing values, find patterns and write conclusions."),
    "Data Visualisation": ("Can you choose suitable charts and communicate insights accurately?", "Create clear charts and write a one-sentence insight for each visual."),
    "Cloud Computing": ("Can you explain cloud service models and deploy a basic application?", "Learn IaaS, PaaS and SaaS, then deploy a simple project using a cloud free tier."),
    "Networking": ("Can you explain IP addresses, DNS, HTTP, routing and client-server communication?", "Learn networking fundamentals and practise reading basic network diagrams."),
    "Cybersecurity": ("Can you explain common security risks and safe defensive practices?", "Study security fundamentals, authentication, access control and secure coding."),
    "Linux & Command Line": ("Can you navigate folders, manage files and use common shell commands?", "Practise navigation, permissions, processes and simple shell scripts."),
    "Software Testing": ("Can you write test cases and distinguish functional and regression testing?", "Create test cases for a sample application and report bugs clearly."),
    "UI/UX & Prototyping": ("Can you understand user needs and create a clear wireframe or prototype?", "Interview a user, sketch a simple flow and test a clickable prototype."),
    "DevOps & CI/CD": ("Can you explain version control, build pipelines and automated deployment?", "Learn Git workflows and create a basic automated test/build pipeline."),
    "APIs & Backend": ("Can you explain REST APIs, HTTP methods, JSON and server-side logic?", "Build a small API with input validation and connect it to a database.")
}
SOFT = {
    "Communication": ("Can you explain ideas clearly, listen actively and ask useful questions?", "Practise a two-minute explanation and summarise someone else's idea before replying."),
    "Teamwork": ("Can you share responsibilities, cooperate and respect different viewpoints?", "Work on a group task with agreed roles, deadlines and constructive feedback."),
    "Problem Solving": ("Can you break a difficult task into smaller steps and test possible solutions?", "Define the problem, list options, test one solution and review the result."),
    "Critical Thinking": ("Can you check evidence, identify assumptions and compare alternatives?", "Compare two sources on a topic and write an evidence-based conclusion."),
    "Adaptability": ("Can you learn a new tool or adjust when requirements change?", "Try a new tool or approach and record what you learned."),
    "Time Management": ("Can you prioritise tasks and complete them by a planned deadline?", "Plan three priority tasks each day and review progress."),
    "Leadership": ("Can you help a group set goals, coordinate work and support others?", "Coordinate a small group activity and practise delegation and follow-up."),
    "Creativity": ("Can you generate different ideas and develop a useful solution?", "Brainstorm three approaches to a problem and prototype one."),
    "Learning Agility": ("Can you learn independently from documentation, feedback and practice?", "Choose one topic, follow a learning resource and explain what you learned."),
    "Professionalism": ("Can you act responsibly, meet commitments and respond respectfully?", "Practise clear updates, reliable deadlines and respectful feedback.")
}
CAREERS = {
    "Software Developer": {"Python":3,"Java":3,"C / C++":2,"Data Structures & Algorithms":4,"SQL & Databases":3,"Software Testing":3,"Problem Solving":4,"Teamwork":4,"Communication":3,"Learning Agility":4},
    "Frontend Developer": {"HTML & CSS":5,"JavaScript":5,"React":4,"UI/UX & Prototyping":3,"Software Testing":3,"Creativity":4,"Problem Solving":4,"Communication":3,"Teamwork":3},
    "Backend Developer": {"Python":4,"Java":4,"SQL & Databases":4,"APIs & Backend":5,"Linux & Command Line":3,"Cloud Computing":3,"Software Testing":4,"Problem Solving":4,"Teamwork":3},
    "Full-Stack Developer": {"HTML & CSS":4,"JavaScript":4,"React":4,"Python":3,"APIs & Backend":4,"SQL & Databases":4,"Software Testing":3,"Problem Solving":4,"Communication":3},
    "Mobile App Developer": {"Java":3,"JavaScript":3,"React":3,"APIs & Backend":3,"SQL & Databases":3,"Software Testing":3,"UI/UX & Prototyping":3,"Problem Solving":4,"Learning Agility":4},
    "Data Analyst": {"Python":3,"SQL & Databases":5,"Data Analysis":5,"Statistics & Probability":4,"Data Visualisation":5,"Communication":4,"Critical Thinking":4,"Problem Solving":4},
    "Data Scientist": {"Python":5,"SQL & Databases":3,"Data Analysis":5,"Statistics & Probability":5,"Machine Learning":4,"Data Visualisation":3,"Critical Thinking":4,"Problem Solving":4},
    "AI / ML Engineer": {"Python":5,"Data Structures & Algorithms":4,"Machine Learning":5,"Statistics & Probability":4,"APIs & Backend":3,"Cloud Computing":3,"Problem Solving":5,"Learning Agility":4},
    "Business Intelligence Developer": {"SQL & Databases":5,"Data Analysis":4,"Data Visualisation":5,"Statistics & Probability":3,"Communication":4,"Critical Thinking":4},
    "Cybersecurity Analyst": {"Cybersecurity":5,"Networking":4,"Linux & Command Line":4,"Python":3,"Critical Thinking":5,"Problem Solving":4,"Communication":3,"Learning Agility":4},
    "Penetration Testing (Ethical)": {"Cybersecurity":5,"Networking":4,"Linux & Command Line":5,"Python":3,"C / C++":2,"Critical Thinking":5,"Professionalism":5},
    "Cloud Engineer": {"Cloud Computing":5,"Linux & Command Line":4,"Networking":4,"Python":3,"DevOps & CI/CD":4,"APIs & Backend":3,"Problem Solving":4,"Learning Agility":4},
    "DevOps Engineer": {"Linux & Command Line":5,"Cloud Computing":4,"DevOps & CI/CD":5,"Python":3,"Networking":3,"Software Testing":4,"Teamwork":4,"Problem Solving":4},
    "QA / Test Engineer": {"Software Testing":5,"Python":3,"Java":3,"SQL & Databases":3,"Data Structures & Algorithms":2,"Critical Thinking":5,"Communication":4,"Time Management":4},
    "UI/UX Designer": {"UI/UX & Prototyping":5,"HTML & CSS":2,"Data Analysis":2,"Creativity":5,"Communication":4,"Teamwork":4,"Problem Solving":4,"Critical Thinking":4},
    "Product Manager (Tech)": {"Data Analysis":3,"SQL & Databases":2,"UI/UX & Prototyping":3,"Communication":5,"Leadership":4,"Problem Solving":5,"Critical Thinking":5,"Teamwork":5,"Time Management":4},
    "Database Administrator": {"SQL & Databases":5,"Linux & Command Line":4,"Cloud Computing":3,"Networking":3,"Python":2,"Critical Thinking":4,"Problem Solving":4,"Professionalism":4},
    "Network Engineer": {"Networking":5,"Linux & Command Line":3,"Cloud Computing":3,"Cybersecurity":3,"Python":2,"Problem Solving":4,"Communication":3,"Teamwork":3},
    "Game Developer": {"C / C++":5,"Python":2,"JavaScript":2,"Data Structures & Algorithms":4,"Software Testing":3,"Creativity":4,"Problem Solving":5,"Teamwork":4},
    "Technical Support / IT Support": {"Networking":3,"Linux & Command Line":3,"Cybersecurity":2,"SQL & Databases":2,"Communication":5,"Problem Solving":5,"Adaptability":4,"Professionalism":5}
}
PROJECTS = {
    "Software Developer":"Build a student task manager with authentication, CRUD features and tests.",
    "Frontend Developer":"Build a responsive college-event website with accessible forms and interactive filters.",
    "Backend Developer":"Create a REST API for a library system with validation and database storage.",
    "Full-Stack Developer":"Build a placement-preparation portal with a frontend, API and database.",
    "Mobile App Developer":"Prototype a campus timetable or reminder app with local data storage.",
    "Data Analyst":"Analyse a public dataset and present five findings in a dashboard.",
    "Data Scientist":"Train and evaluate a beginner prediction model using a public dataset.",
    "AI / ML Engineer":"Build a small text or image classification demo and expose it through an API.",
    "Business Intelligence Developer":"Create a business dashboard with filters, KPIs and written insights.",
    "Cybersecurity Analyst":"Create a defensive security checklist and analyse sample security logs.",
    "Penetration Testing (Ethical)":"Set up a legal practice lab and write a responsible vulnerability report.",
    "Cloud Engineer":"Deploy a simple web application and document its architecture and monitoring.",
    "DevOps Engineer":"Create a Git-based CI pipeline that runs tests automatically.",
    "QA / Test Engineer":"Prepare test cases, automate a few checks and write a sample bug report.",
    "UI/UX Designer":"Research a campus problem and create a tested clickable prototype.",
    "Product Manager (Tech)":"Write a product brief, user stories and a prioritised feature roadmap.",
    "Database Administrator":"Design a relational database, add indexes and document a backup plan.",
    "Network Engineer":"Design and document a small office network topology in a simulator.",
    "Game Developer":"Create a small 2D game with scoring, levels and basic testing.",
    "Technical Support / IT Support":"Create a troubleshooting knowledge base for common student IT issues."
}
LEVELS = {1:"Not tried yet",2:"Need guidance",3:"Can do basic tasks",4:"Can work independently",5:"Confident / can guide others"}
ALL_SKILLS = {**TECH, **SOFT}


# ------------------------- SESSION STATE -------------------------
if "ratings" not in st.session_state:
    st.session_state.ratings = {s: 1 for s in ALL_SKILLS}
if "career" not in st.session_state:
    st.session_state.career = "Data Analyst"
if "completed" not in st.session_state:
    st.session_state.completed = False
if "student_name" not in st.session_state:
    st.session_state.student_name = ""

# ------------------------- STYLE / HTML --------------------------
def inject_css():
    try:
        with open("assets/style.css", encoding="utf-8") as f:
            st.markdown("<style>" + f.read() + "</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass

inject_css()

def pill(text):
    st.markdown(f'<span class="sb-pill">{text}</span>', unsafe_allow_html=True)

def section_heading(eyebrow, title, subtitle=""):
    st.markdown(f'<div class="sb-section"><div class="sb-eyebrow">{eyebrow}</div><h2>{title}</h2><p>{subtitle}</p></div>', unsafe_allow_html=True)

def metric_card(label, value, detail, icon):
    st.markdown(f'<div class="sb-metric"><div class="sb-metric-top"><span>{icon}</span><span>{label}</span></div><div class="sb-metric-value">{value}</div><div class="sb-metric-detail">{detail}</div></div>', unsafe_allow_html=True)

def averages():
    r = st.session_state.ratings
    return (sum(r[s] for s in TECH)/len(TECH), sum(r[s] for s in SOFT)/len(SOFT), sum(r.values())/len(r))

def career_gaps(career):
    r = st.session_state.ratings
    return sorted([(max(0, t-r[s]), s, t, r[s]) for s,t in CAREERS[career].items()], reverse=True)

# ------------------------- SIDEBAR -------------------------------
with st.sidebar:
    st.markdown('<div class="sb-brand"><div class="sb-logo">S</div><div><b>SkillBridge</b><small>AI CAREER COMPANION</small></div></div>', unsafe_allow_html=True)
    st.markdown('<div class="sb-side-label">WORKSPACE</div>', unsafe_allow_html=True)
    page = st.radio("Navigate", ["Overview", "Skill Assessment", "Career Insights", "Learning Roadmap"], label_visibility="collapsed")
    st.markdown("---")
    st.markdown('<div class="sb-side-label">YOUR CAREER GOAL</div>', unsafe_allow_html=True)
    st.selectbox("Choose a pathway", list(CAREERS), key="career", label_visibility="collapsed")
    st.markdown('<div class="sb-side-help">Your selected career updates the gap analysis and learning plan.</div>', unsafe_allow_html=True)
    st.markdown("---")
    if st.session_state.completed:
        pill("Assessment saved in this session")
    else:
        pill("Assessment not completed")
    if st.button("↺  Reset assessment", use_container_width=True):
        st.session_state.ratings = {s:1 for s in ALL_SKILLS}
        st.session_state.completed = False
        st.session_state.student_name = ""
        st.rerun()
    st.markdown('<div class="sb-sidebar-foot">Made for college students<br>Session-only • No database</div>', unsafe_allow_html=True)

# ------------------------- HEADER -------------------------------
st.markdown('<div class="sb-topline"><span>STUDENT CAREER READINESS</span><span>YOUR SKILLS. YOUR NEXT STEP.</span></div>', unsafe_allow_html=True)
tech_avg, soft_avg, overall = averages()
name = st.session_state.student_name.strip()
greeting = f"Welcome back, {name}!" if name else "Build your path into tech."
st.markdown(f'<div class="sb-hero"><div><div class="sb-eyebrow light">YOUR CAREER JOURNEY STARTS HERE</div><h1>{greeting}</h1><p>Understand your strengths, discover the skills your target role needs, and turn your next steps into a clear plan.</p></div><div class="sb-hero-art"><div class="sb-orbit orbit-one"></div><div class="sb-orbit orbit-two"></div><div class="sb-hero-center">✦</div><div class="sb-float f-one">TECH</div><div class="sb-float f-two">CAREER</div><div class="sb-float f-three">GROW</div></div></div>', unsafe_allow_html=True)

# ------------------------- OVERVIEW -----------------------------
if page == "Overview":
    section_heading("YOUR SNAPSHOT", "Your progress at a glance", "A simple overview of your self-assessment and career preparation.")
    if not st.session_state.completed:
        st.info("You haven't saved an assessment yet. Start with Skill Assessment to personalise your dashboard. Until then, the scores below are starting values.")
    c1,c2,c3,c4 = st.columns(4)
    with c1: metric_card("Overall self-rating", f"{overall:.1f}<small>/5</small>", "Across all assessed skills", "◉")
    with c2: metric_card("Technical skills", f"{tech_avg:.1f}<small>/5</small>", f"{len(TECH)} technical areas", "⌘")
    with c3: metric_card("Soft skills", f"{soft_avg:.1f}<small>/5</small>", f"{len(SOFT)} workplace skills", "♡")
    with c4: metric_card("Career pathways", str(len(CAREERS)), "Major IT career options", "↗")
    st.markdown("<br>", unsafe_allow_html=True)
    left,right = st.columns([1.15, .85], gap="large")
    with left:
        section_heading("SKILL PROFILE", "Where you are today", "Your ratings grouped by technical and soft skills.")
        df = pd.DataFrame([{"Skill":s,"Rating":v,"Type":"Technical" if s in TECH else "Soft skill"} for s,v in st.session_state.ratings.items()])
        fig = px.bar(df, x="Skill", y="Rating", color="Type", color_discrete_sequence=["#5574E8","#22A88A"], range_y=[0,5])
        fig.update_layout(height=390, margin=dict(l=8,r=8,t=15,b=115), xaxis_tickangle=-45, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", legend_title_text="", font=dict(color="#5E6B85"), yaxis=dict(dtick=1, gridcolor="#E9EDF5"))
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar":False})
    with right:
        section_heading("CAREER FOCUS", "Your selected pathway", "The career you are currently preparing for.")
        st.markdown(f'<div class="sb-career-card"><div class="sb-career-icon">✧</div><div class="sb-career-name">{st.session_state.career}</div><p>Suggested skills are compared with your current self-ratings to highlight what to practise next.</p></div>', unsafe_allow_html=True)
        gaps = career_gaps(st.session_state.career)
        top = [x for x in gaps if x[0] > 0][:4]
        st.markdown("**Your next focus areas**")
        if top:
            for gap,skill,target,current in top:
                st.markdown(f'<div class="sb-gap-row"><span>{skill}</span><b>{current}/5 <em>→ {target}/5</em></b></div>', unsafe_allow_html=True)
        else:
            st.success("Your ratings meet the suggested levels for this career profile.")
    section_heading("GET STARTED", "A clear path in four steps", "Use each section to move from self-assessment to practical experience.")
    cols = st.columns(4)
    cards = [("01","Assess","Rate your technical and soft skills honestly."),("02","Understand","Explore your strengths and development areas."),("03","Choose","Compare your ratings with your target IT role."),("04","Improve","Follow a focused four-week learning plan.")]
    for col,(num,title,desc) in zip(cols,cards):
        with col: st.markdown(f'<div class="sb-step-card"><span>{num}</span><h4>{title}</h4><p>{desc}</p></div>', unsafe_allow_html=True)

# ------------------------- ASSESSMENT ----------------------------
elif page == "Skill Assessment":
    section_heading("STEP 01 / SELF-ASSESSMENT", "Tell us what you can do", "Rate your current ability. Be honest—this is a starting point, not an exam.")
    st.text_input("Your name (optional)", key="student_name", placeholder="Enter your name")
    st.markdown('<div class="sb-hint">RATING GUIDE &nbsp; 1 = Not tried &nbsp; · &nbsp; 2 = Need guidance &nbsp; · &nbsp; 3 = Basic tasks &nbsp; · &nbsp; 4 = Independent &nbsp; · &nbsp; 5 = Confident</div>', unsafe_allow_html=True)
    with st.form("assessment_form"):
        tab1,tab2 = st.tabs(["⌘  Technical skills","♡  Soft skills"])
        with tab1:
            st.markdown("#### Technical skills")
            st.caption("Programming, data, infrastructure and development knowledge.")
            for skill,(question,tip) in TECH.items():
                st.select_slider(f"{skill}  ·  {question}", options=[1,2,3,4,5], value=st.session_state.ratings[skill], key="pending_"+skill)
        with tab2:
            st.markdown("#### Soft skills")
            st.caption("Communication, collaboration and professional habits.")
            for skill,(question,tip) in SOFT.items():
                st.select_slider(f"{skill}  ·  {question}", options=[1,2,3,4,5], value=st.session_state.ratings[skill], key="pending_"+skill)
        submitted = st.form_submit_button("Save assessment  →", type="primary", use_container_width=True)
    if submitted:
        for skill in ALL_SKILLS:
            st.session_state.ratings[skill] = st.session_state["pending_"+skill]
        st.session_state.completed = True
        st.success("Assessment saved! Open Career Insights to understand your results.")
        st.rerun()
    st.caption("Your ratings are held in the current Streamlit session. They are not permanently stored.")

# ------------------------- CAREER INSIGHTS -----------------------
elif page == "Career Insights":
    section_heading("STEP 02 / CAREER MATCH", "Understand your skill gaps", "Compare your self-ratings with suggested practice levels for your chosen IT career.")
    if not st.session_state.completed:
        st.warning("Complete and save your assessment to make these insights meaningful.")
    gaps = career_gaps(st.session_state.career)
    gap_df = pd.DataFrame([{"Skill":s,"Your level":cur,"Suggested level":target,"Gap":gap} for gap,s,target,cur in gaps])
    c1,c2,c3 = st.columns(3)
    c1.metric("Career pathway", st.session_state.career)
    c2.metric("Skills in this profile", len(gaps))
    c3.metric("Skills to prioritise", sum(1 for g,*_ in gaps if g>0))
    st.markdown("#### Career skill comparison")
    st.caption("Blue bars show your current rating. Green markers show the suggested practice level. A bigger difference means a skill may need more attention.")
    plot_df = gap_df.melt(id_vars="Skill",value_vars=["Your level","Suggested level"],var_name="Measure",value_name="Rating")
    fig = px.bar(plot_df,y="Skill",x="Rating",color="Measure",barmode="group",orientation="h",range_x=[0,5],color_discrete_map={"Your level":"#5574E8","Suggested level":"#22A88A"})
    fig.update_layout(height=max(360,len(gaps)*48),margin=dict(l=10,r=10,t=15,b=15),paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",legend_title_text="",font=dict(color="#5E6B85"),xaxis=dict(dtick=1,gridcolor="#E9EDF5"))
    st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False})
    st.markdown("#### What the comparison means")
    st.dataframe(gap_df,hide_index=True,use_container_width=True)
    strengths = [s for s,v in st.session_state.ratings.items() if v>=4 and s in CAREERS[st.session_state.career]]
    weak = [s for g,s,t,c in gaps if g>0]
    x,y = st.columns(2)
    with x:
        st.markdown('<div class="sb-insight good"><b>✦ Existing strengths</b><p>'+ (", ".join(strengths) if strengths else "Keep practising to build confidence in your career skills.") +'</p></div>',unsafe_allow_html=True)
    with y:
        st.markdown('<div class="sb-insight focus"><b>◎ Areas to develop</b><p>'+ (", ".join(weak[:6]) if weak else "Your ratings meet the suggested practice levels.") +'</p></div>',unsafe_allow_html=True)
    st.caption("Career levels are illustrative learning guides, not official hiring standards or a prediction of employability.")

# ------------------------- ROADMAP -------------------------------
elif page == "Learning Roadmap":
    section_heading("STEP 03 / TAKE ACTION", "Turn insights into progress", "A practical learning plan based on your selected career and current ratings.")
    career = st.session_state.career
    gaps = [x for x in career_gaps(career) if x[0] > 0]
    st.markdown(f'<div class="sb-project"><div class="sb-eyebrow light">PORTFOLIO PROJECT IDEA</div><h3>{career}</h3><p>{PROJECTS[career]}</p></div>',unsafe_allow_html=True)
    if not st.session_state.completed:
        st.info("Save your assessment to personalise the priority skills below.")
    st.markdown("#### Your priority skills")
    if gaps:
        for idx,(gap,skill,target,current) in enumerate(gaps,1):
            group = TECH if skill in TECH else SOFT
            question,tip = group[skill]
            with st.expander(f"{idx:02d}  ·  {skill}     |     Current {current}/5 → Target {target}/5",expanded=idx==1):
                st.write(question)
                st.markdown(f"**Practice suggestion:** {tip}")
                st.progress(min(current/5,1.0),text=f"Current self-rating: {current}/5")
    else:
        st.success("No priority gaps in this career profile based on your current ratings. Build projects and seek feedback.")
    st.markdown("#### Your four-week action plan")
    weeks = [
        ("WEEK 01","Learn the basics","Choose your top priority skill. Study one beginner-friendly course or documentation guide and write short notes."),
        ("WEEK 02","Practise consistently","Complete small exercises. Save your work and list the concepts that still feel difficult."),
        ("WEEK 03","Build something real","Apply the skill to the portfolio project. Ask a classmate, mentor or teacher for feedback."),
        ("WEEK 04","Review and improve","Improve the project, document what you learned and update your skill ratings honestly.")
    ]
    for label,title,desc in weeks:
        st.markdown(f'<div class="sb-week"><div class="sb-week-label">{label}</div><div><b>{title}</b><p>{desc}</p></div></div>',unsafe_allow_html=True)
    tech_avg,soft_avg,overall = averages()
    report = ["SKILLBRIDGE AI — STUDENT SKILL REPORT",f"Name: {st.session_state.student_name or 'Not provided'}",f"Date: {date.today().isoformat()}",f"Career interest: {career}",f"Technical average: {tech_avg:.1f}/5",f"Soft-skill average: {soft_avg:.1f}/5","","SKILL RATINGS"]
    report += [f"{s}: {st.session_state.ratings[s]}/5" for s in ALL_SKILLS]
    report += ["","CAREER DEVELOPMENT AREAS"] + [f"{s}: current {c}/5; suggested target {t}/5" for _,s,t,c in gaps]
    report += ["","SUGGESTED PROJECT",PROJECTS[career],"","Note: Self-assessment only; career targets are illustrative."]
    st.download_button("↓  Download my skill report", "\n".join(report), file_name="skillbridge_student_report.txt", mime="text/plain", type="primary")

st.markdown('<div class="sb-footer">SKILLBRIDGE AI <span>Helping students turn skills into career direction.</span></div>',unsafe_allow_html=True)
