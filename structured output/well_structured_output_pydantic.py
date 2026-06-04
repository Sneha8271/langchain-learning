from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import Optional, Literal
from pydantic import BaseModel, Field

load_dotenv()

# Define schema
class Review(BaseModel):
    key_themes:list[str]=Field(description="write down the key themes discussed in the review in a list")
   
    summary: str=Field(description="A brief summary of the review")
    sentiment: Literal["positive","negative","neutral"]=Field(description="Return sentiment of the review either negative positive or neutral")

    pros:Optional[list[str]]=Field(default=None,description="write down the pros inside a list")
    cons:Optional[list[str]]=Field(default=None,description="write down the cons inside a list")

    name:Optional[str]=Field(default=None,description="write down the name of the reviewer")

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