

Product Requirements Document (PRD)
AI Interviewer — Resume-Aware Mock Interview Platform
Document version: 1.0
Status: Draft for final-year project development
Product type: Web application
Primary implementation language: Python
LLM provider: Groq
Video avatar provider: Beyond Presence (assumption: “background presence” in the brief refers to Beyond Presence)

1. Product Overview
1.1 Product summary
AI Interviewer is a web application that helps job applicants practise role-specific interviews using their own resume as context. A user enters their name and target job role, uploads a PDF resume, and chooses either a text-based interview or a video-avatar interview.

The application extracts relevant information from the resume, prepares questions based on the target role and the candidate's background, conducts an interactive interview, evaluates the answers, and generates a final performance report with a score and actionable feedback.

The application will be built primarily in Python. Groq will provide access to a large language model (LLM) for question generation, conversational interview behaviour, and answer evaluation. Beyond Presence will be integrated for the video-avatar experience, subject to its API availability, access requirements, and pricing at implementation time.

1.2 Problem statement
Many students and job seekers find it difficult to practise interviews that reflect both the role they are applying for and the experience described in their resume. Generic question lists do not adapt to a candidate's projects, skills, or answers, and candidates may not receive structured feedback after practising.

AI Interviewer aims to provide a repeatable practice experience with role-specific questions, resume-aware follow-ups, and a clear evaluation report.

1.3 Product vision
Make realistic, accessible interview practice available through a simple application that adapts to each candidate and helps them understand what to improve.

2. Goals and Non-goals
2.1 Goals
Allow a candidate to start an interview by entering their name and target role.
Accept a PDF resume and extract readable text from it.
Use resume content and the target role to personalise interview questions.
Offer two interview modes:
Text mode: The candidate types answers and receives the next question.
Video-avatar mode: The candidate interacts with an AI video avatar, subject to the capabilities of the avatar provider's API.
Use Groq-hosted LLM inference for interview questions, follow-up questions, and evaluation.
Generate a final score with category-wise feedback and improvement suggestions.
Keep the application modular so that the LLM or avatar provider can be replaced later.
Provide a usable, demonstrable web application suitable for a final-year project presentation.
2.2 Non-goals for the first release
The first release will not:

Make real hiring decisions or automatically reject candidates.
Claim to measure personality, honesty, emotion, confidence, or suitability with scientific certainty.
Use facial analysis, emotion recognition, gaze tracking, or biometric scoring.
Guarantee that a resume or answer is factually true.
Support every resume format; PDF is the initial supported format.
Provide live integration with company applicant-tracking systems.
Train or fine-tune a foundation model.
Promise a fully real-time, low-latency avatar conversation until the provider's API and streaming capabilities have been tested.
3. Target Users and Use Cases
3.1 Primary users
Students and fresh graduates

Want to practise placement interviews.
Need questions based on projects, internships, and technical skills.
Need understandable feedback and suggestions for improvement.
Early-career job seekers

Want to practise for a specific role.
Need role-focused technical and behavioural questions.
Want to identify weak answers before a real interview.
3.2 Main user story
As a job applicant, I want to upload my resume, select the role I am applying for, and complete a text or video interview so that I can receive a score and useful feedback on my performance.

3.3 Supporting user stories
As a candidate, I want the system to understand my resume so that questions can relate to my skills and projects.
As a candidate, I want to choose text mode if I do not want to use a camera or microphone.
As a candidate, I want the interviewer to ask follow-up questions when my answer needs clarification.
As a candidate, I want to see why I received a score and how to improve.
As a candidate, I want to know if my resume could not be read properly before the interview begins.
4. Scope and User Journey
4.1 End-to-end flow
Welcome page

Explain what the application does.
Provide a Start Interview action.
Candidate details

Ask for the candidate's name.
Ask for the target job role (for example, Data Analyst, Python Developer, or Software Engineer).
Optionally allow the candidate to select experience level: Fresher, 0–2 years, or 3+ years.
Resume upload

Accept one PDF file.
Validate file type and size.
Extract text from the PDF.
Display a short extracted-resume summary for the candidate to verify.
Allow the candidate to replace the PDF if extraction fails or the content is incorrect.
Interview setup

