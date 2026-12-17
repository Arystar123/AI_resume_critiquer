# AI Resume Critiquer 🤖

**An AI-powered resume analysis tool that provides honest feedback, actionable improvements, and job-role-focused recommendations using Google Gemini.**

Upload your resume, specify your target job role, and let AI analyze your resume to help you identify weaknesses and improve your professional presentation.

---

## 📌 Overview

AI Resume Critiquer is a Python-based application built with Streamlit and Google's Gemini API. It allows users to upload their resumes in PDF or TXT format and receive AI-powered feedback.

The project aims to simplify resume evaluation by using Generative AI to help candidates understand how effectively their resumes communicate their skills, experience, and qualifications.

**No sugarcoating. Just honest feedback to help you build a stronger resume.**

## ✨ Features

- **Resume Upload:** Upload resumes in PDF or TXT format.
- **PDF Text Extraction:** Extract text from PDF documents using PyPDF.
- **AI-Powered Analysis:** Leverage Google's Gemini API for intelligent resume evaluation.
- **Job Role Targeting:** Specify your desired job role for more relevant feedback.
- **Interactive Interface:** Simple and user-friendly interface built with Streamlit.
- **Environment Security:** Manage API credentials securely using environment variables.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Google Gemini API | AI-powered resume analysis |
| PyPDF | PDF text extraction |
| Python-dotenv | Environment variable management |
| uv | Python dependency and environment management |

## 📂 Project Structure

```text
AI_resume_critiquer/
│
├── src/
│   └── ai_resume_critiquer/
│       └── __init__.py
│
├── main.py
├── pyproject.toml
├── uv.lock
├── .python-version
├── .gitignore
├── README.md
│
└── .env.example
```

> Note: The `.env.example` file is a template you can create for documenting the required environment variable. Never upload your actual `.env` file.

## ⚙️ Installation & Setup

Follow these steps to run the project locally.

### 1. Clone the repository

```bash
git clone https://github.com/AryStar123/AI_resume_critiquer.git
```

### 2. Navigate to the project directory

```bash
cd AI_resume_critiquer
```

### 3. Install uv

If you don't already have uv installed:

```bash
pip install uv
```

### 4. Install project dependencies

```bash
uv sync
```

This creates the virtual environment and installs dependencies specified in `pyproject.toml` and `uv.lock`.

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Important:** Never share or commit your API key.

### 6. Run the application

```bash
uv run streamlit run main.py
```

The application will open in your browser.

## 🚀 How to Use

1. Launch the application.
2. Upload your resume in PDF or TXT format.
3. Enter your target job role (optional).
4. Click the **Analyze Resume** button.
5. Review the AI-generated feedback.

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| `GEMINI_API_KEY` | API key required to access Google's Gemini API |

## 🧠 Learning Objectives

This project provides practical experience with:

- Integrating Large Language Models into Python applications.
- Working with Google's Gemini API.
- Handling and extracting text from PDF documents.
- Managing API keys and environment variables.
- Building interactive applications using Streamlit.
- Managing Python dependencies using uv.

## 🔮 Future Improvements

Potential enhancements for future versions:

- Resume scoring and section-wise evaluation.
- ATS compatibility analysis.
- Skills gap identification against job descriptions.
- Job description and resume matching.
- Downloadable resume analysis reports.
- Improved feedback and recommendation system.
- Deployment with a publicly accessible application URL.

## ⚠️ Disclaimer

AI-generated feedback is intended to assist with resume improvement and should not be considered a guarantee of interview selection or employment.

Always review AI-generated suggestions before applying them to your resume.

## 👨‍💻 Author

**Aryan**

GitHub: [@AryStar123](https://github.com/AryStar123)

---

⭐ If you find this project useful, consider giving it a star!

**Built with Python, Streamlit, and Generative AI.**
