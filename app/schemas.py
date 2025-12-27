from enum import Enum
from pydantic import BaseModel, Field


class Platform(str, Enum):
    instagram = "instagram"
    tiktok = "tiktok"
    linkedin = "linkedin"
    x = "x"


class Tone(str, Enum):
    professional = "professional"
    casual = "casual"
    humorous = "humorous"
    inspirational = "inspirational"
    bold = "bold"
    friendly = "friendly"
    provocative = "provocative"


class CaptionRequest(BaseModel):
    platform: Platform = Field(..., description="Target social media platform")
    tone: Tone = Field(..., description="Desired tone of the caption")
    language: str = Field(default="en", description="Language code (e.g., 'en', 'fr', 'es')")
    topic: str = Field(..., min_length=3, max_length=500, description="Topic or subject for the caption")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "platform": "instagram",
                    "tone": "casual",
                    "language": "en",
                    "topic": "Morning coffee routine and productivity tips"
                }
            ]
        }
    }


class Caption(BaseModel):
    text: str = Field(..., description="The generated caption text")
    emojis: list[str] = Field(default_factory=list, description="Emojis used in the caption")


class CaptionResponse(BaseModel):
    platform: str = Field(..., description="Target platform")
    tone: str = Field(..., description="Tone used")
    language: str = Field(..., description="Language of captions")
    captions: list[Caption] = Field(..., description="List of 3 generated captions")
    hashtags: list[str] = Field(..., description="Relevant hashtags (5-10)")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "platform": "instagram",
                    "tone": "casual",
                    "language": "en",
                    "captions": [
                        {
                            "text": "That first sip hits different ☕ Here's my morning ritual that keeps me locked in all day.",
                            "emojis": ["☕"]
                        }
                    ],
                    "hashtags": ["#morningroutine", "#productivity", "#coffeelover"]
                }
            ]
        }
    }


class HealthResponse(BaseModel):
    status: str = "healthy"
    service: str = "CaptionCraft AI"
    version: str = "1.0.0"