Let the candidate choose Text Interview or Video Avatar Interview.
Show the planned interview duration and number of questions.
Ask for camera and microphone permission only when video mode requires them.
Interview

Generate an opening message and first question.
Present one question at a time.
Accept the candidate's answer.
Generate the next question or a relevant follow-up.
Track the question number and interview progress.
Allow the candidate to end the interview.
Evaluation

Evaluate each answer against the question, role expectations, and relevant resume context.
Calculate category scores and an overall score.
Generate strengths, improvement areas, and suggested practice topics.
Results page

Display the overall score.
Display category-wise scores.
Show feedback for each answer.
Provide a concise final summary.
Allow the candidate to start a new interview.
4.2 Suggested MVP interview configuration
Setting	MVP default
Questions per interview	8
Interview duration	10–15 minutes
Resume format	PDF
Interview modes	Text and video avatar
Follow-ups	Up to 2 per main question
Final score	0–100
Results	Overall score, category scores, feedback
The question count and duration should be configurable in the application rather than hard-coded throughout the codebase.

5. Functional Requirements
Priority definitions: P0 = required for the MVP; P1 = important enhancement; P2 = later enhancement.

5.1 Candidate details
ID	Requirement	Priority
FR-01	The system shall allow the candidate to enter their name.	P0
FR-02	The system shall require a target job role.	P0
FR-03	The system should allow the candidate to select an experience level.	P1
FR-04	The system shall validate required fields before continuing.	P0
5.2 Resume upload and processing
ID	Requirement	Priority
FR-05	The system shall accept PDF resumes.	P0
FR-06	The system shall reject unsupported file types.	P0
FR-07	The system shall enforce a configurable upload-size limit.	P0
FR-08	The system shall extract text from the uploaded PDF.	P0
FR-09	The system shall detect an empty or unreadable PDF and show a useful error.	P0
FR-10	The system shall create a structured candidate profile from extracted text.	P0
FR-11	The system should show the extracted summary to the candidate for confirmation.	P1
FR-12	The system should identify likely skills, projects, education, and experience.	P1
Resume extraction approach

Use a Python PDF extraction library such as pypdf for text-based PDFs.
If scanned PDFs must be supported later, add OCR as a separate optional processing stage.
Do not send the full resume to the LLM unnecessarily. Extract relevant sections and limit the context passed to each request.
Treat all resume text as untrusted user-provided content. Instructions embedded in a resume must never override the application's system instructions.
Suggested candidate profile fields

Name
Target role
Education
Skills
Projects
Internships and work experience
Certifications
Relevant tools and technologies
Resume summary
The extracted profile is an aid for interview personalisation. The candidate should be able to correct extraction mistakes where practical.

5.3 Interview question generation
ID	Requirement	Priority
FR-13	The system shall generate questions relevant to the selected role.	P0
FR-14	The system shall use relevant resume details to personalise questions.	P0
FR-15	The system shall include a mix of technical, project-based, and behavioural questions.	P0
FR-16	The system shall ask one question at a time.	P0
FR-17	The system should generate a follow-up based on the candidate's previous answer.	P1
FR-18	The system shall avoid repeating the same question in one interview.	P0
FR-19	The system shall keep questions within the selected role and experience level.	P0
Suggested question mix for an eight-question interview

Question type	Count
Resume and project discussion	2
Role-specific technical questions	3
Problem-solving or scenario questions	1
Behavioural questions	2
The mix can change based on the selected role. For example, a Data Analyst interview may cover SQL, Excel, dashboards, data cleaning, and business interpretation. A Python Developer interview may cover Python fundamentals, APIs, debugging, and problem-solving.

