import sys
from agent import agent
from langchain_core.messages import HumanMessage

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py 'your query'")
        sys.exit(1)
    query = sys.argv[1]
    result = agent.invoke({"messages": [HumanMessage(content=query)]})
    print(result["messages"][-1].content)
