import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, Field, ValidationError
from pypdf import PdfReader
from docx import Document
import time


load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)

model="openai/gpt-oss-120b"

job_description = """
Software Development Engineer I (SDE-1) — Backend
Company: Quantrail Technologies (fictional)
Location: Bengaluru, India (Hybrid, 3 days in office)
Experience: 0–2 years
Employment type: Full-time
CTC: ₹14–20 LPA

About us
Quantrail builds payment reconciliation and ledger software for mid-sized Indian banks and NBFCs. Our platform processes over 30 million transactions a day, and our engineering team of 45 ships to production several times a week.

What you’ll do

Design, build and maintain backend services and REST APIs in Java or Go.
Write clean, tested code, with unit and integration tests, and take part in code reviews.
Work with PostgreSQL and Redis to model data and improve query performance.
Build event-driven pipelines using Kafka or a similar message queue.
Deploy and monitor services on AWS with Docker and CI/CD pipelines.
Debug production issues and join the team’s on-call rotation after onboarding.
Work with product managers and senior engineers to break features into deliverable tasks.

Must have

B.Tech/B.E./M.Tech in Computer Science or a related field, or equivalent practical experience.
Solid understanding of object-oriented design and writing maintainable code.
Proficiency in at least one of Java, Go, Python or C++.
Experience building REST APIs and working with a relational database (SQL).
Familiarity with Git and collaborative development workflows.
At least one internship, substantial project or open-source contribution showing backend work.

Good to have

Exposure to distributed systems concepts: caching, queues, consistency, rate limiting.
Hands-on use of AWS or GCP, Docker and CI pipelines such as GitHub Actions or Jenkins.
Experience with Kafka, Redis or NoSQL databases.
Experience writing automated tests and debugging production systems.
Interest in fintech or payments.

Not a fit for this role

Candidates with more than 3 years of experience (please see our SDE-2 and Senior openings).
Purely frontend, mobile or data analytics profiles without backend coding experience.

Interview process
Take-home assignment (build a small backend service) → technical discussion of your submission → backend fundamentals and system design basics → hiring manager round → HR discussion."""

class job_D(BaseModel):
    title: str
    company: str
    location: str
    minimum_experience: str | None
    employment_type: str
    ctc: str
    about_us: str
    responsibilities: list[str]
    must_have: list[str]
    good_to_have: list[str]
    not_a_fit_for_this_role: list[str]

job_description_schema=job_D.model_json_schema()

system_prompt= f"""You are an expert HR assistant that extracts information from job descriptions. The expected output should be in the following JSON format: {job_description_schema} + IMPORTANT: Please ensure that the output is a valid JSON object and does not contain any additional text or explanations. The output should strictly adhere to the specified JSON format. Do not include any additional text or explanations in your response. Do not invent any information that is not present in the job description. If a field is not mentioned in the job description, it should be represented as null or an empty list in the output JSON."""

user_prompt = f"""content: Please extract the relevant information from the following job description and provide it in the specified JSON format: {job_description}"""

system_message = {"role": "system", "content": system_prompt}
user_message = {"role": "user", "content": user_prompt}
response_format={
    "type": "json_object"
}

messages = [system_message, user_message]

answer = client.chat.completions.create(model=model, messages=messages, response_format=response_format)
output_json = answer.choices[0].message.content
raw_json = output_json

## convert to pure JSON

try:
    job_info = job_D.model_validate_json(raw_json)

except ValidationError as e:
    print("Incorrect format:", e)

print(job_info.title)

## User Resume Schema

class MatchScore(BaseModel):
    skill_match_score: float
    details: dict


class Experience(BaseModel):
    company: str | None = None
    position: str | None = None
    duration: str | None = None
    description: str | None = None
    skills_used: list[str] = []

class Resume(BaseModel):
    name: str 
    email: str | None = None
    phone: str | None = None
    education: list[str] = []
    skills: list[str] = []
    experience: list[Experience] = []
    total_experience: str | None = None
    projects: list[str] = []
    certifications: list[str] = []

resume_schema = Resume.model_json_schema()

