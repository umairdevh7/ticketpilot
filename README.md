# TicketPilot: Week 1, Tool Calling

## What is a tool call?
Tool calling means that instead of only replying with text, the AI model can ask to use a function. The model reads the user's question and chooses the function, my Python code runs it, and the model uses the result to answer.

## Setup
1. Create a virtual environment: `python -m venv .venv`
2. Activate it:
   - Windows (Git Bash): `source .venv/Scripts/activate`
   - Windows (PowerShell): `.venv\Scripts\Activate.ps1`
   - Mac/Linux: `source .venv/bin/activate`
3. Install: `pip install groq python-dotenv`
4. Create a `.env` file containing `GROQ_API_KEY=your_key`

Use a stable Python version, not an alpha.

## Run
`python app.py`

