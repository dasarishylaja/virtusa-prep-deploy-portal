import streamlit as st

from agents import (
    interview_agent,
    learning_agent,
    assessment_agent,
    readiness_agent
)

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Virtusa Prep & Deploy Portal",
    page_icon="🚀",
    layout="wide"
)

# SIDEBAR
st.sidebar.title("🚀 Virtusa Portal")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Account Configuration",
        "Skill Profiling",
        "Mock Interview",
        "Assessment",
        "Readiness Report"
    ]
)

# DASHBOARD
if page == "Dashboard":

    st.title("AI-Powered Prep & Deploy Portal")

    st.subheader("Account-Ready Associates")

    st.write(
        "An intelligent platform that prepares employees "
        "for client-specific projects and evaluates their readiness."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric("AI Agents", "4")
    col2.metric("Core Modules", "6")
    col3.metric("Platform", "Virtusa POC")

    st.info("Identify → Prepare → Evaluate → Deploy")

# ACCOUNT CONFIGURATION
elif page == "Account Configuration":

    st.title("Account Configuration")

    account = st.selectbox(
        "Choose Client Account",
        [
            "AWS Project",
            "Python Project",
            "Data Analytics Project"
        ]
    )

    if st.button("Save Account Configuration"):

        st.session_state.account = account

        st.success(f"{account} configuration saved!")

# SKILL PROFILING
elif page == "Skill Profiling":

    st.title("Employee Skill Profiling")

    name = st.text_input("Employee Name")

    python_skill = st.slider("Python", 0, 100, 50)
    aws_skill = st.slider("AWS", 0, 100, 50)
    sql_skill = st.slider("SQL", 0, 100, 50)
    linux_skill = st.slider("Linux", 0, 100, 50)

    if st.button("Analyze Skills"):

        if not name.strip():

            st.warning("Enter employee name first.")

        else:

            skills = {
                "Python": python_skill,
                "AWS": aws_skill,
                "SQL": sql_skill,
                "Linux": linux_skill
            }

            st.session_state.name = name
            st.session_state.skills = skills

            weak_skills = interview_agent(skills)

            st.session_state.weak_skills = weak_skills

            st.success("Skill profiling completed!")

            st.subheader("Identified Skill Gaps")

            if weak_skills:

                for skill in weak_skills:
                    st.warning(skill)

            else:

                st.success("No skill gaps identified!")

            st.subheader("Learning Recommendations")

            recommendations = learning_agent(weak_skills)

            for item in recommendations:
                st.write("📚", item)

# MOCK INTERVIEW
elif page == "Mock Interview":

    st.title("AI Mock Interview")

    questions = [
        "What is Python?",
        "Explain cloud computing.",
        "What is AWS EC2?",
        "What is SQL?",
        "Explain Linux."
    ]

    for i, question in enumerate(questions, 1):

        st.write(f"**Question {i}:** {question}")

    st.info("Sample interview questions for employee preparation.")

# ASSESSMENT
elif page == "Assessment":

    st.title("Technical Assessment")

    with st.form("assessment_form"):

        q1 = st.radio(
            "1. Which language is commonly used for AI development?",
            ["HTML", "Python", "CSS", "XML"]
        )

        q2 = st.radio(
            "2. What does AWS stand for?",
            [
                "Amazon Web Services",
                "Advanced Web System",
                "Application Web Software"
            ]
        )

        q3 = st.radio(
            "3. Which command lists files in Linux?",
            ["mkdir", "ls", "pwd", "cd"]
        )

        submitted = st.form_submit_button("Submit Assessment")

    if submitted:

        score = 0

        if q1 == "Python":
            score += 1

        if q2 == "Amazon Web Services":
            score += 1

        if q3 == "ls":
            score += 1

        percentage = (score / 3) * 100

        st.session_state.assessment_score = percentage

        st.success(f"Assessment Score: {percentage:.2f}%")

        st.write(f"Correct Answers: {score}/3")

# READINESS REPORT
elif page == "Readiness Report":

    st.title("Employee Readiness Report")

    if "skills" not in st.session_state:

        st.warning("Complete Skill Profiling first.")

    elif "assessment_score" not in st.session_state:

        st.warning("Complete the Assessment first.")

    else:

        skills = st.session_state.skills

        weak_skills = interview_agent(skills)

        assessment_score = st.session_state.assessment_score

        final_score = (
            sum(skills.values()) / len(skills) * 0.6
            + assessment_score * 0.4
        )

        assessment_status = assessment_agent(assessment_score)

        status = readiness_agent(
            final_score,
            weak_skills,
            assessment_score
        )

        st.write("Employee:", st.session_state.name)

        st.metric(
            "Overall Readiness",
            f"{final_score:.2f}%"
        )

        st.write("Assessment:", assessment_status)

        st.subheader("Skill Gap Analysis")

        if weak_skills:

            for skill in weak_skills:
                st.warning(skill)

        else:

            st.success("All skills meet the required threshold.")

        st.subheader("Learning Recommendations")

        for item in learning_agent(weak_skills):
            st.write("📚", item)

        st.subheader("Final Deployment Decision")

        if status == "Account Ready":
            st.success(status)

        else:
            st.error(status)