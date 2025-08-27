# This is the Bert version of the model
# This will be the core model for the project
# It is highly accurate and effective
# especially for my project because i am not comparing one resume with other this make it easy
import os
from fastapi import FastAPI, UploadFile
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from utils.pdf_utils import extract_text_from_pdf

app = FastAPI(title="AI Resume Screener")


model = SentenceTransformer('all-MiniLM-L6-v2') # Bert Model


os.makedirs("temp", exist_ok=True)

@app.post("/match-resumes")
async def match_resumes(job_description: UploadFile, resumes: list[UploadFile]):
    job_desc_path = f"temp/{job_description.filename}"
    with open(job_desc_path, "wb") as f:
        f.write(await job_description.read()) # await helps the Input Output smoother It is not necessary.
    job_desc_text = extract_text_from_pdf(job_desc_path)


    
    resume_texts = []
    resume_names = [] 
    for resume in resumes:
        resume_path = f"temp/{resume.filename}"
        with open(resume_path, "wb") as f:
            f.write(await resume.read())
        resume_texts.append(extract_text_from_pdf(resume_path))
        resume_names.append(resume.filename)

    
    documents = [job_desc_text] + resume_texts
    embeddings = model.encode(documents, convert_to_tensor=False) # Embedding

   
    similarity_scores = cosine_similarity([embeddings[0]], embeddings[1:]).flatten() # Comparison of job description and resume

   
    results = sorted(
        zip(resume_names, similarity_scores * 100),
        key=lambda x: x[1],                            # Ranker
        reverse=True
    )

    os.remove(job_desc_path)
    for path in resume_path: # Remove Temp files
        os.remove(path)

    return {"results": [{"name": r, "score": round(float(s), 2)} for r, s in results]}