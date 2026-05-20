# AI Bug Report Analyzer

An AI-powered multi-agent bug diagnosis system built using entity["software","CrewAI","multi-agent AI framework"] and entity["software","Streamlit","Python web application framework"].

The application allows users to upload log files or stack traces and automatically generates:

* Error classification
* Root cause analysis
* Suggested fixes
* Prevention recommendations

The generated analysis is displayed in the Streamlit UI and stored as a Markdown report.

---

# Features

## Multi-Agent AI Workflow

The project uses specialized AI agents:

### 1. Error Classifier

* Identifies error category
* Detects likely root cause
* Estimates severity
* Determines affected component

### 2. Fix Suggester

* Suggests 2–3 practical fixes
* Provides code snippets
* Explains why fixes work

### 3. Prevention Advisor

* Recommends testing strategies
* Suggests CI/CD improvements
* Advises on logging and tooling

---

# Streamlit Interface

The web interface supports:

* Uploading `.log`, `.txt`, or `.md` files
* Viewing uploaded logs
* Running AI-powered analysis
* Viewing analysis directly in browser
* Downloading generated Markdown report

---

# Project Structure

```text
bug_report_analyzer/
│
├── analysis_report/
│   └── bug_analysis.md
│
├── uploaded_logs/
│   └── uploaded_log_file.log
│
├── src/
│   └── bug_report_analyzer/
│       ├── config/
│       │   ├── agents.yaml
│       │   └── tasks.yaml
│       │
│       ├── tools/
│       │   ├── __init__.py
│       │   └── custom_tool.py
│       │
│       ├── crew.py
│       ├── main.py
│       ├── streamlit_app.py
│       └── __init__.py
│
├── .env
├── pyproject.toml
└── README.md
```

---

# Tech Stack

| Component             | Technology |
| --------------------- | ---------- |
| Multi-Agent Framework | CrewAI     |
| Frontend UI           | Streamlit  |
| LLM Provider          | OpenAI     |
| Language              | Python     |
| Configuration         | YAML       |
| Report Format         | Markdown   |

---

# Installation

## 1. Clone Repository

```bash
git clone <your-repo-url>
cd bug_report_analyzer
```

---

## 2. Create Virtual Environment

### Linux/macOS

```bash
python3.12 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -U pip setuptools wheel
pip install crewai streamlit python-dotenv
```

---

# Environment Variables

Create a `.env` file in the project root.

```env
OPENAI_API_KEY=your_openai_api_key
```

---

# Running the Application

## Start Streamlit App

From project root:

```bash
streamlit run src/bug_report_analyzer/streamlit_app.py
```

Open browser:

```text
http://localhost:8501
```

---

# Workflow

```text
Upload Log File
        ↓
Stored in uploaded_logs/
        ↓
CrewAI Multi-Agent Analysis
        ↓
Analysis Displayed in Streamlit
        ↓
Markdown Report Saved in analysis_report/
```

---

# Example Supported Logs

## Java

```text
java.lang.NullPointerException
```

## Python

```text
Traceback (most recent call last)
```

## Selenium

```text
NoSuchElementException
```

## Kubernetes

```text
CrashLoopBackOff
```

---

# Custom Tool — StackTraceParser

The project includes a custom parsing tool that extracts:

* Exception type
* File name
* Method name
* Line number

Example:

```json
{
  "exception_type": "NullPointerException",
  "file": "AuthService.java",
  "line": 42,
  "method": "login"
}
```

---

# Example Output

Generated file:

```text
analysis_report/bug_analysis.md
```

Example content:

```markdown
# Bug Analysis Report

## Error Classification
- Runtime Error
- NullPointerException
- Severity: High

## Suggested Fixes
- Add null checks
- Use defensive programming

## Prevention Advice
- Add unit tests
- Improve CI validation
```

---

# Future Improvements

## Planned Enhancements

* Multi-file upload support
* Historical bug memory
* Vector database integration
* GitHub Actions integration
* CI/CD failure analysis
* Kubernetes log analysis
* AI flaky test detection
* PDF report generation
* Dashboard analytics

---

# Recommended Use Cases

This project is useful for:

* QA Automation Engineers
* SRE Engineers
* Platform Engineers
* Backend Developers
* DevOps Engineers
* Incident Response Teams

---

# Learning Outcomes

This project demonstrates:

* Multi-agent orchestration
* AI-assisted debugging
* CrewAI workflows
* Streamlit integration
* Tool-augmented AI systems
* File handling in Python
* Markdown report generation
* LLM-powered root cause analysis

---

# Troubleshooting

## ModuleNotFoundError

Run Streamlit from project root:

```bash
streamlit run src/bug_report_analyzer/streamlit_app.py
```

---

## CrewAI Installation Issues

Recommended Python version:

```text
Python 3.11 or 3.12
```

Avoid Python 3.14 for AI tooling compatibility.

---

# License

MIT License

---

# Author

GAUTHAM KRISHNA M V

* QA Automation Engineer
* Interested in AI systems, distributed systems, infrastructure automation, and reliability engineering
* GitHub: urlgithub.com/gauthamkrishnamv[https://github.com/gauthamkrishnamv](https://github.com/gauthamkrishnamv)
