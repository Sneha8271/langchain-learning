from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Initialize model
llm = OpenAI(model="gpt-3.5-turbo-instruct")

# Generate response
result = llm.invoke("What is the capital of France?")

print(result)