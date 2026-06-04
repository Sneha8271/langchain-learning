from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict

load_dotenv()

# Define schema
class Review(TypedDict):
    summary: str
    sentiment: str

# Initialize model properly
model = ChatOpenAI(model="gpt-4o-mini")

# Structured output
structured_model = model.with_structured_output(Review)

# Invoke model
result = structured_model.invoke("""
The hardware is great but the software is buggy.
There are too many pre-installed apps that I can't remove.
Also the UI looks outdated compared to other brands.
Hoping for a software update to fix this.
""")

# Print results
print(result)
print(result["summary"])
print(result["sentiment"])