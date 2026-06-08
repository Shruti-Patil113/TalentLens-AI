# 🎯 TalentLens AI

## ATS Resume Intelligence Platform

TalentLens AI is an AI-powered ATS (Applicant Tracking System) Resume Intelligence Platform that analyzes resumes against job descriptions and evaluates candidate-job compatibility using Natural Language Processing (NLP) techniques.

The system processes resumes and job descriptions, extracts relevant skills and keywords, calculates a match score, and provides intelligent recommendations to help candidates optimize their resumes and recruiters streamline the screening process.

---

## 📌 Problem Statement

Recruiters often receive hundreds of resumes for a single job opening, making manual screening time-consuming and inefficient.

Similarly, candidates struggle to understand whether their resumes align with specific job requirements.

TalentLens AI aims to automate the resume screening process by comparing resumes with job descriptions and generating ATS compatibility scores, helping both recruiters and job seekers make better decisions.

---

## 🚀 Features

* Resume Upload (PDF)
* Job Description Upload (PDF)
* ATS Match Score Calculation
* Resume-to-JD Compatibility Analysis
* Skill Extraction
* Keyword Matching
* Candidate Evaluation
* Intelligent Recommendations
* Real-Time Analysis
* User-Friendly Flask Interface

---

## 🛠️ Tech Stack

### Programming Language

* Python

### Machine Learning & NLP

* Scikit-Learn
* TF-IDF Vectorization
* Cosine Similarity
* NLTK

### Backend

* Flask

### Frontend

* HTML
* CSS
* JavaScript

### Data Processing

* NumPy
* Pandas

### PDF Processing

* PyPDF2
* PDFPlumber

---

## 📂 Project Structure

```text
TalentLens-AI/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── home.html
│
├── sample_jds/
│   ├── Backend_MERN_JD.pdf
│   ├── Frontend_MERN_JD.pdf
│   ├── Graphic_Designer_JD.pdf
│   └── ML_Intern_JD.pdf
│
├── sample_resumes/
│   ├── Frontend_Developer_Rahul_Sharma.pdf
│   ├── Machine_Learning_Engineer_Priya_Patel.pdf
│   ├── Backend_MERN_Developer_Arjun_Verma.pdf
│   └── Graphic_Designer_Neha_Singh.pdf
│
└── screenshots/
```

---

## ⚙️ How It Works

### Step 1: Resume Upload

The user uploads a resume in PDF format.

---

### Step 2: Job Description Upload

The user uploads a job description document.

---

### Step 3: Text Extraction

The system extracts textual content from both documents using PDF parsing libraries.

---

### Step 4: NLP Preprocessing

The extracted text undergoes preprocessing:

* Lowercasing
* Stopword Removal
* Tokenization
* Text Cleaning
* Keyword Extraction

---

### Step 5: Feature Extraction

TF-IDF Vectorization converts resume and job description text into numerical vectors.

---

### Step 6: Similarity Analysis

Cosine Similarity is used to compare the resume against the job description and calculate the match percentage.

---

### Step 7: Result Generation

The system generates:

* ATS Match Score
* Resume Compatibility Percentage
* Matching Skills
* Missing Keywords
* Improvement Suggestions

---

## 📊 Sample Analysis

### Resume

**Frontend Developer Resume**

### Job Description

**Frontend MERN Developer**

### Output

```text
ATS Match Score: 87%

Matching Skills:
✔ React.js
✔ JavaScript
✔ HTML
✔ CSS
✔ Git

Missing Skills:
✖ Redux
✖ TypeScript

Recommendation:
Add projects demonstrating Redux and TypeScript experience to improve ATS compatibility.
```

---

## 🖥️ Installation

Clone the repository:

```bash
git clone https://github.com/Shruti-Patil113/TalentLens-AI.git
```

Move into the project directory:

```bash
cd TalentLens-AI
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## 📸 Screenshots

### Home Page

![alt text](Home.png)

### Resume & JD Upload

![alt text](<PDF upload.png>)

### Analysis Result

![alt text](Result.png)

---

## 📄 Sample Files Included

The repository includes sample documents for testing:

### Sample Resumes

* Frontend Developer Resume
* Backend MERN Developer Resume
* Machine Learning Engineer Resume
* Graphic Designer Resume

### Sample Job Descriptions

* Frontend MERN Developer
* Backend MERN Developer
* Machine Learning Intern
* Graphic Designer

---

## 🎯 Future Enhancements

* Skill Gap Analysis
* Resume Improvement Suggestions
* ATS Score Visualization Dashboard
* Multiple Resume Comparison
* Recruiter Analytics Dashboard
* Candidate Ranking System
* Resume Parsing using LLMs
* AI-Powered Career Recommendations

---

## 📈 Learning Outcomes

Through this project I gained experience in:

* Natural Language Processing (NLP)
* Information Retrieval Techniques
* TF-IDF Vectorization
* Cosine Similarity Analysis
* PDF Parsing and Text Extraction
* Flask Web Development
* Machine Learning Integration
* Git & GitHub Workflow

---

## 👩‍💻 Author

**Shruti Patil**

Python Developer | Machine Learning Enthusiast | AI Student

GitHub: https://github.com/Shruti-Patil113

---

## ⭐ If you found this project useful, consider giving it a star.
