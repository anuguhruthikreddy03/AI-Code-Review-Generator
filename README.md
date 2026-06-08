# AI Code Review Generator 🚀

An AI-powered Code Review Application built using **Python, Streamlit, LangChain, Gemini API, and Langfuse**. The application analyzes source code and provides intelligent feedback on code quality, bugs, security issues, and improvement suggestions.

---

## 📌 Project Overview

Code reviews are an essential part of software development, but manual reviews can be time-consuming. This project automates the code review process using Google's Gemini LLM.

Users can paste code, select the programming language, and receive an AI-generated review containing:

- Code quality assessment
- Bug detection
- Security analysis
- Performance suggestions
- Best practice recommendations
- Overall review summary

The project also integrates **Langfuse** for monitoring, tracing, and evaluating LLM interactions.

---

## ✨ Features

### AI Code Review
- Detects syntax issues
- Finds logical errors
- Identifies security vulnerabilities
- Suggests performance improvements
- Recommends coding best practices

### Multi-Language Support
Supports reviewing code written in:
- Python
- Java
- JavaScript
- C
- C++
- HTML
- CSS

### Structured Output
The review includes:
- Identified Issues
- Improvement Suggestions
- Code Quality Rating
- Review Summary

### Langfuse Integration
- LLM Observability
- Prompt Tracking
- Trace Monitoring
- Evaluation Support
- User Feedback Collection

### Interactive UI
Built with Streamlit and Ace Editor for:
- Syntax highlighting
- Multiple language support
- Easy code editing

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Backend |
| Streamlit | Web Interface |
| LangChain | LLM Orchestration |
| Gemini API | AI Model |
| Pydantic | Structured Output |
| Langfuse | Monitoring & Evaluation |
| dotenv | Environment Variables |

---

## 📂 Project Structure

```text
AI-Code-Review-Generator/
│
├── main.py
├── model.py
├── parser.py
├── prompt.py
├── evaluation.py
├── judge.py
├── langfuse_config.py
├── test_langfuse.py
├── requirements.txt
├── .env
└── README.md
```

### File Description

| File | Description |
|--------|-------------|
| main.py | Streamlit application and UI |
| model.py | Loads Gemini model |
| prompt.py | Contains AI review prompt |
| parser.py | Defines structured output schema |
| evaluation.py | Evaluation workflow |
| judge.py | AI-based review scoring |
| langfuse_config.py | Langfuse setup |
| test_langfuse.py | Langfuse testing script |

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/anuguhruthikreddy03/AI-Code-Review-Generator.git

```

### 2. Create Virtual Environment

#### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

#### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root directory.

```env
GOOGLE_API_KEY=your_google_api_key

LANGFUSE_PUBLIC_KEY=your_langfuse_public_key

LANGFUSE_SECRET_KEY=your_langfuse_secret_key

LANGFUSE_HOST=https://cloud.langfuse.com
```

---

## 🤖 Gemini API Setup

1. Go to Google AI Studio.
2. Generate an API key.
3. Add the API key to the `.env` file.

Example:

```env
GOOGLE_API_KEY=AIzaxxxxxxxxxxxxxxxxxxxx
```

---

## 📊 Langfuse Setup

1. Create a Langfuse account.
2. Create a project.
3. Generate Public and Secret Keys.
4. Add them to the `.env` file.

```env
LANGFUSE_PUBLIC_KEY=pk-lf-xxxx

LANGFUSE_SECRET_KEY=sk-lf-xxxx
```

---

## ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run main.py
```

The application will run at:

```text
http://localhost:8501
```

---

## 🧪 Evaluation

Run evaluation workflow:

```bash
python evaluation.py
```

This will:
- Generate reviews
- Score outputs
- Store evaluation traces in Langfuse

---

## 🔍 Test Langfuse Connection

```bash
python test_langfuse.py
```

Expected Output:

```text
Langfuse Connected Successfully
```

---

## 📋 Example

### Input Code

```python
def f(x):
    y = 3.14
    return y * x * x
```

### AI Review Output

```json
{
  "identified_issues": [
    "Function name is not descriptive"
  ],
  "improvement_suggestions": [
    "Rename function to calculate_area"
  ],
  "code_quality_level": "Good",
  "review_summary": "Code is functional but readability can be improved."
}
```

---

## 🔄 Application Workflow

```text
User Input Code
        │
        ▼
Streamlit Interface
        │
        ▼
LangChain Prompt
        │
        ▼
Gemini LLM
        │
        ▼
Structured Review
        │
        ▼
Langfuse Tracking
        │
        ▼
Review Results
```

---

## 🔒 Security

- User code is never executed.
- Source code is analyzed as plain text.
- API keys are stored securely using environment variables.
- Structured output reduces malformed responses.

---

## 🚀 Future Improvements

- GitHub Pull Request Reviews
- Repository-Level Analysis
- Multi-File Code Review
- PDF Export Reports
- CI/CD Integration
- Team Collaboration Features
- Advanced Security Scanning

---

## 🎯 Learning Outcomes

Through this project, you can learn:

- Generative AI Applications
- Prompt Engineering
- LangChain
- Gemini API Integration
- Structured LLM Outputs
- Langfuse Observability
- Streamlit Application Development

---

## 👨‍💻 Author

**Hruthik Anugu**

AI/ML Engineer | Generative AI Developer

Skills:
- Python
- Machine Learning
- Generative AI
- LangChain
- LangGraph
- RAG
- Prompt Engineering
- LLM Applications

---

## ⭐ Support

If you found this project useful, please give it a ⭐ on GitHub.

Contributions, suggestions, and feedback are always welcome.

---

## 📄 License

This project is licensed under the MIT License.
