# SkillMatch AI: Intelligent Resume Screening & Skill Gap Analyzer

**An intelligent NLP-based resume screening tool that ranks candidates based on job requirements and highlights skill gaps.**

---

## 🎯 Project Objective

This project automates the resume screening process by:
- Reading resumes (PDF or text)
- Extracting key skills
- Comparing them with a Job Description
- Ranking candidates by relevance
- Identifying missing skills

---
## 📁 Project Structure
```bash
skill-match-analyzer/
├── SkillMatch_AI_Resume_Ranking.ipynb    # Jupyter Notebook
├── Resume.csv                            # Original dataset
├── data/                         
│   └── resume/                             # Resume PDFs
│       ├── HR/
│       ├── AVIATION/
│       └── ... (other categories)
├── Resume_Screening_Results.csv          # Output results
├── requirements.txt
└── README.md
```
## 🚀 Features

- **PDF Support**: Directly analyze PDF resumes
- **Skill Extraction**: Automatically detects important HR skills
- **Smart Matching**: Uses TF-IDF + Cosine Similarity
- **Skill Gap Analysis**: Shows missing skills
- **Ranking System**: Ranks candidates from best to worst
- **Simple Interface**: Easy to use for new resumes

---

## 🛠️ How to Use

### 1. Install Dependencies

```bash
pip install requirements.txt
```
### 2. Run the Tool
```Bash
python resume_screening.py
```
### 3. Usage Options

**Option 1:** Paste resume text directly

*OR*

**Option 2:** Enter path of a PDF resume file

Example:
```Bash2
Resume Screening Tool (PDF Supported)
Type 'exit' to quit

Options:
1. Paste resume text
2. Analyze PDF file

Enter choice (1 or 2): 2
Enter full path of PDF file: data/data/HR/16852973.pdf

```
### 📊 Sample Output
#### 📋 SCREENING RESULT - HR Manager Resume
| Metric | Details |
| :--- | :--- |
| **Match Score** | 82.4% (0.824) |
| **Skills Found** | 14 / 18 |
| **Missing Skills** | `fmla`, `hris` |

## 🔧 Customization

1. Change Job Description

2. Edit the JOB_DESCRIPTION variable in resume_screening.py:

3. Python JOB_DESCRIPTION = `"""
We are hiring a Senior HR Specialist..."""`

4.  Add More Skills

5. Update the IMPORTANT_SKILLS list as needed.

## 🧠 Technologies Used

| Technology | Purpose |
|------------|----------|
| 🐍 Python | Core programming language |
| 🤖 scikit-learn | TF-IDF Vectorization & Cosine Similarity |
| 🌐 BeautifulSoup | Text Cleaning & HTML Parsing |
| 📄 PyPDF | PDF Text Extraction & Parsing |
| 🐼 Pandas | Data Handling & Processing |


## 📈 Future Enhancements

- Batch processing (multiple PDFs at once)
- Streamlit Web Interface
- Advanced ML models (BERT)
- Export detailed PDF reports
- Candidate database
<br />

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&height=60&section=footer" width="100%" />
</p>

<div align="center">

## Let's Connect! 🤝
If you have questions about this project or want to collaborate on ML projects:

[![LinkedIn](https://img.shields.io/badge/-LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/jovin-ryan-samuel/)
[![Email](https://img.shields.io/badge/-Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:jovinryan20@gmail.com)
[![GitHub](https://img.shields.io/badge/-GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/jovinryan20)

---
*Created by **Jovin Ryan Samuel❤***
</div>