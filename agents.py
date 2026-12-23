# =====================================
# VIRTUSA PROJECT - FOUR AGENTS
# =====================================


# 1. INTERVIEW AGENT
# Identifies employee skill gaps

def interview_agent(skills):

    weak_skills = []

    for skill, level in skills.items():

        if level < 70:
            weak_skills.append(skill)

    return weak_skills


# 2. LEARNING AGENT
# Recommends learning materials

def learning_agent(weak_skills):

    recommendations = {

        "Python": "Practice Python programming and problem solving.",

        "AWS": "Learn AWS EC2, S3, IAM and cloud fundamentals.",

        "SQL": "Practice SQL queries and database management.",

        "Linux": "Learn Linux commands and shell scripting."

    }

    learning_plan = []

    for skill in weak_skills:

        learning_plan.append(
            recommendations.get(skill, f"Improve your {skill} skills.")
        )

    return learning_plan


# 3. ASSESSMENT AGENT
# Evaluates assessment score

def assessment_agent(score):

    if score >= 70:
        return "Assessment Passed"

    else:
        return "Assessment Failed"


# 4. READINESS AGENT
# Evaluates final deployment readiness

def readiness_agent(final_score, weak_skills, assessment_score):

    if final_score >= 75 and not weak_skills and assessment_score >= 70:

        return "Account Ready"

    else:

        return "Not Ready - Additional Training Required"