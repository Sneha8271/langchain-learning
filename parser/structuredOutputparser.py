from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Define the output schema using Pydantic
class Facts(BaseModel):
    fact_1: str = Field(description='FACT 1 about the topic')
    fact_2: str = Field(description='FACT 2 about the topic')
    fact_3: str = Field(description='FACT 3 about the topic')

model = ChatOpenAI()

# Create parser for the Pydantic model
parser = JsonOutputParser(pydantic_object=Facts)

template = PromptTemplate(
    template="Give me 3 facts about {topic} \n{format_instruction}",
    input_variables=['topic'],
    partial_variables={"format_instruction": parser.get_format_instructions()}
)
chain = template | model | parser
# prompt=template.format(topic="black hole")
result = chain.invoke({'topic': 'black hole'})

print(result)
    
