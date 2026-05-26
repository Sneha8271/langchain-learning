from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embeddings = OpenAIEmbeddings(
    model='text-embedding-3-large',
    dimensions=300
)

documents = [
    "sachin tendulkar is a former indian cricketer",
    "virat kohli is a current indian cricketer",
    "messi is a argentinian footballer."
]

query = "who is indian virat kohli?"

documents_embeddings = embeddings.embed_documents(documents)
query_embedding = embeddings.embed_query(query)

similarities = cosine_similarity(
    [query_embedding],
    documents_embeddings
)

print(similarities)