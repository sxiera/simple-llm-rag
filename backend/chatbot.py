from .config import CHAT_MODEL_NAME, AZURE_OPENAI_API_VERSION
from .vector_store import get_vector_store
from langchain_openai import AzureChatOpenAI
from langchain.tools import tool
from langchain.agents import create_agent

@tool(response_format="content_and_artifact")
def retrieve_context(query: str):
    """Retrieve information to help answer a query."""
    vector_store = get_vector_store()
    retrieved_docs = vector_store.similarity_search(query, k=5)
    serialized = "\n\n".join(
        (f"Source: {doc.metadata}\nContent: {doc.page_content}")
        for doc in retrieved_docs
    )
    return serialized, retrieved_docs

llm = AzureChatOpenAI(
    azure_deployment=CHAT_MODEL_NAME,  # or your deployment
    api_version=AZURE_OPENAI_API_VERSION,  # or your api version
    max_tokens=None,
    timeout=None,
    max_retries=2,
)

tools = [retrieve_context]
# If desired, specify custom instructions
prompt = (
    "You have access to a tool that retrieves context from a blog post. "
    "Use the tool to help answer user queries."
)
agent = create_agent(llm, tools, system_prompt=prompt)

# agent = create_agent(llm, system_prompt=prompt)


def ask_question(query: str):
    result = agent.invoke(
    {"messages": [{"role": "user", "content": query}]})
    return result["messages"][-1].content


if __name__ == "__main__":
    
    # print(docs)
    query = (
        "What is Mayabank?"
    )
    print(ask_question(query))
