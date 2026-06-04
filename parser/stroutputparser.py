from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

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

# Generate report
print("Generating report...\n")

prompt1 = template1.invoke({"topic": "black hole"})
report = model.invoke(prompt1)

print("Report generated.\n")

# Generate summary
print("Generating summary...\n")

prompt2 = template2.invoke({"text": report.content})
summary = model.invoke(prompt2)

print("Summary:\n")
print(summary.content)
