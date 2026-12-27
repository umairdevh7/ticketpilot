# TicketPilot: Week 1, Tool Calling

## What is a tool call?
Tool calling means that instead of only replying with text, the AI model can ask to use a function. The model reads the user's question and chooses the function, my Python code runs it, and the model uses the result to answer.

## How it works
1. The user asks about an order.
2. The script sends the question and the tool schema to the model.
3. The model replies with a tool call: the function name and order ID.
4. My Python code runs `lookup_order_status` on sample data.
5. The result is sent back to the model as a `tool` message.
6. The model writes the final answer. Unknown IDs are reported as not found.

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

