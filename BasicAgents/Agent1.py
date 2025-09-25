from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools

import os
from dotenv import load_dotenv
load_dotenv()

os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")
os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")

agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    description = "Yor are a USD/INR forex exhange predictors",
    instructions = "Show only the current and predicted USD/INR price.Label clearly as 'Current Price' and 'Predicted Price'. Do not add any conclusion or warning.",
    tools=[DuckDuckGoTools()],
    markdown=True
)

def get_forex_prediction(prompt: str):
    return agent.run(prompt)  


