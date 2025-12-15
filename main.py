from story_generator import generate_story
from summary_generator import generate_summary
from narrative_extractor import extract_narrative
from transformation_engine import transorm_story_narrative
from schema import StorySchema,GenerateStorySchema


story_name=input("Enter the story name")
story_summary=generate_summary(story_name)
print("story summary created succesfully")
narrative=extract_narrative(story_summary)
print("\n Narraytive check point\n\n\n")


user_dict = {
    "tone": "Exciting and adventurous",
    "target_genre": "Sci-Fi",
    "target_setting": "Space Station",
    "dominant_themes": ["Adventure", "Courage", "Innovation"],
    "ending_type": "preserve_original"
}


transform_narrative=transorm_story_narrative(narrative,user_dict)

story=generate_story(transform_narrative)

print(f"title:{story.title}")
print("\n\n")
print(f"characters:{story.characters}")
print(f"\n\nplot:{story.plot}")