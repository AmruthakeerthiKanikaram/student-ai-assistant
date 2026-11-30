import os
import streamlit as st
from google import genai
from pypdf import PdfReader
from docx import Document
st.set_page_config(
    page_title="Student AI Assistant",
    page_icon="🎓",
    layout="wide"
)
st.markdown("""
<style>
.stApp {
    background-color: white;
    color: black;
}
.stApp p,
.stApp span,
.stApp label,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: black;
}
[data-testid="stSidebar"] {
    background-color: #f5f5f5;
}
[data-testid="stSidebar"] * {
    color: black;
}
/* Sidebar arrow */
[data-testid="stSidebarCollapseButton"],
[data-testid="stSidebarCollapsedControl"] {
    background-color: black !important;
}
[data-testid="stSidebarCollapseButton"] button,
[data-testid="stSidebarCollapsedControl"] button {
    background-color: black !important;
    color: white !important;
}
[data-testid="stSidebarCollapseButton"] svg,
[data-testid="stSidebarCollapsedControl"] svg {
    color: white !important;
    fill: white !important;
    stroke: white !important;
}
.stButton > button,
.stDownloadButton > button {
    background-color: white !important;
    color: black !important;
    border: 1px solid black !important;
    border-radius: 8px !important;
}
.stButton > button *,
.stDownloadButton > button * {
    color: black !important;
    visibility: visible !important;
    opacity: 1 !important;
}
.stButton > button:hover,
.stDownloadButton > button:hover {
    background-color: #eeeeee !important;
}
.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background-color: white !important;
    color: black !important;
    border: 1px solid #999 !important;
}
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #777 !important;
}
[data-baseweb="select"] {
    background-color: white !important;
    color: black !important;
}
.feature-card {
    background-color: #f2f2f2;
    padding: 20px;
    border: 1px solid #ccc;
    border-radius: 10px;
    margin-bottom: 12px;
    min-height: 125px;
}
[data-testid="stChatMessage"] {
    background-color: #f2f2f2;
}
[data-testid="stChatInput"] textarea {
    background-color: white !important;
    color: black !important;
}
hr {
    border-color: #ccc;
}
</style>
""", unsafe_allow_html=True)
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        api_key = None
if not api_key:
    st.error("Gemini API key is missing. Please add GEMINI_API_KEY in Streamlit Secrets.")
    st.stop()
client = genai.Client(api_key=api_key)
MODEL = "gemini-3.5-flash-lite"
def ask_gemini(prompt):
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )
        return response.text or "No response received."
    except Exception as e:
        return f"Error: {e}"
if "selected_feature" not in st.session_state:
    st.session_state.selected_feature = "Home"
if "messages" not in st.session_state:
    st.session_state.messages = []
with st.sidebar:
    st.title("🎓 Student AI Assistant")
    st.write("Your personal learning companion.")
    st.divider()
    if st.button("🏠 Home", use_container_width=True):
        st.session_state.selected_feature = "Home"
        st.rerun()
