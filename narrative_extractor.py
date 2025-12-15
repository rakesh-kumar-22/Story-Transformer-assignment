from langchain_openai import ChatOpenAI
from schema import StorySchema
from dotenv import load_dotenv
load_dotenv()

# llm
llm=ChatOpenAI(model="gpt-4o-mini")

# llm with structured schema
story_schema_llm=llm.with_structured_output(StorySchema)

def extract_narrative(summary: str) -> StorySchema:
    """
    Extracts structured narrative elements from a story summary
    using schema-based LLM output.
    """

    prompt = f"""
You are an AI narrative analyzer.

From the summary below, extract the core narrative elements
and return them in a structured format.

SUMMARY:
{summary}
"""
    narrative=story_schema_llm.invoke(summary)
    return narrative