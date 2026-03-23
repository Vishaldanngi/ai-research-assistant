# 🧠 AI Research Assistant (Multi-Agent System)

AI Research Assistant is a **rule-based multi-agent system** that simulates how an AI research team works.
It performs research, generates arguments, conducts debates, verifies facts, and produces a structured report — **without using any AI/LLM models**.

---

## 🛠️ Prerequisites

Before you begin, ensure you have the following installed:

* **Python 3.10+**
* **pip (Python package manager)**
* Internet connection (for Wikipedia & Web search)

---

## 📂 Project Structure

```
ai-research-assistant/
│
├── agents/
│   ├── planner.py
│   ├── researcher.py
│   ├── argument_generator.py
│   ├── debate_engine.py
│   ├── fact_checker.py
│   ├── critic.py
│   └── synthesizer.py
│
├── tools/
│   ├── wikipedia_tool.py
│   └── web_search.py
│
├── utils/
│   └── memory.py
│
├── state/
│   └── research_state.py
│
├── data/
│   └── research_memory.json
│
├── main.py
└── requirements.txt
```

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/vishaldanngi/ai-research-assistant.git
cd ai-research-assistant
```

---

### 2. Create Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

```bash
python main.py
```

---

## 🧪 Example Usage

```bash
Enter research question: artificial intelligence
```

---

## 📊 Example Output

```
=============================
RESEARCH REPORT
=============================

QUERY:
artificial intelligence

RESEARCH NOTES:
Wikipedia: Artificial intelligence is...
Web Search: AI applications (https://...)

DEBATE ROUNDS:
ROUND 1
Pro Agent: AI improves efficiency
Con Agent: AI may cause job loss

FACT CHECKS:
- AI improves efficiency (Unverified)

CRITIQUE:
Debate is balanced and informative

DEBATE SCORE:
9/10

CONCLUSION:
Further research is recommended...
```

---

## 🤖 System Architecture

```
User Query
     │
     ▼
Planner Agent
     │
     ▼
Research Agent ──► Wikipedia + Web Tools
     │
     ▼
Argument Generator
     │
     ▼
Debate Engine (Multi-Round)
     │
     ▼
Fact Checker
     │
     ▼
Critic Agent (Scoring)
     │
     ▼
Final Synthesizer
```

---

## 🧩 Features

* 🔎 Wikipedia + Web Search integration
* 🧠 Multi-agent architecture
* ⚖️ Pro vs Con argument generation
* 🗣 Multi-round debate simulation
* ✔️ Fact-checking system
* 🧐 Critic agent with scoring (0–10)
* 💾 Research memory (JSON database)
* 📊 Structured report generation

---

## 💾 Research Memory

All research queries and reports are stored in:

```
data/research_memory.json
```

---

## 🛠️ Technologies Used

* Python
* Requests (API calls)
* BeautifulSoup (Web scraping)
* JSON (data storage)

---

## 🧪 Verification

After running:

* Program runs via terminal (`python main.py`)
* Research results appear from Wikipedia & Web
* Debate rounds and report are generated
* Data is saved in memory file



---

## 🎯 Learning Outcomes

This project demonstrates:

* Multi-agent system design
* State management
* Tool integration
* Web scraping & APIs
* Modular architecture

---

## 👨‍💻 Author

**Vishal Dangi**

