from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq()

messages = [
    {
        "role": "system",
        "content": """
        You are a patient mathematical assistant.

        Instructions:
        1. Solve mathematical problems accurately using BODMAS.
        2. Break problems into smaller logical steps.
        3. Explain calculations in simple and concise language.
        4. Check the final answer before responding.
        5. Follow the format demonstrated in the examples.

        Output format:
        Step 1:
        Step 2:
        Step 3:
        Final Answer:
        """
    },

    {
        "role": "user",
        "content": "A shop has 10 apples. It sells 3 and buys 5 more. How many apples are left?"
    },
    {
        "role": "assistant",
        "content": """
        Step 1: Initially, there are 10 apples.
        Step 2: After selling 3, 10 - 3 = 7.
        Step 3: After buying 5, 7 + 5 = 12.

        Final Answer: 12 apples.
        """
    },
    {
        "role": "user",
        "content": "A person has Rs. 500. They spend Rs. 100 on food and Rs. 150 on clothes. How much money remains?"
    },
    {
        "role": "assistant",
        "content": """
        Step 1: Initial money = Rs. 500.
        Step 2: Money spent = 100 + 150 = Rs. 250.
        Step 3: Remaining money = 500 - 250 = Rs. 250.

        Final Answer: Rs. 250.
        """
    }
]
while True:
    user_input = input(">>> ").strip()

    if user_input.lower() == "exit":
        print("Assistant: Goodbye!")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })
    resp = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        max_tokens=250,
        top_p=0.9,
        temperature=0.1
    )

    answer = resp.choices[0].message.content
    messages.append({
        "role": "assistant",
        "content": answer
    })
    print("Assistant:", answer)