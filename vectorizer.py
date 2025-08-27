# Essential for TF-IDF vectorization
# not used in the current System but can easily be integrated in the current system.

''' 
from sklearn.feature_extraction.text import TfidfVectorizer
import joblib
import os

os.makedirs("model", exist_ok=True)

sample_docs = [
    "Software engineer with Python and FastAPI experience",
    "Data scientist with ML and AI background",
    "Frontend developer skilled in React and JavaScript"
]

vectorizer = TfidfVectorizer(stop_words="english")
vectorizer.fit(sample_docs)

joblib.dump(vectorizer, "model/vectorizer.joblib")
print("Vectorizer trained and saved to model/vectorizer.joblib")

'''
