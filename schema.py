from pydantic import BaseModel
from typing import List, Optional


class StorySchema(BaseModel):
    """
    Structured representation of the original story.
    Extracted from a safe summary using an LLM.
    """
    title: str
    protagonist: str
    antagonists: List[str]
    supporting_characters: List[str]

    time_period: str
    location: str
    environment: str

    core_conflict: str
    themes: List[str]

    beginning: str
    middle: str
    climax: str
    resolution: str

    emotional_essence: str


class TransformationIntent(BaseModel):
    """
    User-defined preferences for transforming the story
    into a new world.
    """
    target_genre: str
    target_timeline: str
    target_setting: str
    dominant_themes: List[str]
    tone: str
    ending_type: Optional[str] = "preserve_original"

class GenerateStorySchema(BaseModel):
    title: str
    characters: List[str]  # just the character names
    setting: str           # a short description of time and place
    plot: str              # full story plot as a single string
    themes: Optional[List[str]] = None
    emotional_essence: Optional[str] = None
