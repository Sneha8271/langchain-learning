from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser

# Load environment variables
load_dotenv()

# Initialize Hugging Face model
# llm = HuggingFaceEndpoint(
#     repo_id="google/gemma-2-2b-it",
#     task="text-generation",
#     max_new_tokens=512
# )

model = ChatOpenAI()

parser = JsonOutputParser()

template= PromptTemplate(
    template="Give me name,age and city of a fictional person\n{format_instruction}",
    input_variables=[],
    partial_variables={"format_instruction": parser.get_format_instructions()}
)

chain=template|model|parser
chain.invoke()

print(final_result)
print(type(final_result))