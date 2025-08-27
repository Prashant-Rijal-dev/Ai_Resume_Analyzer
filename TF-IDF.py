# This is the TF-IDF version for the same model
# This gave very poor results due to it not being able to capture semantic meaning
# Just in cas if i need it to benchmark these system I am not deleting this ocdee
# Vectorizer.py is also a part of it so I need to keep it.
# In the future If need no need to do anything just create a mode setting in the main.py
# If mode is in TF-IDF just use the code below.
'''
import os
import joblib
from fastapi import FastAPI, UploadFile
from sklearn.metrics.pairwise import cosine_similarity
from utils.pdf_utils import extract_text_from_pdf

app = FastAPI(title="AI Resume Screener - TF-IDF Edition")

vectorizer = joblib.load("model/vectorizer.joblib")

os.makedirs("temp", exist_ok=True)

@app.post("/match-resumes")
async def match_resumes(job_description: UploadFile, resumes: list[UploadFile]):
  
    job_desc_path = f"temp/{job_description.filename}"
    with open(job_desc_path, "wb") as f:
        f.write(await job_description.read())
    job_desc_text = extract_text_from_pdf(job_desc_path)
   
    resume_texts, resume_names = [], []
    for resume in resumes:
        resume_path = f"temp/{resume.filename}"
        with open(resume_path, "wb") as f:
            f.write(await resume.read())
        resume_texts.append(extract_text_from_pdf(resume_path))
        resume_names.append(resume.filename)
   
    documents = [job_desc_text] + resume_texts
    tfidf_matrix = vectorizer.transform(documents)

    similarity_scores = cosine_similarity(tfidf_matrix[0], tfidf_matrix[1:]).flatten()
   
    results = sorted(
        zip(resume_names, similarity_scores * 100),
        key=lambda x: x[1],
        reverse=True
    )

    return {"results": [{"name": r, "score": round(float(s), 2)} for r, s in results]}
'''