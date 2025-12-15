from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from schema import GenerateStorySchema
load_dotenv()

# llm
llm=ChatOpenAI(model="gpt-4o-mini")

# generate summary of the story 
def generate_summary(story_name: str) -> str:
    """
    Generates a neutral, public-domain style summary
    for a given story name.
    """

    prompt = f"""
You are an expert literary analyst.

Write a neutral, factual summary (150–200 words) of the story
titled "{story_name}".

Rules:
- Do NOT use direct quotes
- Do NOT copy copyrighted text
- Use your own words
- Focus on characters, conflict, and themes
- Keep the tone neutral and descriptive
"""
    response=llm.invoke(story_name).content
    return response