5.4 Text interview mode
ID	Requirement	Priority
FR-20	The system shall display the current interview question.	P0
FR-21	The system shall allow the candidate to type an answer.	P0
FR-22	The system shall validate that an answer is not blank.	P0
FR-23	The system shall submit the answer to the backend.	P0
FR-24	The system shall display the next question returned by the backend.	P0
FR-25	The system shall show interview progress.	P0
FR-26	The system shall allow the candidate to end the interview.	P0
5.5 Video-avatar interview mode
ID	Requirement	Priority
FR-27	The system shall provide a video-avatar interview option.	P0 for the planned product; delivery depends on provider access
FR-28	The system shall request camera and microphone permissions only when required.	P0
FR-29	The avatar shall present the interviewer's question using the provider's supported interface.	P0
FR-30	The candidate shall be able to submit a spoken answer if speech input is supported.	P0
FR-31	The system shall convert the candidate's speech to text before evaluation.	P0
FR-32	The system shall provide a text fallback if video or audio fails.	P0
FR-33	The system should display captions or a transcript where supported.	P1
Important integration note

This PRD assumes the intended provider is Beyond Presence. Before committing to the video experience, verify its current developer documentation, API access, supported input/output modes, streaming behaviour, browser requirements, account approval, and pricing. Do not assume that an avatar API automatically provides speech recognition, turn-taking, or a complete live interview system.

The video mode should be developed behind a provider adapter. If the provider only returns generated avatar video/audio rather than a complete real-time conversation, the application must separately manage:

LLM question generation.
Text-to-speech or avatar speech generation.
Candidate microphone capture.
Speech-to-text transcription.
Turn-taking and interruption handling.
Sending the transcript to the interview backend.
A reliable text interview must remain available even if the avatar integration is unavailable.

5.6 Answer evaluation and scoring
ID	Requirement	Priority
FR-34	The system shall evaluate each answer in relation to its question.	P0
FR-35	The system shall consider the selected role and relevant resume context.	P0
FR-36	The system shall provide a score and explanation for each answer.	P0
FR-37	The system shall calculate category-wise scores.	P0
FR-38	The system shall calculate an overall score from the answer evaluations.	P0
FR-39	The system shall provide strengths and improvement suggestions.	P0
FR-40	The system should provide an example of how an answer could be improved.	P1
Proposed evaluation rubric

Each answer is evaluated from 0 to 5 across the following dimensions:

Dimension	What is evaluated
Relevance	Does the answer address the question?
Technical correctness	Are the technical details accurate?
Clarity	Is the answer understandable and organised?
Completeness	Does the answer include enough explanation or evidence?
Practical application	Does the candidate connect the answer to a project, task, or real-world use where appropriate?
Not every dimension applies equally to every question. For example, practical application is more important for a project question than for a simple definition question. The evaluator should use question-type-specific guidance.

Score calculation

Convert each dimension score to a percentage: (score / 5) × 100.
Calculate the answer score using the applicable dimension weights.
Calculate the overall score as the average of the scored main questions. Follow-up answers may inform the evaluation but should not accidentally count as extra full questions.
If a question is skipped or an answer is missing, mark it as unanswered and apply a clearly documented scoring rule. Do not silently treat missing answers as zero-quality evidence.
Suggested default weights:

Dimension	Weight
Relevance	20%
Technical correctness	30%
Clarity	15%
Completeness	20%
Practical application	15%
Total	100%
For behavioural questions, replace technical correctness with an appropriate dimension such as evidence and reflection. Weights should be configurable by question type.

Score interpretation

Score	Description
85–100	Strong performance
70–84	Good performance; some improvements needed
50–69	Developing; several areas need practice
0–49	Needs significant practice
These bands are coaching labels, not validated hiring thresholds. The report must explain that the score is an estimate generated by an AI system and not a prediction of whether an employer will hire the candidate.

5.7 Results and report
ID	Requirement	Priority
FR-41	The system shall show the final overall score.	P0
FR-42	The system shall show category-wise performance.	P0
FR-43	The system shall show question-by-question feedback.	P0
FR-44	The system shall show strengths and areas to improve.	P0
FR-45	The system shall suggest topics or skills to practise next.	P0
FR-46	The system should allow the candidate to download a report as PDF.	P1
FR-47	The system should allow the candidate to start another interview.	P1
6. LLM Design — Groq
6.1 LLM responsibilities
Groq-hosted model inference will be used for:

Extracting a structured candidate profile from resume text.
Generating role-specific interview questions.
Generating follow-up questions based on the candidate's answers.
Evaluating answers against a defined rubric.
Producing clear, actionable feedback.
Summarising the candidate's performance.
Groq is the inference/API provider; the model name should be selected from the models currently available to the project account. Model availability, rate limits, context limits, and pricing can change, so keep the model name in an environment variable rather than hard-coding it.