def show_dashboard():
    st.title("🎓 Student AI Assistant")
    st.write(
        "Your AI-powered companion for learning, "
        "preparation and career development."
    )
    st.divider()
    st.subheader("Explore Features")
    features = [
        ("🤖 AI Chatbot", "Ask questions and get instant AI answers."),
        ("📝 Summarize Notes", "Convert lengthy notes into simple summaries."),
        ("📅 Study Planner", "Create your personalized study timetable."),
        ("💼 Interview Preparation", "Prepare for technical and HR interviews."),
        ("❓ MCQ Generator", "Generate multiple-choice practice questions."),
        ("📄 Resume Analyzer", "Analyze your resume and get suggestions.")
    ]
    for i in range(0, len(features), 2):
        col1, col2 = st.columns(2)
        for col, item in zip([col1, col2], features[i:i + 2]):
            name, description = item
            with col:
                st.markdown(
                    f"""
                    <div class="feature-card">
                        <h3>{name}</h3>
                        <p>{description}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                if st.button(
                    "Open " + name,
                    key="open_" + name,
                    use_container_width=True
                ):
                    st.session_state.selected_feature = name
                    st.rerun()

def chatbot():
    st.title("🤖 AI Chatbot")
    st.write("Ask me anything!")
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    user_input = st.chat_input("Type your message here...")
    if user_input:
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })
        with st.chat_message("user"):
            st.markdown(user_input)
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                answer = ask_gemini(
                    "You are a helpful student AI assistant. "
                    "Explain clearly in simple English.\n\n"
                    + user_input
                )
                st.markdown(answer)
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

def summarize_notes():
    st.title("📝 Summarize Notes")
    notes = st.text_area(
        "Enter your notes",
        height=220,
        placeholder="Paste your study notes here..."
    )
    summary_type = st.selectbox(
        "Summary length",
        ["Short", "Medium", "Detailed"]
    )
    if st.button("Summarize Notes"):
        if notes.strip():
            prompt = f"""
            Summarize these study notes in {summary_type} length.
            Use simple English, headings and bullet points.
            Notes:
            {notes}
            """
            with st.spinner("Preparing summary..."):
                result = ask_gemini(prompt)
            st.subheader("Your Summary")
            st.markdown(result)
        else:
            st.warning("Please enter your notes.")

def study_planner():
    st.title("📅 Study Planner")
    subjects = st.text_area(
        "Enter your subjects",
        placeholder="Example: Python, Machine Learning, DBMS"
    )
    hours = st.number_input(
        "Study hours per day",
        min_value=1,
        max_value=16,
        value=4
    )
    days = st.number_input(
        "Number of days",
        min_value=1,
        max_value=90,
        value=7
    )
    level = st.selectbox(
        "Preparation level",
        ["Beginner", "Intermediate", "Advanced"]
    )
    if st.button("Create Study Plan"):
        if subjects.strip():
            prompt = f"""
            Create a practical study timetable.
            Subjects: {subjects}
            Hours per day: {hours}
            Number of days: {days}
            Level: {level}
            Include breaks, revision and practice.
            Present it clearly in a table.
            """
            with st.spinner("Creating study plan..."):
                result = ask_gemini(prompt)
            st.subheader("Your Study Plan")
            st.markdown(result)
        else:
            st.warning("Please enter your subjects.")

def interview_preparation():
    st.title("💼 Interview Preparation")
    role = st.text_input(
        "Enter your job role",
        placeholder="Example: Python Developer, Business Analyst"
    )
    interview_type = st.selectbox(
        "Interview type",
        ["Technical", "HR", "Both"]
    )
    difficulty = st.selectbox(
        "Difficulty",
        ["Beginner", "Intermediate", "Advanced"]
    )
    if st.button("Generate Interview Questions"):
        if role.strip():
            prompt = f"""
            Generate 10 interview questions and answers.
            Job role: {role}
            Interview type: {interview_type}
            Difficulty: {difficulty}
            Give clear, natural and student-friendly answers.
            Include examples where useful.
            """
            with st.spinner("Preparing questions..."):
                result = ask_gemini(prompt)
            st.subheader("Interview Questions and Answers")
            st.markdown(result)
        else:
            st.warning("Please enter your job role.")
            
def mcq_generator():
    st.title("❓ MCQ Generator")
    topic = st.text_input(
        "Enter your topic",
        placeholder="Example: Python, Cloud Computing, AI"
    )
    number = st.slider(
        "Number of questions",
        min_value=5,
        max_value=20,
        value=5
    )
    difficulty = st.selectbox(
        "Difficulty level",
        ["Easy", "Medium", "Hard"]
    )
    if st.button("Generate MCQs"):
        if topic.strip():
            prompt = f"""
            Generate {number} multiple-choice questions on {topic}.
            Difficulty: {difficulty}
            Give four options (A, B, C, D) for each question.
            Mention the correct answer and a short explanation.
            """
            with st.spinner("Generating questions..."):
                result = ask_gemini(prompt)
            st.subheader("Your MCQ Questions")
            st.markdown(result)
        else:
            st.warning("Please enter a topic.")

def resume_analyzer():
    st.title("📄 Resume Analyzer")
    st.write("Upload your resume to receive AI-powered feedback.")
    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf", "docx", "txt"]
    )
    if uploaded_file:
        resume_text = ""
        try:
            if uploaded_file.name.lower().endswith(".pdf"):
                pdf = PdfReader(uploaded_file)
                for page in pdf.pages:
                    resume_text += page.extract_text() or ""
            elif uploaded_file.name.lower().endswith(".docx"):
                document = Document(uploaded_file)
                for paragraph in document.paragraphs:
                    resume_text += paragraph.text + "\n"
            elif uploaded_file.name.lower().endswith(".txt"):
                resume_text = uploaded_file.read().decode(
                    "utf-8",
                    errors="ignore"
                )
            if not resume_text.strip():
                st.warning(
                    "No readable text found. "
                    "Scanned PDFs may require OCR."
                )
                return
            st.success("Resume uploaded successfully!")
            if st.button("Analyze My Resume"):
                prompt = f"""
                Act as a professional resume reviewer.
                Analyze this student resume.
                Review:
                1. Overall resume quality.
                2. Structure and formatting.
                3. Education.
                4. Technical skills.
                5. Projects.
                6. Internships and certifications.
                7. Grammar.
                8. ATS friendliness.
                9. Missing information.
                10. Improvement suggestions.
                Give an overall score out of 10.
                Keep the feedback simple and useful.
                Resume:
                {resume_text}
                """
                with st.spinner("Analyzing resume..."):
                    result = ask_gemini(prompt)
                st.subheader("Resume Analysis")
                st.markdown(result)
        except Exception as e:
            st.error(f"Unable to read this file: {e}")
feature = st.session_state.selected_feature
if feature == "Home":
    show_dashboard()
elif feature == "🤖 AI Chatbot":
    chatbot()
elif feature == "📝 Summarize Notes":
    summarize_notes()
elif feature == "📅 Study Planner":
    study_planner()
elif feature == "💼 Interview Preparation":
    interview_preparation()
elif feature == "❓ MCQ Generator":
    mcq_generator()
elif feature == "📄 Resume Analyzer":
    resume_analyzer()
st.divider()
st.markdown(
    "<center>Student AI Assistant | Powered by Google Gemini</center>",
    unsafe_allow_html=True  )
