TicketPilot: Support Ticket Triage Agent
Week 1: Tool Calling
What is a tool call?

Tool calling means that instead of only replying with text, the AI model can ask to use a function. The model reads the user's question and chooses the function, my Python code runs it, and the model uses the result to answer.

How it works
The user asks about an order.
The script sends the question and the tool schema to the model.
The model replies with a tool call: the function name and order ID.
My Python code runs lookup_order_status on sample data.
The result is sent back to the model as a tool message.
The model writes the final answer. Unknown IDs are reported as not found.

Week 2: Multi-Tool Triage Agent

The agent reads each ticket in tickets.json, chooses tools, then gives a category and a draft reply.

Tools
classify_ticket_category: keyword rules for billing, shipping, bug or other
lookup_order_status: order status from sample data
check_refund_eligibility: refunds allowed within 30 days of delivery
escalate_to_human: passes a ticket to the support team
Tool-calling loop

The model is called repeatedly. Each requested tool runs and its result goes back to the model, until it replies without a tool call. A safety cap of 5 rounds stops endless loops and logs a warning.

Fixes after review
A refund ticket was labelled "other". A prompt change fixed it to "billing".
The agent promised actions it couldn't do. A keyword-based rule in main() now escalates these (7 of 12 tickets in my test run). New wording could slip past it.
Known limit: replies can still guess details such as delivery time.
Setup
Create a virtual environment: python -m venv .venv
Activate it:
Windows (Git Bash): source .venv/Scripts/activate
Windows (PowerShell): .venv\Scripts\Activate.ps1
Mac/Linux: source .venv/bin/activate
Install: pip install groq openai python-dotenv
Create a .env file containing GROQ_API_KEY=your_key

Use a stable Python version, not an alpha.

Run
Week 1: python app.py
Week 2: python agent.py
Safety cap test (no API requests): python test_cap.py