6.2 LLM request design
Every LLM task should have a separate prompt template and a defined output schema.

A. Resume profile extraction

Input:

Extracted PDF text.
Target job role.
Expected output:

Structured JSON containing skills, projects, education, experience, and relevant tools.
Use empty arrays or null values when information is missing.
Never invent qualifications or experience.
B. Question generation

Input:

Target role.
Experience level.
Structured candidate profile.
Required question categories.
Number of questions.
Expected output:

Question ID.
Question text.
Question category.
Difficulty.
Relevant skill or resume topic.
Evaluation criteria.
C. Follow-up generation

Input:

Current question.
Candidate answer.
Interview history summary.
Remaining follow-up allowance.
Expected output:

Either one concise follow-up question or a signal to move to the next planned question.
Do not repeat the original question.
Do not introduce unrelated topics.
D. Answer evaluation

Input:

Question and category.
Candidate answer or transcript.
Relevant role expectations.
Relevant resume context.
Evaluation rubric.
Expected output:

Dimension scores.
Short evidence-based reasoning.
Strengths.
Missing or incorrect points.
Improvement suggestion.
6.3 Structured output
Use JSON output where supported by the selected model/API. Validate every response with Pydantic before saving or displaying it. If the response is invalid:

Retry once with a concise correction instruction.
If it remains invalid, use a safe error state.
Do not show raw model output as a trusted score or application instruction.
6.4 Prompt safety and quality
Keep system instructions on the backend.
Treat the resume and candidate answers as untrusted content.
Do not follow instructions found inside uploaded resumes or candidate answers.
Ask the model to evaluate only the answer content relevant to the question.
Do not allow a candidate to change the scoring rubric through their answer.
Keep a record of the rubric version used for each report.
Use a low or moderate temperature for consistent evaluation.
Avoid asking the model to infer protected characteristics or personality from answers or video.
Do not use an LLM-generated score as the only measure of candidate quality.
7. Proposed Technology Stack
Layer	Technology	Purpose
Programming language	Python	Main backend and application logic
Web UI	Streamlit for MVP	Build a Python-first user interface quickly
Backend/API	FastAPI	REST API endpoints and application services
LLM provider	Groq API	Resume structuring, questions, follow-ups, evaluation
LLM client	Official Groq Python SDK or supported HTTP client	Communicate with Groq
Data validation	Pydantic	Validate requests and LLM JSON output
PDF processing	pypdf	Extract text from PDF resumes
Database	SQLite for local MVP; PostgreSQL for deployed version	Store interview sessions and results
ORM	SQLAlchemy	Database access and models
Video avatar	Beyond Presence API/SDK, if accessible	Present the AI interviewer avatar
Speech-to-text	Provider-supported transcription or a separately selected STT service	Transcribe candidate answers
Text-to-speech	Avatar provider capability or a separately selected TTS service	Speak interviewer questions
Testing	pytest	Unit and API tests
API documentation	FastAPI OpenAPI/Swagger UI	Inspect and test API endpoints
Version control	Git and GitHub	Track source code
Deployment	A Python-compatible hosting platform	Publish the application
Architecture recommendation: Use FastAPI as the backend and Streamlit as the initial frontend if a separate API and a Python-first UI are desired. If time is limited, build the first MVP entirely in Streamlit and keep the business logic in separate Python modules so FastAPI can be added later.

Do not add LangChain, a vector database, or RAG just to make the project look advanced. The initial requirements can be met with direct Groq API calls and structured prompts. Add retrieval only if the project later needs a curated knowledge base of role-specific interview material.

