from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
load_dotenv()

result=model.invoke("What is the capital of France?")
print(result.content)