# Atzmos-BE

Backend service for sentiment analysis of Indonesian text using **FastAPI**.  
This API predicts sentiment into three classes: **positive**, **neutral**, and **negative**.

## 📦 Installation

1. Clone the repository

   ```bash
   git clone https://github.com/Rizatzmi/Atzmos-BE.git
   cd Atzmos-BE
   ```

2. Create a virtual environment

   ```bash
   python -m venv venv
   source venv/bin/activate   # On Linux/Mac
   venv\Scripts\activate      # On Windows
   ```

3. Install dependencies

   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root

---

## ▶️ Running the App

Run locally with uvicorn:

```bash
uvicorn predict:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

Swagger UI for testing:

```
http://127.0.0.1:8000/docs
```

---

## 📡 Example Request

**Endpoint:** `POST /predict`  
**Body:**

```json
{
  "text": "saya senang sekali"
}
```

**Response:**

```json
{
  "sentiment": "positive"
}
```

---

## 📂 Project Structure

```
Atzmos-BE/
│── model/
│   ├── Atzmos.h5
│   └── tokenizer.pkl
│── predict.py
│── requirements.txt
│── Procfile
```

---

## 🚀 Result

https://atzmos-backend.up.railway.app/