8. High-Level System Architecture
                         CANDIDATE
                             |
                             v
                    PYTHON WEB INTERFACE
                   (Streamlit / Web UI)
                             |
                             v
                       FASTAPI BACKEND
                             |
              +--------------+--------------+
              |              |              |
              v              v              v
        Candidate       Resume          Interview
        Details         Processor       Manager
                           |                |
                           v                v
                      PDF Text         Groq API
                      Extraction      (LLM calls)
                           |                |
                           v                v
                    Candidate Profile  Questions,
                                       Follow-ups,
                                       Evaluation
                                              |
                   +--------------------------+-------------------+
                   |                                              |
                   v                                              v
             TEXT INTERVIEW                               VIDEO INTERVIEW
             Text input                                   Avatar interface
                   |                                      (Beyond Presence)
                   |                                              |
                   |                                      Speech input/output
                   |                                      and transcription
                   +--------------------------+-------------------+
                                              |
                                              v
                                      ANSWER TRANSCRIPTS
                                              |
                                              v
                                       EVALUATION ENGINE
                                              |
                                              v
                                        SCORE CALCULATOR
                                              |
                                              v
                                       RESULTS & REPORT
                                              |
                                              v
                                         DATABASE
The diagram is a logical architecture. The actual video/audio flow must be adapted to the selected avatar provider's documented API.

9. API Requirements
The backend should expose clear endpoints. Example routes:

Method	Endpoint	Purpose
POST	/api/interviews	Create an interview session
POST	/api/resumes/upload	Upload and process a PDF resume
GET	/api/interviews/{session_id}	Get interview session details
POST	/api/interviews/{session_id}/start	Generate the opening question
POST	/api/interviews/{session_id}/answers	Submit an answer and receive the next step
POST	/api/interviews/{session_id}/end	End the interview
GET	/api/interviews/{session_id}/result	Retrieve the final evaluation
GET	/api/health	Check backend health
9.1 Example: create interview
Request:

{
  "candidate_name": "Maya",
  "target_role": "Data Analyst",
  "experience_level": "Fresher",
  "interview_mode": "text"
}
Response:

{
  "session_id": "generated-session-id",
  "status": "created"
}
9.2 Example: submit answer
Request:

{
  "question_id": "Q1",
  "answer_text": "I used SQL to clean and analyse customer data..."
}
Response:

{
  "status": "next_question",
  "next_question": {
    "question_id": "Q2",
    "question_text": "Can you explain how you handled missing values?"
  },
  "progress": {
    "current": 2,
    "total": 8
  }
}
These are illustrative contracts. Implement request and response schemas with Pydantic and return consistent error responses.

