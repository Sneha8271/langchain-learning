from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.messages import SystemMessage, HumanMessage 
# dynamic style of prompt

chat_template=ChatPromptTemplate([
    ('system', 'You are a helpful{domain}assistant.'),
    ('human', 'Explain in simple terms,what is {topic}')
])
    
prompt=chat_template.invoke({'domain':'cricket','topic':'cricket'})
print(prompt.messages)
