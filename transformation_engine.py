from langchain_openai import ChatOpenAI
from schema import StorySchema
from dotenv import load_dotenv
load_dotenv()

# llm
llm=ChatOpenAI(model="gpt-4o-mini")
# llm with structured schema
story_schema_llm=llm.with_structured_output(StorySchema)

def transorm_story_narrative(narrative,user_dict):
    prompt=f"""You are a story transformer AI.

Below is the original story narrative:
{narrative}

User instructions (as a dictionary):
{user_dict}

Task:
1. Transform the story according to the user instructions provided in the dictionary.
2. Keep all original story structure fields (title, protagonist, plot, etc.).
3. Apply the new genre, setting, tone, and themes creatively.
4. Preserve key plot points and characters unless instructed otherwise.
5. Output the transformed story in the same structured format as the original."""

    result=story_schema_llm.invoke(prompt)
    return result
