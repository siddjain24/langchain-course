from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_tavily import TavilySearch

load_dotenv()


@tool
def search_web(query: str) -> str:
    """Search the web for information about the query"""
    print(f"Searching the web for {query}")
    results = tavily.search(query)
    return results

llm = ChatOpenAI()
tools = [TavilySearch]
agent = create_agent(
    model=llm,
    tools=tools
)

def main():
    print("Hello from langchain-course-part2!")
    result = agent.invoke({"messages": [HumanMessage(content="Search 3 jobs for Langchain engineers in Bangalore on LinkedIn and give their details")]})
    print(result)

if __name__ == "__main__":
    main()
