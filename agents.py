import os
import json
from groq import Groq
from dotenv import load_dotenv
from tools import calculate,weather

load_dotenv()
client = Groq(api_key=os.getenv("tool_api"))

weather_tool = [{
    "type": "function",
    "function": {
        "name": "weather",
        "description": "Get weather information for a city",
        "parameters": {
            "type": "object",
            "properties": {
                "keyword": {
                    "type": "string",
                    "description": "City name like jaipur, Delhi"
                }
                
            },
            "required": ["keyword"]
        }
    }
}]



calci_tool = [{
    "type": "function",
    "function": {
        "name": "calculate",
        "description": "Evaluates a maths expression and returns result",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "Math expression like '2+1' or '5*2/3' "
                }
            },
            "required": ["expression"]
        }
    }
}]

print("========Calculator=========")
calc_response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role":"user", "content": input("calculate: ")}],
    tools=calci_tool,
    tool_choice="auto"       
)

calc_message = calc_response.choices[0].message

if calc_message.tool_calls:
    tool_call = calc_message.tool_calls[0]
    
    args = json.loads(tool_call.function.arguments)
    expression = args["expression"]
    
    result = calculate(expression)
    print(f"expression: {expression}")
    print(f"result: {result}")

print("\n========Weather========")
weather_response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role":"user", "content": input("weather_info ?: ")}],
    tools=weather_tool,
    tool_choice="auto"       
)

weather_message = weather_response.choices[0].message

if weather_message.tool_calls:
    tool_call = weather_message.tool_calls[0]
    
    args = json.loads(tool_call.function.arguments)
    keyword = args["keyword"]
    
    result = weather(keyword)
    print(f"city: {keyword}")
    print(f"weather: {result}")
