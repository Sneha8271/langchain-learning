from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StringOutputParser

# Load environment variables
load_dotenv()

# Initialize Hugging Face model
# llm = HuggingFaceEndpoint(
#     repo_id="google/gemma-2-2b-it",
#     task="text-generation",
#     max_new_tokens=512
# )

model = ChatOpenAI()

# Prompt 1: Generate detailed report
template1 = PromptTemplate(
    template="Write a detailed report on {topic}",
    input_variables=["topic"]
)

# Prompt 2: Summarize report
template2 = PromptTemplate(
    template="Write a concise 5-line summary of the following text:\n\n{text}",
    input_variables=["text"]
)
parser = StringOutputParser()
# parser will ensure that the output is a string 
# this pipeline will ensure that the output of the first prompt is a string and can be passed to the second prompt without any issues

chain=template1|model|parser|template2|model|parser
result=chain.invoke({"topic": "black hole"})

print(result)