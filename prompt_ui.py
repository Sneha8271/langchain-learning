from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st

from langchain_core.prompts import PromptTemplate
load_dotenv()
model = ChatOpenAI()

st.header('Research Tool')

paper_input=st.selectbox("Select Research Paper Name",["Attention Is All You Need","BERT:Pre-training of Deep Bidirectional Transformers ","GPT-3: Language Models are Few-Shot Learners","Diffusion Models Beat GANs on Image Synthesis"])

style_input=st.selectbox("Select explanation style",["Simple Explanation","Detailed Explanation","Technical Explanation"])

length_input=st.selectbox("Select explanation length",["Short","Medium","Long"])

# template for the prompt
template=PromptTemplate(
   template="""
please summarize the research paper titled "{paper_title}" with following specifications:
Explanation Style: {style_input}
Explanation Length: {length_input}
1. Mathematical Details:
-Include relevant mathematical equations if present in the paper.
-Explain the mathematical concepts in a clear and concise manner, intuitive code snippets where applicable.
2. Analogies:
-Use relatable analogies to simplify complex ideas.
If certain information is not available in the paper, respond with: "Insufficient information available" instead of guessing.
Ensure that the summary is accurate and based solely on the content of the paper.
""",
    input_variables=['paper_title','style_input','length_input']
)

if st.button('Summarize'):
    prompt = template.format(
        paper_title=paper_input,
        style_input=style_input,
        length_input=length_input
    )
    result = model.invoke(prompt)
    st.write(result.content)

 