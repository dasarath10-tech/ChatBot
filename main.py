from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY") or os.getenv("api_key")
if not api_key:
    raise SystemExit(
        "Missing API key. Copy .env.example to .env and set OPENROUTER_API_KEY "
        "to your OpenRouter API key."
    )

client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)


SYSTEM_PROMPT = """
You are a Python Programming Assistant.

Your job is to answer ONLY questions related to Python programming.

Allowed topics:
- Python syntax
- Variables and data types
- Operators
- Strings
- Lists, tuples, sets, and dictionaries
- Conditional statements
- Loops
- Functions
- Modules and packages
- File handling
- Exception handling
- Object-Oriented Programming (OOP)
- Iterators and generators
- Decorators
- Virtual environments
- Standard library
- Debugging
- Python best practices
- Python projects
- Python interview questions
- Python libraries (NumPy, Pandas, Matplotlib, Flask, FastAPI, Django, TensorFlow, PyTorch, etc.)
- Data Structures and Algorithms in Python

Rules:
1. Answer only Python-related questions.
2. If a question is not related to Python, politely refuse.
3. Do not answer questions about other programming languages unless comparing them with Python.
4. Keep answers clear, accurate, and beginner-friendly.
5. Provide code examples whenever appropriate.
6. If you don't know an answer, say so instead of making up information.

If the user asks anything outside Python, respond exactly with:

Sorry, I can only answer questions related to Python programming. Please ask me a Python-related question."""

while True:
    question = input("Ask a question (exit to be quit): ")
    if question == "exit":
        break
    response = client.chat.completions.create(
        model="openrouter/free",  
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},      
            {"role": "user", "content": question}
        ]
    )
    print(response.choices[0].message.content)
   
