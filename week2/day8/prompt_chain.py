import os
from dotenv import load_dotenv
from groq import Groq
from time import sleep


load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)

model="openai/gpt-oss-120b"

Job_D = """
Job Description: Python Developer

Experience: 0–2 Years
Location: Remote
Job Type: Full-Time

Responsibilities:

Develop applications using Python.
Work with databases and REST APIs.
Debug and maintain code.
Collaborate with the development team.

Required Skills:

Python
SQL
OOP Concepts
REST APIs
Git
Problem-solving skills

Education: Bachelor's degree in Computer Science or IT.

Salary: ₹3–5 LPA
"""

Resume = """
Rahul Sharma

Email: rahul.sharma@email.com
Phone: +91 9876543210
Location: Bangalore, India

Professional Summary

Motivated Software Developer with 1 year of experience in Python development and backend application development.

Education

B.Tech in Computer Science
ABC Institute of Technology | 2023

Technical Skills
Python
SQL
Django
Flask
REST APIs
Git & GitHub
HTML, CSS, JavaScript
MySQL
Work Experience

Junior Python Developer – Tech Solutions Pvt. Ltd.
June 2024 – June 2025

Developed backend applications using Python and Flask.
Created and integrated REST APIs.
Worked with MySQL databases.
Fixed bugs and improved application performance.
Used Git for version control.
Projects

Employee Management System

Built using Python, Django, and MySQL.
Implemented CRUD operations and REST APIs.

Student Portal

Developed a web application using Flask and SQL.
Added user authentication and database integration.
Certifications
Python Programming – Coursera
SQL Fundamentals – Udemy
Soft Skills

Communication, Teamwork, Problem-solving, Time Management

"""

def llm_run(system_prompt, user_prompt):
    sys_msg={
        "role": "system",
        "content": system_prompt
    }

    user_msg={
        "role": "user",
        "content": user_prompt
    }

    messages=[sys_msg, user_msg]

    response = client.chat.completions.create(model=model, messages=messages)
    answer = response.choices[0].message.content
    print(answer)
    return answer


def step1_run():
    system_prompt = "You are a profession HR manager. you need to extract the required skills from the given user resume. Note that the skills should be extracted in a comma-separated format and you don't need to ilusionate skills by yourself. Only extract the skills that are present in the resume."
    user_prompt = f"Extract the required skills from the following resume:\n\n{Resume}"

    return llm_run(system_prompt, user_prompt)

def step2_run():
    system_prompt = "You are a profession HR manager. you need to extract the required skills from the given job description. Note that the skills should be extracted in a comma-separated format and you don't need to ilusionate skills by yourself. Only extract the skills that are present in the job description."
    user_prompt = f"Extract the required skills from the following job description:\n\n{Job_D}"

    return llm_run(system_prompt, user_prompt)

def step3_run(resume_skills, job_skills):
    print("DEBUG resume_skills =", resume_skills)
    system_prompt = "You are a profession HR manager. You need to compare the skills extracted from the resume and the job description, you need to check if candidate even know these skills. You need to evaluate the skills and provide a score based on the match. The score should be in percentage format. Also, provide a brief explanation of the match if the match is a fit for our company or not and if not then why."
    user_prompt = f"Compare the following skills from the resume and job description:\n\nResume Skills: {resume_skills}\n\nJob Skills: {job_skills}"

    return llm_run(system_prompt, user_prompt)


resume_skills = step1_run()
sleep(2)
job_skills = step2_run()
sleep(2)
result = step3_run(resume_skills, job_skills)



