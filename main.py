
import streamlit as st
from pypdf import PdfReader
import io
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="AI Resume Critiquer",
    page_icon="📃",
    layout="centered"
)

st.title("AI RESUME CRITIQUER")
st.markdown("Upload your resume and get AI-powered feedback tailored to your needs!")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

uploaded_file = st.file_uploader(
    "Upload your resume (PDF or TXT)",
    type=["pdf", "txt"]
)

job_role = st.text_input(
    "Enter the job role you're targeting (optional)"
)

analyze = st.button("Analyze Resume")


def extract_text_from_pdf(pdf_file):
    pdf_reader = PdfReader(pdf_file)
    text = ""

    for page in pdf_reader.pages:
        text += (page.extract_text() or "") + "\n"

    return text


def extract_text_from_file(uploaded_file):
    if uploaded_file.type == "application/pdf":
        return extract_text_from_pdf(io.BytesIO(uploaded_file.read()))

    return uploaded_file.read().decode("utf-8")


if analyze and uploaded_file:

    try:
        if not GEMINI_API_KEY:
            st.error("Gemini API key not found. Check your .env file.")
            st.stop()

        file_content = extract_text_from_file(uploaded_file)

        if not file_content.strip():
            st.error("File does not have any content.")
            st.stop()

        prompt = f"""
      You are an expert technical recruiter and professional resume consultant.

        Perform an in-depth evaluation of the following resume
        for someone targeting the role of:

        {job_role if job_role else "General Software Development Roles"}

        Do not provide generic advice. Analyze the actual resume
        and give specific, practical recommendations.

        Structure your response using these sections:

        # 1. Executive Summary
        - Overall impression of the candidate.
        - Professional strengths.
        - Biggest weaknesses.
        - Recruiter's first impression.

        # 2. Resume Scorecard
        Rate each category out of 10:
        - ATS compatibility
        - Technical skills
        - Projects
        - Education
        - Work experience
        - Formatting and readability
        - Overall resume quality

        Explain every score briefly.

        # 3. ATS Compatibility Analysis
        - Identify potential ATS issues.
        - Highlight missing relevant keywords.
        - Suggest improvements for better ATS visibility.

        # 4. Technical Skills Evaluation
        - Evaluate the technical skills listed.
        - Identify skills that are missing for the target role.
        - Suggest which skills should be prioritized.

        # 5. Projects Analysis
        - Evaluate each project.
        - Identify weak or vague descriptions.
        - Suggest stronger, impact-focused descriptions.
        - Explain how to demonstrate technical depth.

        # 6. Experience and Education
        - Evaluate academic qualifications.
        - Review internships and experience, if present.
        - Suggest improvements to descriptions and presentation.

        # 7. Specific Improvements
        Provide at least 10 actionable recommendations.
        Prioritize them by importance.

        # 8. Resume Rewrite Suggestions
        Identify weak resume statements and rewrite them
        into stronger, professional, achievement-oriented statements.
        Never invent achievements, metrics, or experience.

        # 9. Missing Skills and Learning Roadmap
        Based on the target role:
        - Identify skill gaps.
        - Recommend technologies to learn.
        - Suggest practical projects to demonstrate those skills.

        # 10. Final Recruiter's Verdict
        - Would you shortlist this candidate?
        - What could prevent selection?
        - What should the candidate fix first?

        Be honest, detailed, constructive, and specific.
        Use clear headings, bullet points, and tables where useful.

        IMPORTANT:
        Do not invent information that is not present in the resume.
        Clearly distinguish between observed facts and recommendations.

        RESUME CONTENT:
        {file_content}
        """

        client = genai.Client(api_key=GEMINI_API_KEY)

        with st.spinner("Analyzing your resume..."):

            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt,
               config=types.GenerateContentConfig(
                system_instruction="You are a senior technical recruiter, ATS specialist, and professional career coach with 15 years of experience.",
                temperature=0.5,
                max_output_tokens=4000
) )

        st.markdown("### Analysis Results")
        st.markdown(response.text)

    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
