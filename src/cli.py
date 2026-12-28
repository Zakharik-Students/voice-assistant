from config import get_client
from LLM import request

messages = [{"role": "system",
             "content": "answer so that it is convenient to listen"}]

client = get_client()

def main_loop():
    while True:
        user_input = str(input(">>> "))
        if user_input.lower() == "q":
            break
        messages.append({"role": "user", "content": user_input})
        response = request(client, messages)
        print(f"\nAI: {response}")
        messages.append({"role": "assistant", "content": response}) 

main_loop()
