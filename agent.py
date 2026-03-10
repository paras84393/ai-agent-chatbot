from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, Tool
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")

def calculator(expression):
    try:
        return str(eval(expression))
    except:
        return "Invalid calculation"

tools = [
    Tool(
        name="Calculator",
        func=calculator,
        description="Useful for solving math calculations"
    )
]

agent = initialize_agent(
    tools,
    llm,
    agent="zero-shot-react-description",
    verbose=True,
    handle_parsing_errors=True,
    agent_kwargs={
        "system_message": "You are a helpful AI assistant. Use calculator only for math problems."
    }
)

def ask_agent(query):
    try:
        result = agent.run(query)
        return result
    except:
        return "Sorry, I couldn't process that request."