from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings
from groq import Groq
import os
from dotenv import load_dotenv

# load environment variables
load_dotenv()

# get API key
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

embedding = SentenceTransformerEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

persist_directory = "vectorstore"


def ask_memory(query):

    vectordb = Chroma(
        persist_directory=persist_directory,
        embedding_function=embedding
    )

    docs = vectordb.similarity_search(query, k=3)

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are an AI learning assistant.

Answer the question using the user's past learning content.

Context:
{context}

Question:
{query}

Answer clearly.
"""

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return completion.choices[0].message.content