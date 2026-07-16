# AI Resume Analyzer

import pandas as pd
import pdfplumber

# Load skills database
skills_df = pd.read_csv("dataset/skills_database.csv")

# Read resume PDF
with pdfplumber.open("resumes/Samruddhi_Aher_Resume.pdf") as pdf:

    resume_text = ""

    for page in pdf.pages:
        text = page.extract_text()

        if text:
            resume_text += text + "\n"

resume_text = resume_text.lower()

# Find matching skills
found_skills = []

for skill in skills_df["Skill"]:

    if pd.notna(skill):

        if skill.lower() in resume_text:
            found_skills.append(skill)

found_skills = sorted(list(set(found_skills)))

# ATS Score
total_skills = len(skills_df)
ats_score = (len(found_skills) / total_skills) * 100

print("=" * 50)
print("AI RESUME ANALYZER")
print("=" * 50)
print("Skills Found :", len(found_skills))
print("ATS Score    :", round(ats_score, 2), "%")
print("=" * 50)