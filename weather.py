from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv


load_dotenv()

gemini_model=ChatGoogleGenerativeAI(

    model="gemini-2.5-flash"   
)

def get_weather(city: str) -> str:
    """
    Create a weather agent that can provide weather information for a given city.
    """
    return f"its always sunny in {city}"

agent = create_agent(

    model=gemini_model,
    tools=[get_weather],
    system_prompt="you are a helpful weather assistant. answer in 500 words.",
)


response = agent.invoke(

    {
        "messages": [{"role": "user", "content": "what's the weather in New York?"}]
    }
)
print(response['messages'][-1].content)