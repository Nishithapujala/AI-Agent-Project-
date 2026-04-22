# AI Agent with Tool Use

An autonomous AI agent that can search the web, analyze CSVs, write code, and send emails.

## Setup

### 1. Install Python dependencies
```bash
cd ai-agent-project
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Get your API keys

| Key | Where to get it |
|-----|----------------|
| `OPENAI_API_KEY` | https://platform.openai.com/api-keys |
| `SERPER_API_KEY` | https://serper.dev (free 2,500 searches) |
| `GMAIL_APP_PASSWORD` | Google Account → Security → App Passwords |

### 3. Create your .env file
```bash
cp .env.example .env
# Fill in your keys in .env
```

### 4. Run the agent
```bash
python agent.py
```

## Project Structure
```
ai-agent-project/
├── agent.py          # Main agent + LangChain setup
├── tools.py          # All 4 tools (web, CSV, code, email)
├── sample_data.csv   # Sample sales dataset
├── requirements.txt  # Python dependencies
└── .env              # Your API keys (never commit this!)
```

## Customizing the Goal
Edit the `goal` variable at the bottom of `agent.py`:
```python
goal = "Your custom goal here"
```
