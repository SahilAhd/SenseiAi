# 🎓 SenseiPrep AI

SenseiPrep AI is an AI-powered career preparation platform that helps students and job seekers improve their interview skills and optimize their resumes using Large Language Models (LLMs).

## 🚀 Features

### 📄 Resume Analyzer
- Upload your resume in PDF format.
- AI analyzes your resume and provides:
  - Strengths
  - Weaknesses
  - Improvement suggestions
  - ATS optimization tips

### 🎤 AI HR Interview
- Simulates a realistic HR interview.
- AI asks interview questions one by one.
- Candidate answers each question.
- AI evaluates responses and provides:
  - Communication score
  - Confidence score
  - Technical understanding
  - Leadership score
  - Personalized feedback

### 📊 Performance Dashboard
- Displays interview performance.
- Shows evaluation reports and scores.
- Helps users identify areas for improvement.

---

## 🛠️ Tech Stack

- **Python**
- **Streamlit**
- **Agno AI Framework**
- **Groq API (Llama 3.3)**
- **PyPDF**
- **LLMs**

---

## 📂 Project Structure

```
SenseiPrepAI/
│
├── agents/
├── pages/
├── prompts/
├── utils/
├── app.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/SenseiPrepAI.git
```

Move into the project folder:

```bash
cd SenseiPrepAI
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your API keys:

```env
GROQ_API_KEY=your_groq_api_key
```

Run the application:

```bash
streamlit run app.py
```

Built as an AI-powered interview preparation platform to help students and job seekers practice HR interviews and improve their resumes.
