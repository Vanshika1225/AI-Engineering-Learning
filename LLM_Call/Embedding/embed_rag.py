import os
from pathlib import Path
from dotenv import load_dotenv

# from groq import Groq

# from numpy
import numpy as np
from sentence_transformers import SentenceTransformer


def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


model = SentenceTransformer("all-MiniLM-L6-v2")  # 384

text = "ML is fun."

embedding = model.encode(text)

t1 = "There are 24 paid leaves"
t2 = "i have 24 vacations off"

e1 = model.encode(t1)
e2 = model.encode(t2)
print(cosine_similarity(e1, e2))
