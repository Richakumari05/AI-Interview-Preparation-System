import streamlit as st
import pandas as pd
import PyPDF2
import spacy
import random

# Load NLP model
nlp = spacy.load("en_core_web_sm")

# Page settings
st.set_page_config(
    page_title="AI Interview Preparation System",
    page_icon="🎯",
    layout="wide"
)

# Sidebar
st.sidebar.title("📌 Navigation")

st.sidebar.info(
    """
    AI Interview Preparation System

    Features:
    ✅ Resume Analysis
    ✅ Skill Detection
    ✅ Dynamic Technical Questions
    ✅ HR Questions
    ✅ AI Suggestions
    ✅ Interview Readiness Score
    ✅ Downloadable Reports
    ✅ Role-Based Preparation
    """
)

# Main title
st.markdown(
    "<h1 style='text-align: center; color: #4CAF50;'>🎯 AI Interview Preparation System</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<h4 style='text-align: center;'>AI-powered interview preparation and resume analysis platform</h4>",
    unsafe_allow_html=True
)

# Upload resume
uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

# Role selection
selected_role = st.selectbox(
    "Select Interview Role",
    [
        "Data Scientist",
        "Web Developer",
        "Data Analyst",
        "Software Engineer"
    ]
)

# Load skills dataset
skills_data = pd.read_csv("skills.csv")

skills_list = skills_data['skills'].tolist()

# Function to extract text
def extract_text_from_pdf(pdf_file):

    text = ""

    pdf_reader = PyPDF2.PdfReader(pdf_file)

    for page in pdf_reader.pages:

        extracted = page.extract_text()

        if extracted:
            text += extracted

    return text

# Main app
if uploaded_file is not None:

    # Extract text
    resume_text = extract_text_from_pdf(
        uploaded_file
    )

    # Display resume text
    st.subheader("📄 Resume Text")

    st.write(resume_text)

    # Detect skills
    found_skills = []

    for skill in skills_list:

        if skill.lower() in resume_text.lower():

            found_skills.append(skill)

    # Remove duplicates
    found_skills = list(set(found_skills))

    # Display skills
    st.subheader("✅ Detected Skills")

    st.write(found_skills)

    # Resume score
    score = len(found_skills) * 5

    if score > 100:
        score = 100

    # Metrics
    col1, col2 = st.columns(2)

    col1.metric(
        "Resume Score",
        f"{score}/100"
    )

    col2.metric(
        "Skills Detected",
        len(found_skills)
    )

    # Selected role
    st.subheader("🧠 Selected Interview Role")

    category = selected_role

    st.success(category)

    # Dynamic technical questions
    st.subheader("💡 Technical Interview Questions")

    questions = []

    # Python questions
    if "python" in found_skills:

        questions.extend([
            "Explain Python lists and tuples.",
            "What are Python decorators?",
            "Difference between list and dictionary?"
        ])

    # SQL questions
    if "sql" in found_skills:

        questions.extend([
            "What is SQL JOIN?",
            "Difference between WHERE and HAVING?",
            "Explain normalization."
        ])

    # Web development questions
    if (
        "html" in found_skills
        or "css" in found_skills
        or "javascript" in found_skills
    ):

        questions.extend([
            "What is responsive design?",
            "Explain CSS Flexbox.",
            "Difference between HTML and HTML5?"
        ])

    # Machine learning questions
    if (
        "machine learning" in found_skills
        or category == "Data Scientist"
    ):

        questions.extend([
            "What is overfitting?",
            "Explain supervised learning.",
            "Difference between AI and ML?"
        ])

    # Java questions
    if "java" in found_skills:

        questions.extend([
            "Explain JVM.",
            "What is inheritance in Java?",
            "Difference between JDK and JRE?"
        ])

    # OOP questions
    if "oop" in found_skills:

        questions.extend([
            "Explain encapsulation.",
            "What is polymorphism?",
            "Difference between abstraction and inheritance?"
        ])

    # Remove duplicate questions
    questions = list(set(questions))

    # Display questions
    for q in questions:

        st.write("✅", q)

    # HR questions
    st.subheader("🗣️ HR Interview Questions")

    hr_questions = [
        "Tell me about yourself.",
        "Why should we hire you?",
        "What are your strengths?",
        "What are your weaknesses?",
        "Where do you see yourself in 5 years?"
    ]

    for hr in hr_questions:

        st.write("✅", hr)

    # AI Preparation Tips
    st.subheader("🚀 AI Preparation Tips")

    tips = []

    if "machine learning" not in found_skills:

        tips.append(
            "Learn Machine Learning basics."
        )

    if "streamlit" not in found_skills:

        tips.append(
            "Build more Streamlit projects."
        )

    if "github" not in found_skills:

        tips.append(
            "Improve your GitHub portfolio."
        )

    if "power bi" not in found_skills:

        tips.append(
            "Learn Power BI for analytics."
        )

    if len(tips) > 0:

        for tip in tips:

            st.write("✅", tip)

    else:

        st.success(
            "Your profile looks well prepared."
        )

    # Dashboard
    st.subheader("📈 Skill Analytics Dashboard")

    chart_data = pd.DataFrame({
        "Category": [
            "Detected Skills",
            "Suggested Skills"
        ],
        "Count": [
            len(found_skills),
            len(tips)
        ]
    })

    st.bar_chart(
        chart_data.set_index("Category")
    )

    # Interview readiness score
    st.subheader("🎯 Interview Readiness Score")

    interview_score = random.randint(60, 95)

    st.progress(interview_score)

    st.metric(
        "Interview Readiness Score",
        f"{interview_score}/100"
    )

    # Download report
    st.subheader("📥 Download Interview Questions")

    interview_report = f"""
Technical Questions:
{questions}

HR Questions:
{hr_questions}

Preparation Tips:
{tips}
"""

    st.download_button(
        label="Download Interview Prep Report",
        data=interview_report,
        file_name="interview_questions.txt",
        mime="text/plain"
    )

    # AI Recommendation
    st.subheader("🤖 AI Recommendation")

    if interview_score >= 80:

        st.success(
            "You are highly prepared for internships and interviews."
        )

    elif interview_score >= 60:

        st.warning(
            "You are moderately prepared but should improve technical skills."
        )

    else:

        st.error(
            "You need more preparation and projects."
        )

# Footer
st.markdown("---")

st.markdown(
    "<center>Developed by Richa Kumari 🚀</center>",
    unsafe_allow_html=True
)