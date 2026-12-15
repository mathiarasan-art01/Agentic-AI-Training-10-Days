from groq import Groq
import json
import os
from datetime import datetime

client = Groq(api_key=os.environ["GROQ_API_KEY"])

system_prompt = {
    "role": "system",
    "content": "You are Leo AI, a friendly AI assistant. "
               "Use available tools whenever the user asks for calculations "
               "or the current date and time. Explain results clearly."
}

def calculator(a, b, operation):

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":
        if b == 0:
            return "Error: Cannot divide by zero."
        return a / b

    else:
        return "Invalid operation."

def get_datetime():

    current_time = datetime.now()

    return current_time.strftime("%d-%m-%Y %I:%M:%S %p")

# 5. Define Tool Schemas
tools = [

    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Perform mathematical calculations.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "number",
                        "description": "First number"
                    },
                    "b": {
                        "type": "number",
                        "description": "Second number"
                    },
                    "operation": {
                        "type": "string",
                        "enum": [
                            "add",
                            "subtract",
                            "multiply",
                            "divide"
                        ]
                    }
                },
                "required": ["a", "b", "operation"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "get_datetime",
            "description": "Get the current date and time.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
]

# 6. Tool Execution Function
def execute_tool(tool_call):

    function_name = tool_call.function.name

    arguments = json.loads(tool_call.function.arguments)

    if function_name == "calculator":

        result = calculator(
            arguments["a"],
            arguments["b"],
            arguments["operation"]
        )

    elif function_name == "get_datetime":

        result = get_datetime()

    else:
        result = "Tool not found."

    return str(result)

# 7. Conversation History
messages = [system_prompt]

print("Leo AI: Hello Buddy! I am ready to help you.")
print("Type 'exit' to stop.\n")

# 8. Main Chatbot Loop
while True:

    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        print("Leo AI: Thank you Buddy..!")
        break

    if not user_input:
        print("Leo AI: Please enter a valid input.")
        continue

    try:

        messages.append({
            "role": "user",
            "content": user_input
        })

        # 9. Ask Groq AI to select tools
        for _ in range(5):

            response = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=messages,
                tools=tools,
                tool_choice="auto",
                max_completion_tokens=1024
            )

            ai_message = response.choices[0].message

            # Store AI response
            messages.append(ai_message)

            # Check whether AI requested a tool
            if not ai_message.tool_calls:

                print("\nLeo AI:", ai_message.content, "\n")
                break

            # 10. Execute requested tools
            for tool_call in ai_message.tool_calls:

                print(
                    "Tool Used:",
                    tool_call.function.name
                )

                try:
                    result = execute_tool(tool_call)

                except Exception as tool_error:
                    result = f"Tool execution error: {tool_error}"

                print("Tool Result:", result)

                # Send tool result back to Groq
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result
                })

        else:
            print("Leo AI: Maximum tool calls reached.")

    except Exception as error:

        print("API Error:", error)