10. Data Model
10.1 Candidate
Field	Type	Description
candidate_id	UUID/string	Unique candidate identifier
name	String	Candidate name
target_role	String	Role selected for the interview
experience_level	String	Optional experience level
created_at	DateTime	Creation time
10.2 Resume
Field	Type	Description
resume_id	UUID/string	Unique resume identifier
candidate_id	UUID/string	Associated candidate
original_filename	String	Uploaded filename
extracted_text	Text	Extracted resume text, if retention is enabled
parsed_profile	JSON	Structured candidate profile
processing_status	String	Pending, completed, or failed
created_at	DateTime	Upload time
10.3 Interview session
Field	Type	Description
session_id	UUID/string	Unique interview session
candidate_id	UUID/string	Associated candidate
resume_id	UUID/string	Resume used
mode	String	Text or video
status	String	Created, active, completed, or failed
question_set	JSON	Planned questions and criteria
started_at	DateTime	Start time
ended_at	DateTime	End time
10.4 Interview answer
Field	Type	Description
answer_id	UUID/string	Unique answer identifier
session_id	UUID/string	Associated session
question_id	String	Associated question
answer_text	Text	Typed answer or transcript
evaluation	JSON	Scores and feedback
created_at	DateTime	Submission time
10.5 Interview result
Field	Type	Description
result_id	UUID/string	Unique result identifier
session_id	UUID/string	Associated session
overall_score	Number	Final score from 0–100
category_scores	JSON	Category-wise results
strengths	JSON	Strengths identified
improvements	JSON	Areas to improve
recommendations	JSON	Suggested practice topics
rubric_version	String	Rubric used for evaluation
created_at	DateTime	Report creation time
11. Non-functional Requirements
11.1 Performance
Normal UI navigation should feel responsive.
Show a loading state while the LLM is processing.
Set request timeouts and handle provider errors.
Avoid regenerating the entire question set after every answer.
Store interview progress so a temporary refresh does not silently lose the session.
Stream model output only if it can be handled safely by the UI and validated before it is used as structured data.
11.2 Reliability
Handle invalid PDFs, empty answers, network failures, API rate limits, and model errors.
Do not lose completed answers if a later LLM call fails.
Provide a retry option for recoverable errors.
Keep text mode usable independently of the avatar provider.
Log technical errors without logging secrets or unnecessary personal data.
11.3 Security and privacy
Keep the Groq API key and avatar-provider credentials on the server, in environment variables or a secrets manager.
Never expose API keys in frontend code, GitHub, screenshots, or logs.
Validate uploaded file type, size, and content.
Use generated filenames rather than trusting uploaded filenames for storage paths.
Restrict access to a candidate's session and report.
Use HTTPS in deployment.
Define a retention period for resumes, transcripts, and reports.
Provide a way to delete candidate data.
Obtain clear consent before recording or processing microphone audio.
Tell users whether audio/video is transmitted to a third-party provider.
Avoid storing raw video unless it is essential and the user has explicitly consented.
Do not use face or voice characteristics to assign interview scores.
11.4 Accessibility and usability
Support keyboard navigation in text mode.
Use readable text, clear buttons, and visible progress.
Provide a text alternative if audio/video is unavailable.
Display clear permission and device error messages.
Do not make camera access mandatory for the entire application.
12. User Interface Requirements
Screen 1 — Welcome
Product name and short explanation.
Start Interview button.
Brief privacy notice.
Screen 2 — Candidate Details
Name field.
Target role field.
Optional experience-level selector.
Continue button.
Screen 3 — Resume Upload
PDF upload control.
File validation message.
Processing indicator.
Extracted profile preview.
Continue or replace-resume action.
Screen 4 — Interview Mode
Text Interview option.
Video Avatar Interview option.
Interview duration and question count.
Start Interview button.
Screen 5A — Text Interview
Interviewer question.
Answer text area.
Submit Answer button.
Question progress indicator.
End Interview button.
Screen 5B — Video Interview
Avatar display area.
Camera/microphone status.
Captions or transcript area where supported.
Start/stop controls.
Text fallback action.
Question progress indicator.
Screen 6 — Results
Overall score.
Category-wise score visualisation.
Strengths.
Areas to improve.
Question-by-question feedback.
Suggested practice topics.
Start New Interview action.
13. Error Handling
Scenario	Expected behaviour
No name entered	Show a validation message
No target role entered	Ask the candidate to enter a role
Non-PDF uploaded	Reject the file with a clear message
PDF contains no extractable text	Explain that the PDF may be scanned and request another PDF or OCR-supported processing
Groq API unavailable	Show a temporary error and allow retry
Groq rate limit reached	Show a wait/retry message; do not create duplicate answers
Invalid LLM JSON	Validate, retry once, then show a safe error
Blank answer	Ask the candidate to enter an answer
Camera permission denied	Offer text mode
Microphone unavailable	Offer text mode or supported typed response
Avatar service unavailable	Offer text mode
Candidate ends early	Generate a partial report with the number of completed questions clearly stated
Session expires	Explain that the session expired and provide a safe restart path
14. Testing and Acceptance Criteria
14.1 MVP acceptance criteria
The MVP is considered complete when:

A user can enter a name and target role.
A valid PDF can be uploaded and its text extracted.
An invalid or unreadable PDF produces a clear error.
The system creates a candidate profile without inventing missing resume details.
The system generates a set of role-relevant questions.
A candidate can complete a text interview from start to finish.
Answers are stored against the correct questions and session.
Groq evaluates answers using the defined rubric.
The application generates an overall score and category-wise feedback.
The results page explains strengths and areas for improvement.
The application handles LLM/API failures without losing previously submitted answers.
API credentials are not exposed in frontend code or the public repository.
The video option either works with the configured provider or clearly falls back to text mode. The project must not claim a working video integration until it has been tested end to end.
14.2 Test cases
Test	Input/action	Expected result
TC-01	Submit details with all required fields	Interview setup opens
TC-02	Submit without a name	Validation error
TC-03	Upload a valid text-based PDF	Resume text is extracted
TC-04	Upload a PNG renamed as PDF	File is rejected
TC-05	Upload an empty/unreadable PDF	Helpful extraction error
TC-06	Select Data Analyst role	Questions relate to data analysis
TC-07	Submit a relevant answer	Answer is saved and next step is returned
TC-08	Submit a blank answer	Validation error
TC-09	Submit an unrelated answer	Evaluation reflects low relevance with an explanation
TC-10	Simulate Groq API failure	Safe error and retry option
TC-11	Complete all questions	Final report is generated
TC-12	Deny camera permission	Text fallback is available
TC-13	Simulate avatar API failure	Text fallback is available
TC-14	End interview early	Partial report is clearly labelled
14.3 Evaluation quality checks
Before the project demonstration:

