# Lead Enrichment Automation (Make.com + FastAPI + OpenAI)

🚀 AI-powered lead enrichment and scoring system using automation workflows.

---

## 🔄 Workflow

1. Lead data received via webhook (Make.com)
2. Sent to FastAPI backend
3. OpenAI API analyzes lead quality
4. Returns structured output
5. Workflow assigns or stores lead

---

## 🛠 Tech Stack

* FastAPI
* OpenAI API
* Make.com
* Python
* REST APIs

---

## 📌 Sample Input

```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "company": "Tech Corp"
}
```

---

## 📌 Sample Output

```json
{
  "lead": {...},
  "analysis": "High value lead because..."
}
```

---

## 💡 Features

* Automated lead scoring
* AI-based decision making
* Workflow automation integration
* Real-time processing

---

## 🧠 Use Case

Helps sales teams prioritize high-quality leads automatically.

---

## 🔗 Note

Can be integrated with CRM systems and deployed on cloud platforms.
