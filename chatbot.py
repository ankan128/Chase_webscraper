import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("Groq_api_key")

if api_key is None:
   raise ValueError("Groq api key not found!")

client = Groq(api_key=api_key)

print("Groq client created successfully.")


with open("chase_page.txt", "r", encoding="utf-8") as file:
    context = file.read()

print("Webpage content loaded successfully.")



def ask_question(question, context):

    messages = [
        {
            "role": "system",
            "content": """
            Answer only using the provided context.
            If the answer is unavailable, say you don't know.
            Do not make assumptions.
            """
        }
    ]
    

    messages.append({
        "role": "user",
        "content": f"Context:\n{context}\n\nQuestion:\n{question}"
    })

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages
    )

    return response.choices[0].message.content



while True:
    question = input("\nAsk your question or type exit if you want to exit: ")

    if question == "exit":
        print("chatbot closed.")
        break

    answer = ask_question(question, context)

    print("\nAnswer:")
    print(answer)