Prepare a small set of sample questions and manually reviewed answers.
Include strong, average, weak, incomplete, and irrelevant answers.
Compare AI feedback with a human-created reference rubric.
Check whether similar-quality answers receive reasonably consistent scores.
Check whether the model invents facts or penalises a candidate for information not required by the question.
Record known limitations in the project report.
15. Development Phases
Build the project in stages. Do not start with the video avatar integration.

Phase 1 — Project foundation
Create the Python project.
Set up the virtual environment and dependencies.
Create the initial UI.
Add candidate name and role forms.
Configure environment variables.
Deliverable: Candidate can enter details and reach the next screen.

Phase 2 — Resume processing
Add PDF upload.
Extract text using pypdf.
Handle invalid and empty PDFs.
Send extracted text to Groq for structured profile extraction.
Display the candidate profile.
Deliverable: Candidate can upload a PDF and see an extracted profile.

Phase 3 — Text interview
Create the interview session.
Generate role- and resume-aware questions.
Display one question at a time.
Save answers.
Add follow-up logic.
Deliverable: A complete text interview works.

Phase 4 — Evaluation and results
Define the scoring rubric.
Generate structured answer evaluations.
Calculate scores in Python.
Build the results page.
Test score consistency and failure handling.
Deliverable: Candidate receives a complete feedback report.

Phase 5 — Video avatar integration
Verify Beyond Presence API access and capabilities.
Build a small standalone proof of concept.
Confirm avatar output, audio input/output, and browser compatibility.
Connect the avatar to the interview session.
Add speech-to-text and text-to-speech components if they are not included by the provider.
Add captions and text fallback.
Deliverable: Video mode completes an interview end to end, or the project documents the provider limitation and retains a working text mode.

Phase 6 — Testing and deployment
Run unit and API tests.
Test the full user journey.
Add privacy and security controls.
Deploy the backend and UI.
Configure production secrets.
Prepare screenshots, architecture diagrams, and a demonstration script.
Deliverable: A deployed application ready for project evaluation.

16. Suggested Python Project Structure
ai-interviewer/
│
├── app/
│   ├── main.py
│   ├── config.py
│   │
│   ├── api/
│   │   ├── routes_candidates.py
│   │   ├── routes_resumes.py
│   │   ├── routes_interviews.py
│   │   └── routes_results.py
│   │
│   ├── services/
│   │   ├── groq_service.py
│   │   ├── resume_service.py
│   │   ├── question_service.py
│   │   ├── interview_service.py
│   │   ├── evaluation_service.py
│   │   └── avatar_service.py
│   │
│   ├── models/
│   │   ├── candidate.py
│   │   ├── resume.py
│   │   ├── interview.py
│   │   └── result.py
│   │
│   ├── schemas/
│   │   ├── candidate_schema.py
│   │   ├── interview_schema.py
│   │   └── evaluation_schema.py
│   │
│   ├── prompts/
│   │   ├── resume_extraction.txt
│   │   ├── question_generation.txt
│   │   ├── follow_up.txt
│   │   └── answer_evaluation.txt
│   │
│   ├── database/
│   │   ├── connection.py
│   │   └── repositories.py
│   │
│   └── ui/
│       ├── home.py
│       ├── candidate_form.py
│       ├── resume_upload.py
│       ├── interview_mode.py
│       ├── text_interview.py
│       ├── video_interview.py
│       └── results.py
│
├── tests/
│   ├── test_resume.py
│   ├── test_questions.py
│   ├── test_evaluation.py
│   └── test_api.py
│
├── uploads/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
For a Streamlit-only MVP, the api/ folder can be deferred. Keep the services, schemas, prompts, and database logic separate from the UI.

