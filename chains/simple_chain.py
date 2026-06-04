from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

template=PromptTemplate(
    template='Generate 5 interesting facts about the {topic}',
    input_variables=['topic']
)

# Define the model
model=ChatOpenAI()
# Define the output parser
parser=StrOutputParser()

# Define the chain
chain=template | model | parser

result=chain.invoke({'topic':'Harrry Potter'})
print(result)

# to visualise working of the chain
chain.get_graph().print_ascii()