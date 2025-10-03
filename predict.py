from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pydantic import BaseModel
import pickle, re, string, os
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
from dotenv import load_dotenv

# --- Load environment variables ---
load_dotenv()

MODEL_PATH = os.getenv("MODEL_PATH")
TOKENIZER_PATH = os.getenv("TOKENIZER_PATH")
max_len = os.getenv("MAX_LEN")
if max_len is None:
    raise ValueError("MAX_LEN is not set in environment variables.")
MAX_LEN = int(max_len)
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS").split(",")

# --- Load Model & Tokenizer ---
model = load_model(MODEL_PATH)
with open(TOKENIZER_PATH, "rb") as f:
    tokenizer = pickle.load(f)

label_map = {0: "negatif", 1: "netral", 2: "positif"}

class TextInput(BaseModel):
    text: str

# --- Preprocessing ---
def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'<.*?>', '', text)
    text = re.sub('[%s]' % re.escape(string.punctuation), '', text)
    text = re.sub(r'\n', ' ', text)
    text = re.sub(r'\w*\d\w*', '', text)
    return text.strip()

def predict_sentiment(text: str) -> str:
    text = clean_text(text)
    seq = tokenizer.texts_to_sequences([text])
    padded = pad_sequences(seq, maxlen=MAX_LEN, padding="post", truncating="post")
    pred = model.predict(padded)
    idx = np.argmax(pred, axis=1)[0]
    return label_map[idx]

# --- FastAPI App ---
app = FastAPI()

# --- CORS ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/predict")
def predict(data: TextInput):
    hasil = predict_sentiment(data.text)
    return {"sentiment": hasil}