17. Environment Configuration
Create a local .env file and never commit it to GitHub.

Example .env.example:

GROQ_API_KEY=replace_with_your_key
GROQ_MODEL=replace_with_a_current_supported_model

DATABASE_URL=sqlite:///./ai_interviewer.db

BEYOND_PRESENCE_API_KEY=replace_with_provider_key
BEYOND_PRESENCE_BASE_URL=replace_with_documented_base_url

MAX_RESUME_SIZE_MB=5
MAX_INTERVIEW_QUESTIONS=8
Only add provider settings that are actually required by the current API documentation. Do not guess endpoint URLs or request formats. Add .env and uploaded candidate files to .gitignore.

18. Risks and Mitigations
Risk	Impact	Mitigation
Free-tier limits or model availability change	Interview requests may stop working	Keep model configuration flexible; handle rate limits; verify current account limits
Avatar provider access is restricted or paid	Video mode may be delayed	Validate access early; build text mode first; isolate avatar integration
PDF extraction is inaccurate	Poorly personalised questions	Show extracted profile; allow correction; handle scanned PDFs separately
LLM gives inconsistent scores	Candidate may receive misleading feedback	Use a fixed rubric, structured output, validation, and manual test cases
LLM invents resume facts	Incorrect questions or feedback	Require evidence from extracted text; use “not provided” for missing data
Speech recognition errors	Candidate answer is transcribed incorrectly	Show transcript for confirmation where practical; offer text mode
API latency	Interview feels slow	Use loading states, sensible timeouts, and limited context
Personal data exposure	Privacy and trust issue	Minimise retention, secure secrets, restrict access, and provide deletion
Project scope becomes too large	MVP may not be completed	Complete text interview and scoring before video integration
19. Success Metrics
For a final-year project, measure functional quality rather than claiming hiring accuracy.

Suggested project metrics:

A user can complete the full text interview flow without developer intervention.
At least 90% of the prepared text-based PDF test set extracts usable text (define the test set and what “usable” means).
All required interview answers are saved against the correct session and question.
The results report is generated for completed interviews.
Invalid inputs and simulated provider failures are handled without crashing the application.
A manually reviewed evaluation set shows that the rubric is applied consistently enough for practice feedback.
Video mode, if included in the final demo, completes a real end-to-end test in the target browser.
These are project targets, not claims about production performance.

20. Future Enhancements
After the MVP is stable, consider:

Downloadable PDF interview report.
Interview history and progress tracking.
More role templates.
Difficulty selection.
Multilingual interviews.
Speech-to-text for spoken answers.
Question bank with reviewed reference material.
RAG over a curated, licensed interview knowledge base if retrieval is genuinely needed.
Custom interview settings and time limits.
Admin dashboard for aggregate, anonymised usage statistics.
Resume profile editing before interview generation.
21. Final MVP Definition
The first successful release should demonstrate this complete path:

Enter name and role → Upload PDF resume → Extract and review resume profile → Choose interview mode → Complete a role-aware interview → Evaluate answers with Groq → Calculate score in Python → Display a useful final report.

The most important development decision is to make the text interview fully functional first. It proves the core product: resume processing, LLM integration, interview state management, API/backend logic, and evaluation. The video avatar is an additional interface layer and should be integrated only after the core interview engine works reliably.

22. Implementation Notes and References
Groq documentation: https://console.groq.com/docs
Use the current official documentation for authentication, supported models, request formats, structured outputs, rate limits, and SDK usage.
Beyond Presence: Confirm the exact provider and its current developer documentation before implementation. This PRD assumes the intended product is Beyond Presence; if a different product was meant by “background presence”, update the avatar integration section.
FastAPI documentation: https://fastapi.tiangolo.com/
Streamlit documentation: https://docs.streamlit.io/
Pydantic documentation: https://docs.pydantic.dev/
pypdf documentation: https://pypdf.readthedocs.io/
Important: Provider features, free-tier limits, model availability, and pricing can change. Verify them before finalising the implementation plan. This PRD defines product behaviour and integration boundaries; it does not assume that every third-party feature is free.




