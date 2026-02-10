import os
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage


def generate_post(topic: str, platform: str, length: str):

    groq_key = os.getenv("GROQ_API_KEY")

    if not groq_key:
        raise ValueError("GROQ_API_KEY not set in environment variables.")

    llm = ChatGroq(
        groq_api_key=groq_key,
        model_name="llama-3.1-8b-instant",
        temperature=0.7
    )

    prompt = f"""
    You are a professional social media content strategist.

    Create a {length} length post for {platform}.
    Topic: {topic}

    Make it engaging, high quality, platform-optimized, and impactful.
    """

    response = llm.invoke([HumanMessage(content=prompt)])

    return response.content
