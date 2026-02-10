
from tavily import TavilyClient
from config import TAVILY_API_KEY

def research_topic(topic: str):
    if not TAVILY_API_KEY:
        return f"Basic research summary about {topic}."
    client = TavilyClient(api_key=TAVILY_API_KEY)
    response = client.search(query=topic, search_depth="basic")
    return response
