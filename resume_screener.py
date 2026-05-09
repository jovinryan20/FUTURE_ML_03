# SIMPLE RESUME SCREENING TOOL - PDF SUPPORT

import re
import sys
from bs4 import BeautifulSoup
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

JOB_DESCRIPTION = """
We are hiring an experienced HR Manager. 
We need skills in recruiting, employee relations, benefits, payroll, 
HRIS systems, performance management, FMLA, leadership and communication.
"""

IMPORTANT_SKILLS = [
    'hr', 'human resources', 'recruiting', 'recruitment', 'onboarding', 'benefits', 
    'payroll', 'employee relations', 'fmla', 'hris', 'talent acquisition',
    'performance management', 'training', 'compensation', 'leadership',
    'communication', 'microsoft office', 'excel'
]


def clean_resume(text):
    if not isinstance(text, str):
        return ""
    text = BeautifulSoup(text, "html.parser").get_text()
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip().lower()
    return text


def find_skills(text):
    return [skill for skill in IMPORTANT_SKILLS if skill in text]


def get_missing_skills(found_skills):
    jd_lower = JOB_DESCRIPTION.lower()
    return [skill for skill in IMPORTANT_SKILLS 
            if skill in jd_lower and skill not in found_skills]


def read_pdf(file_path):
    """Read text from PDF file"""
    try:
        from pypdf import PdfReader
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text
    except Exception as e:
        print(f"❌ Error reading PDF: {e}")
        return None



def screen_resume(resume_text, candidate_name="Candidate"):
    clean_text = clean_resume(resume_text)
    skills = find_skills(clean_text)
    missing = get_missing_skills(skills)
    
    # Calculate match score
    all_text = [clean_text, JOB_DESCRIPTION.lower()]
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf = vectorizer.fit_transform(all_text)
    score = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
    
    # Display Result
    print("\n" + "="*70)
    print(f"📋 SCREENING RESULT - {candidate_name}")
    print("="*70)
    print(f"Match Score      : {score:.1%}   ({score:.3f})")
    print(f"Skills Found     : {len(skills)} / {len(IMPORTANT_SKILLS)}")
    print(f"Missing Skills   : {missing if missing else 'None - Excellent Match!'}")
    print("="*70)



if __name__ == "__main__":
    print("Resume Screening Tool (PDF Supported)")
    print("Type 'exit' to quit\n")
    
    while True:
        print("Options:")
        print("1. Paste resume text")
        print("2. Analyze PDF file")
        choice = input("\nEnter choice (1 or 2): ").strip()
        
        if choice == 'exit':
            break
            
        if choice == '2':
            pdf_path = input("Enter full path of PDF file: ").strip()
            resume_text = read_pdf(pdf_path)
            if resume_text is None:
                continue
            candidate_name = pdf_path.split("\\")[-1] if "\\" in pdf_path else pdf_path
        else:
            print("Paste resume text below:")
            resume_text = input()
            candidate_name = "Manual Input"
        
        if resume_text and resume_text.strip():
            screen_resume(resume_text, candidate_name)
        
        print("\n" + "-"*70 + "\n")