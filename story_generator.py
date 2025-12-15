from langchain_openai import ChatOpenAI
from schema import GenerateStorySchema
from dotenv import load_dotenv
load_dotenv()

# llm
llm=ChatOpenAI(model="gpt-4o-mini")

# structured llm
structured_llm=llm.with_structured_output(GenerateStorySchema)

def generate_story(transformed_narrative):
    prompt=f"""
You are a master story generator AI.

Generate a full-fledged story based on the transformed narrative below. 
Use all the elements from the transformed narrative (characters, plot, setting, tone, themes, and emotional essence) 
and expand them into a coherent, engaging, and vivid story. 

Transformed Narrative:
{transformed_narrative}
        """
    story=structured_llm.invoke(prompt)
    return story
