# 🎓 Student AI Assistant

An AI-powered web application designed to help students with learning, studying, interview preparation, and career development using Google Gemini Generative AI.

## 📌 Project Overview

Student AI Assistant is a smart learning companion built using Python, Streamlit, and Google Gemini API.

It provides multiple AI-powered features through a simple and user-friendly dashboard. Students can interact with the chatbot, summarize study notes, create study plans, practice interview questions, generate MCQs, and analyze resumes.

## ✨ Features

### 1. AI Chatbot
- Ask questions and receive AI-generated answers.
- Get simple explanations for academic topics.
- Interactive chatbot experience.

### 2. Summarize Notes
- Convert lengthy notes into simple summaries.
- Choose short, medium, or detailed summaries.
- Get easy-to-understand study material.

### 3. Study Planner
- Create personalized study timetables.
- Set daily study hours and preparation duration.
- Organize subjects efficiently.

### 4. Interview Preparation
- Generate technical and HR interview questions.
- Choose job roles and difficulty levels.
- Practice with AI-generated answers.

### 5. MCQ Generator
- Generate multiple-choice questions on different topics.
- Select the number and difficulty of questions.
- View correct answers and explanations.

### 6. Resume Analyzer
- Upload PDF, DOCX, or TXT resumes.
- Receive AI-powered resume feedback.
- Get suggestions for improving skills, projects, formatting, and ATS compatibility.

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini Generative AI
- Google Gen AI SDK
- PyPDF
- Python-docx

## ⚙️ Installation and Setup

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project folder

```bash
cd student-ai-assistant
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Gemini API Key

Set your Gemini API key as an environment variable named:

`GEMINI_API_KEY`

For Streamlit Community Cloud, add it under:

App Settings → Secrets

```toml
GEMINI_API_KEY = "your_api_key_here"
```

Never share or commit your actual API key.

### Step 5: Run the application

```bash
streamlit run app.py
```

## 📁 Project Structure

```text
student-ai-assistant/
│
├── app.py
├── requirements.txt
└── README.md
```

## 🎯 Project Objective

The main objective of this project is to develop an AI-powered student assistant that simplifies learning, improves study planning, supports interview preparation, and helps students build better resumes using Generative AI.

## 🔮 Future Enhancements

- Voice-based AI interaction.
- Personalized learning recommendations.
- More document formats and OCR support.
- Downloadable study plans and summaries.
- Improved resume scoring and feedback.

## 👩‍💻 Developed By

Student AI Assistant Project
**Domain:** Google Cloud Generative AI
**Powered by:** Google Gemini
