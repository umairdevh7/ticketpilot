# TicketPilot: Week 1, Tool Calling

## What is a tool call?
Tool calling means that instead of only replying with text, the AI model can ask to use a function. The model reads the user's question and chooses the function, my Python code runs it, and the model uses the result to answer.

## Setup
1. Install: `pip install groq python-dotenv`
2. Create a `.env` file containing `GROQ_API_KEY=your_key`

## Run
`python app.py`