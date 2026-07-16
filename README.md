# 🚀 LearnFlow Support AI

An AI-powered customer support assistant built using **FastAPI**, **React**, **Retrieval-Augmented Generation (RAG)**, and an **LLM**. The assistant answers customer questions using a knowledge base, avoids hallucinations, and escalates sensitive requests to a human support agent.

---

## ✨ Features

- 🤖 AI-powered customer support assistant
- 📚 Knowledge base with 20 FAQs
- 🔍 TF-IDF retrieval (RAG)
- 💬 Natural conversational responses
- ❌ Honest fallback when information is unavailable
- 🚨 Automatic escalation for:
  - Refund requests
  - Billing disputes
  - Account deletion
  - Security concerns
  - Abusive customers
- 📝 AI-generated escalation summary
- ⚛️ React frontend
- ⚡ FastAPI backend

---

# 🛠 Tech Stack

### Frontend
- React
- Axios
- CSS

### Backend
- FastAPI
- Python
- Scikit-learn
- TF-IDF Vectorizer

### AI
- OpenRouter LLM
- Retrieval-Augmented Generation (RAG)

---

# 📂 Project Structure

```
support-copilot
│
├── backend
│   ├── app
│   ├── knowledge_base
│   ├── tests
│   └── requirements.txt
│
├── frontend
│
├── docs
│
├── README.md
├── AI_LOG.md
├── Dockerfile
├── .env.example
└── .gitignore
```

---

# 🚀 Setup

## Backend

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

Backend runs on

```
http://127.0.0.1:8000
```

Swagger

```
http://127.0.0.1:8000/docs
```

---

## Frontend

```bash
cd frontend

npm install

npm run dev
```

Frontend runs on

```
http://localhost:5173
```

(or another available Vite port)

---

# 🧠 Architecture

```
React
      │
      ▼
FastAPI API
      │
      ▼
Escalation Check
      │
      ▼
Knowledge Base Search (TF-IDF)
      │
      ▼
LLM Response Generation
      │
      ▼
Return Response
```

---

# 📖 Example Conversations

## Successful Answer

**User**

```
Can I download videos?
```

**Assistant**

```
Premium subscribers can download course videos using the LearnFlow mobile application.
```

---

## Unknown Question

**User**

```
Who won the IPL?
```

**Assistant**

```
I couldn't find that information in our knowledge base.
```

---

## Escalation

**User**

```
I want a refund.
```

**Assistant**

```
Your request has been escalated to a human support agent.
```

Summary

```
Customer requested a refund.
Escalation category: refund.
```

---

# 🧩 Assumptions

- The knowledge base is the single source of truth.
- The assistant must not invent information.
- Sensitive requests should always be escalated.
- Responses should remain concise and user-friendly.

---

# ⚖️ Product Decision

I chose a Retrieval-Augmented Generation (RAG) architecture instead of allowing the LLM to answer directly.

This ensures that every answer is grounded in the knowledge base, significantly reducing hallucinations while still allowing the LLM to generate natural, conversational responses.

---

# 🔒 Reliability

### Possible Failure

The retrieval step may fail to find relevant FAQ entries for poorly phrased questions.

### Detection

Monitor fallback response frequency and user feedback.

### Improvement

- Semantic embeddings
- Hybrid retrieval
- Larger knowledge base
- Conversation memory

---

# 🤖 AI Tools Used

- ChatGPT
- OpenRouter LLM

AI was used for brainstorming, refactoring, UI improvements, and documentation. Final implementation and testing were manually verified.

---

# 📄 License

This project was created as part of the **Monsoon Fish Design & AI Product Engineer Internship Assignment**.