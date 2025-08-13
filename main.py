import os
from langchain.agents import initialize_agent, Tool
from langchain_community.llms import HuggingFaceHub
from tools.doc_retriever import doc_retriever_tool
from tools.web_search import tavily_search_tool
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Hugging Face LLM (can be swapped for another model ID)
llm = HuggingFaceHub(
    repo_id="google/flan-t5-large",  # Small & free; replace with bigger model if needed
    model_kwargs={"temperature": 0.1, "max_length": 512}
)

# List of tools
tools = [
    Tool(
        name="Document Retriever",
        func=doc_retriever_tool.run,
        description="Search documents to find relevant context"
    ),
    Tool(
        name="Tavily Web Search",
        func=tavily_search_tool.run,
        description="Search the web for current information"
    )
]

# Initialize the agent
agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent="zero-shot-react-description",
    verbose=True
)

if __name__ == "__main__":
    while True:
        query = input("\nAsk me anything (or type 'exit'): ")
        if query.lower() in ["exit", "quit"]:
            break
        response = agent.run(query)
        print("\nAssistant:", response)
