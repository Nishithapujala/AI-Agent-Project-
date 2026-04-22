# Autonomous AI Agent with Tool Use

A GPT-4o powered autonomous agent that plans and executes multi-step tasks using real-world tools — no human input required between steps.

---

## What It Does

Given a high-level goal, the agent breaks it into steps, picks the right tools, and executes them in sequence:

```
Goal → Plan → Execute Tools → Deliver Results
```

**Example goal:**
> *"Analyze this sales dataset, find the top-performing product and region, and email me a summary report."*

**What the agent does autonomously:**
1. Reads and analyzes the CSV file
2. Writes and executes Python code to compute insights
3. Composes a professional summary
4. Sends an email with the findings

---

## Tools Available to the Agent

| Tool | Description |
|------|-------------|
| `search_web` | Searches the internet via Serper API |
| `read_csv` | Loads and analyzes any CSV dataset |
| `write_and_run_code` | Writes Python code and executes it |
| `send_email` | Sends results via Gmail SMTP |

---

## Architecture

```
User Goal (natural language)
        │
        ▼
   GPT-4o (Brain)
        │
        ├──► search_web       → Serper API
        ├──► read_csv         → pandas
        ├──► write_and_run_code → Python subprocess
        └──► send_email       → Gmail SMTP
        │
        ▼
   Final Answer + Email Sent
```

The agent loop runs up to 10 iterations, calling tools as needed until the goal is complete.

---

## Sample Output

```
============================================================
GOAL: Analyze sample_data.csv. Find top product and region.
Write a summary report. Email the findings.
============================================================

>> Calling tool: read_csv
   Result: Shape: 14 rows x 6 columns | Top columns: Date, Product, Region, Revenue...

>> Calling tool: write_and_run_code
   Result: Summary Report:
           Top-selling product: Laptop — $80,000.00 total revenue
           Top-selling region:  South  — $57,499.52 total revenue

>> Calling tool: send_email
   Result: Email sent successfully to nishithapujala2@gmail.com!

FINAL ANSWER:
Laptop is the top product ($80,000). South is the top region ($57,499).
Full report emailed successfully.
```

---

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/Nishithapujala/AI-Agent-Project-.git
cd AI-Agent-Project-
```

### 2. Create a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Get API keys

| Key | Where to get it | Cost |
|-----|----------------|------|
| `OPENAI_API_KEY` | [platform.openai.com/api-keys](https://platform.openai.com/api-keys) | ~$0.01/run |
| `SERPER_API_KEY` | [serper.dev](https://serper.dev) | Free (2,500 searches) |
| `GMAIL_APP_PASSWORD` | Google Account → Security → App Passwords | Free |

### 4. Configure environment
```bash
cp .env.example .env
# Fill in your keys in .env
```

### 5. Run the agent
```bash
python agent.py
```

---

## Customize the Goal

Edit the `goal` variable at the bottom of `agent.py`:

```python
goal = "Search the web for the latest AI news and email me a summary"
```

```python
goal = "Analyze sample_data.csv, find monthly trends, and email a detailed report"
```

---

## Tech Stack

- **Python 3.11+**
- **OpenAI API** (GPT-4o) — reasoning and tool selection
- **Pandas** — data analysis
- **Gmail SMTP** — email delivery
- **Serper API** — web search

---

## Project Structure

```
ai-agent-project/
├── agent.py          # Agent loop + OpenAI tool calling
├── tools.py          # 4 tools: web, CSV, code, email
├── sample_data.csv   # Sample sales dataset
├── requirements.txt  # Dependencies
└── .env.example      # Environment variable template
```

---

## Author

**Nishitha Pujala** — AI/ML Researcher  
[LinkedIn](https://linkedin.com/in/nishithapujala) · [GitHub](https://github.com/Nishithapujala) · [Portfolio](https://nishithapujala.github.io)
