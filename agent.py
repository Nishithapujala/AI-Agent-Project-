import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from tools import search_web, read_csv, write_and_run_code, send_email

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Tool definitions for OpenAI
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_web",
            "description": "Search the web for current information",
            "parameters": {
                "type": "object",
                "properties": {"query": {"type": "string", "description": "Search query"}},
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_csv",
            "description": "Read and analyze a CSV file",
            "parameters": {
                "type": "object",
                "properties": {"filepath": {"type": "string", "description": "Path to the CSV file"}},
                "required": ["filepath"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "write_and_run_code",
            "description": "Write Python code to a file and execute it",
            "parameters": {
                "type": "object",
                "properties": {"code": {"type": "string", "description": "Python code to execute"}},
                "required": ["code"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "send_email",
            "description": "Send an email with subject and body",
            "parameters": {
                "type": "object",
                "properties": {
                    "subject": {"type": "string"},
                    "body": {"type": "string"},
                },
                "required": ["subject", "body"],
            },
        },
    },
]

TOOL_MAP = {
    "search_web": lambda args: search_web.invoke(args),
    "read_csv": lambda args: read_csv.invoke(args),
    "write_and_run_code": lambda args: write_and_run_code.invoke(args),
    "send_email": lambda args: send_email.invoke(args),
}

SYSTEM_PROMPT = """You are a data analyst AI agent with access to tools:
- search_web: search the internet
- read_csv: read and analyze CSV files
- write_and_run_code: write and execute Python code
- send_email: send email summaries

Break tasks into steps, use the right tools in sequence, and synthesize findings."""


def run_agent(goal: str) -> str:
    print(f"\n{'='*60}")
    print(f"GOAL: {goal}")
    print(f"{'='*60}\n")

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": goal},
    ]

    for step in range(10):
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
        )

        message = response.choices[0].message
        messages.append(message)

        if not message.tool_calls:
            print(f"\nFINAL ANSWER:\n{message.content}")
            return message.content

        for tool_call in message.tool_calls:
            name = tool_call.function.name
            args = json.loads(tool_call.function.arguments)
            print(f"\n>> Calling tool: {name}")
            print(f"   Args: {args}")

            result = TOOL_MAP[name](args)
            print(f"   Result: {str(result)[:200]}...")

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result),
            })

    return "Max steps reached."


if __name__ == "__main__":
    goal = (
        "Analyze the CSV file at 'superstore.csv'. "
        "Find the top 3 products by sales, top region by profit, and the worst performing category. "
        "Write Python code to compute and print a detailed summary report. "
        "Then send me an email with all the key business insights."
    )
    run_agent(goal)
