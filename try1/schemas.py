from typing import List
from pydantic import BaseModel, Field

class Slide(BaseModel):
    slide_number: int
    title_slide: str
    content_layout: str
    text_content_slide: List[str]
    learning_insight: str
    visual_description: str
    need_vis_video: bool

class Presentation(BaseModel):
    topic: str
    slides: List[Slide]