#resume_path is locally right now.
#resume reader
# resume_path = Path("resume/Naman_Chhabra_SDE_Resume.pdf")
def read_pdf(resume_path):
    reader = PdfReader(resume_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n" 
    return text

def read_docx(resume_path):
    doc = Document(resume_path)
    text = ""
    for para in doc.paragraphs:
        text += para.text + "\n"

    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                text += cell.text + "\n"    
    return text

def read_resume(resume_path):
    if resume_path.suffix.lower() == ".pdf":
        return read_pdf(resume_path)
    elif resume_path.suffix.lower() == ".docx":
        return read_docx(resume_path)
    else:
        raise ValueError("Unsupported file format. Please provide a PDF or DOCX file.")

# try:
#     resume_text = read_resume(resume_path)
# except FileNotFoundError:
#     print(f"File not found: {resume_path}")
#     raise
# except ValueError as e:
#     print("Error:", e)
#     raise
# except Exception as e:
#     print(f"Could not read {resume_path.name}: {e}")   # corrupted file, etc.
#     raise

# if not resume_text.strip():
#     raise ValueError(f"No text found in {resume_path.name}. It may be a scanned image.")

# print(resume_text)

## Resume Parse

def parse_resume(resume_text):
    system_prompt = f"""You are an expert HR assistant that extracts information from resumes. The expected output should be in the following JSON format: {resume_schema} + IMPORTANT: Please ensure that the output is a valid JSON object and does not contain any additional text or explanations. The output should strictly adhere to the specified JSON format. Do not include any additional text or explanations in your response. Do not invent any information that is not present in the resume. If a field is not mentioned in the resume, it should be represented as null or an empty list in the output JSON."""

    user_prompt = f"""content: Please extract the relevant information from the following resume and provide it in the specified JSON format: {resume_text} """

    system_message = {"role": "system", "content": system_prompt}
    user_message = {"role": "user", "content": user_prompt}
    response_format={
        "type": "json_object"
    }

    messages = [system_message, user_message]

    answer = client.chat.completions.create(model=model, messages=messages, response_format=response_format)
    output_json = answer.choices[0].message.content
    resume_json = output_json

    try:
        print("parsing resume json:")
        resume_info = Resume.model_validate_json(resume_json)
    except ValidationError as e:
        print("Incorrect format:", e)

    return resume_info

def final_score(job_info, resume_info):
    match_score_schema = MatchScore.model_json_schema()
    system_prompts = f"""You are an expert HR assistant that evaluates the match between a job description and a candidate's resume. The expected output should be in the following JSON format: {match_score_schema} compare through job description: {job_info} and resume information {resume_info} + IMPORTANT: Please ensure that the output is a valid JSON object and does not contain any additional text or explanations. The output should strictly adhere to the specified JSON format. Do not include any additional text or explanations in your response. Do not invent any information that is not present in the job description or resume and give it a score out of 100 and tell me the details why you gave that score."""
    message = {"role": "system", "content": system_prompts}
    response_format={
        "type": "json_object"
    }

    messages = [message]
    answer = client.chat.completions.create(model=model, messages=messages, response_format=response_format)
    output_json = answer.choices[0].message.content
    final_score_json = output_json

    try:
        print("parsing final score:")
        final_score_info = MatchScore.model_validate_json(final_score_json)
    except ValidationError as e:
        print("Incorrect format:", e)

    return final_score_info

##resume parser

resume_dir = Path("resume")
all_resumes = []

for resume_path in sorted(resume_dir.iterdir()):
    if resume_path.suffix.lower() not in [".pdf", ".docx"]:
        continue  # skip anything that isn't a resume

    print(f"\nProcessing {resume_path.name}...")
    try:
        resume_text = read_resume(resume_path)
        parsed_resume = parse_resume(resume_text)
        time.sleep(5)
        resume = final_score(job_info, parsed_resume)
        time.sleep(5)
    except Exception as e:
        print(f"Skipping {resume_path.name}: {e}")
        continue

    all_resumes.append({
        "name": parsed_resume.name,
        "score": resume.skill_match_score,
        "details": resume.details
    })

all_resumes_sorted = sorted(all_resumes, key=lambda x: x["score"], reverse=True)

top_5_resumes = all_resumes_sorted[:5]
bottom_5_resumes = all_resumes_sorted[-5:]

print("Top 5 Resumes:")
for resume in top_5_resumes:
    print(f"Name: {resume['name']}, Score: {resume['score']}")
    print(f"Details: {resume['details']}")

for resume in bottom_5_resumes:
    print(f"Name: {resume['name']}, Score: {resume['score']}")
    print(f"Details: {resume['details']}")

