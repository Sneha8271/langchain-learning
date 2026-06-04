from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.runnables import RunnableParallel,RunnableBranch,RunnableLambda
from pydantic import BaseModel, Field
from typing import Literal

load_dotenv()

model = ChatOpenAI()

class Feedback(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(
        description="Sentiment of the feedback"
    )

parser = PydanticOutputParser(pydantic_object=Feedback)

prompt1 = PromptTemplate(
    template="""Classify the sentiment of the following feedback.{format_instructions}Feedback:{feedback}""",
    input_variables=["feedback"],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)

classifier_chain = prompt1 | model | parser
prompt2=PromptTemplate(
    template='write an appropriate response to this positive feedback \n{feedback}',
    input_variables=['feedback']
)

prompt3=PromptTemplate(
    template='write an appropriate response to this negative feedback \n{feedback}',
    input_variables=['feedback']
)
branch_chain = RunnableBranch(
    (lambda x: x.sentiment == "positive", prompt2 | model|parser),
    (lambda x: x.sentiment == "negative", prompt3 | model|parser),
    RunnableLambda(lambda x: "neutral")
)
chain = classifier_chain | branch_chain
chain.invoke({"feedback": "I love this product! It has changed my life."})

chain.get_graph().print_ascii()