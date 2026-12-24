from dotenv import load_dotenv
import os
load_dotenv()

from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_pinecone import PineconeVectorStore
from langchain.agents import create_agent
from langchain.tools import tool 
from pinecone import Pinecone, ServerlessSpec
from langchain_community.document_loaders import PyPDFLoader
from langchain.messages import HumanMessage

# loader = PyPDFLoader("embeddings_learning_notes.pdf")
# docs = loader.load()

embeddings = GoogleGenerativeAIEmbeddings(model = "gemini-embedding-001")

vectors = embeddings.embed_query("ring")

pc = Pinecone(api_key = os.getenv("PINECONE_API_KEY"))

# For Creating Index

# pc.create_index(
#     name="py-index",
#     dimension = 3072,
#     metric="cosine",
#     spec=ServerlessSpec(
#         cloud="aws",
#         region="us-east-1"
#     )

# )
# print("Index Created Sucessfully")

index = pc.Index("py-index")

vector_store = PineconeVectorStore(embedding=embeddings, index=index)

# print(vector_store.similarity_search(query="langchain",k=2))

@tool 
def getcontext(query:str):
    """Use this tool for getting more information for fulfilling the user demand

    provide the query parameter for what you are looking for
    """
    result = vector_store.similarity_search(query=query, k=2)
    return str(result)


model = ChatGoogleGenerativeAI(model="gemini-3.5-flash")
agent = create_agent(model=model, tools=[getcontext])




response = agent.invoke({
    "messages":[HumanMessage("What is the First Question ?")]
})

print(response["messages"][-1].text)
