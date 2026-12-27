from dotenv import load_dotenv
from groq import Groq
import json
ORDERS={
     "A123": {"status": "Shipped", "item": "Headphones"},
    "A124": {"status": "Processing", "item": "Keyboard"},
    "A125":{"status":"Shipped","item":"mouse"}
}

def lookup_order_status(order_id:str) ->dict:
    order = ORDERS.get(order_id.upper())
    if order is None:
        return{"order_id":order_id,"status":"Not Found"}
    return{"order_id":order_id,"status":order["status"],"item":order["item"]}


load_dotenv()
client = Groq()

tools = [{
    "type": "function",
    "function": {
        "name": "lookup_order_status",
        "description": "Look up the current shipping status of an order by its ID",
        "parameters": {
            "type": "object",
            "properties": {
                "order_id": {"type": "string", "description": "Order ID, e.g. A123"}
            },
            "required": ["order_id"],
        },
    },
}]
messages = [
    {"role": "system", "content": "You are a support assistant. State only facts returned by tools. Do not offer information or actions you have no tool for."},
    {"role": "user", "content": "What's the status of order A123?"},
]
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=messages,
    tools=tools,
)
print(response.choices[0].message.tool_calls)

message = response.choices[0].message

if message.tool_calls:
    messages.append(message)          

    for tool_call in message.tool_calls:
        name = tool_call.function.name
        args = json.loads(tool_call.function.arguments)   

        if name == "lookup_order_status":                 
            result = lookup_order_status(args["order_id"])
        else:
            result = {"error": "unknown tool"}
        print("Tool result:", result)

        messages.append({                                 
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": json.dumps(result),               
        })

    final = client.chat.completions.create(               
        model="openai/gpt-oss-20b",
        messages=messages,
        tools=tools,
    )
    print("Final answer:", final.choices[0].message.content)
else:
    print(message.content)           