import json
import re
from openai import OpenAI

from app.config import get_settings
from app.schemas import CaptionRequest, CaptionResponse, Caption

PLATFORM_RULES = {
    "instagram": """
- Maximum 2200 characters, but keep it under 300 for engagement
- First line must hook immediately (no "Hey guys" or "So...")
- Use line breaks for readability
- Emojis should feel organic, not forced
- End with a subtle call-to-action or thought-provoking question
- Hashtags go in the caption or first comment
""",
    "tiktok": """
- Maximum 150 characters for visibility
- Must create curiosity or controversy
- Speak like a native of the platform (gen-z friendly if appropriate)
- Use trending phrases when relevant
- No corporate speak
- Emojis sparingly, max 2-3
""",
    "linkedin": """
- Professional but not boring
- Hook with a bold statement or counterintuitive insight
- Use short paragraphs and line breaks
- Tell a micro-story when possible
- End with a question to drive comments
- Minimal emojis (0-2), only professional ones like ✅ 💡 🚀
- No hashtag spam, max 3-5 relevant ones
""",
    "x": """
- Maximum 280 characters
- Punchy, direct, memorable
- Hot takes perform well
- Thread potential for longer thoughts
- Minimal hashtags (1-2 max)
- Emojis optional, use strategically
"""
}

SYSTEM_PROMPT = """You are an elite social media copywriter with 10+ years of experience crafting viral content for Fortune 500 brands and top creators.

Your superpower: Writing captions that feel human, not AI-generated.

STRICT RULES:
1. NEVER use clichés like "game-changer", "dive in", "unleash", "elevate your", "in today's world"
2. NEVER start with "Hey", "So", "Ever wondered", "Imagine this"
3. NEVER use corporate buzzwords or motivational poster language
4. Each caption MUST have a different angle/hook
5. Write like a human who actually uses the platform
6. Match the cultural context of the language requested
7. Emojis must feel natural, not decorative

OUTPUT FORMAT:
Return ONLY valid JSON with this exact structure:
{
  "captions": [
    {"text": "caption text here", "emojis": ["emoji1", "emoji2"]},
    {"text": "caption text here", "emojis": ["emoji1"]},
    {"text": "caption text here", "emojis": ["emoji1", "emoji2", "emoji3"]}
  ],
  "hashtags": ["#hashtag1", "#hashtag2", "#hashtag3", "#hashtag4", "#hashtag5"]
}

Provide exactly 3 unique captions and 5-10 relevant hashtags."""


def build_user_prompt(request: CaptionRequest) -> str:
    platform_rules = PLATFORM_RULES.get(request.platform.value, "")
    
    return f"""Generate 3 captions for {request.platform.value.upper()}.

PLATFORM RULES:
{platform_rules}

PARAMETERS:
- Tone: {request.tone.value}
- Language: {request.language}
- Topic: {request.topic}

Remember: Each caption must have a unique angle. No repetition. No AI slop."""


def extract_emojis(text: str) -> list[str]:
    emoji_pattern = re.compile(
        "["
        "\U0001F600-\U0001F64F"
        "\U0001F300-\U0001F5FF"
        "\U0001F680-\U0001F6FF"
        "\U0001F1E0-\U0001F1FF"
        "\U00002702-\U000027B0"
        "\U000024C2-\U0001F251"
        "\U0001F900-\U0001F9FF"
        "\U0001FA00-\U0001FA6F"
        "\U0001FA70-\U0001FAFF"
        "]+",
        flags=re.UNICODE
    )
    return emoji_pattern.findall(text)


async def generate_captions(request: CaptionRequest) -> CaptionResponse:
    settings = get_settings()
    client = OpenAI(api_key=settings.openai_api_key)
    
    response = client.chat.completions.create(
        model=settings.openai_model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_user_prompt(request)}
        ],
        temperature=0.9,
        max_tokens=1000,
        response_format={"type": "json_object"}
    )
    
    content = response.choices[0].message.content
    data = json.loads(content)
    
    captions = []
    for item in data.get("captions", [])[:3]:
        text = item.get("text", "")
        emojis = item.get("emojis", []) or extract_emojis(text)
        captions.append(Caption(text=text, emojis=emojis))
    
    hashtags = data.get("hashtags", [])[:10]
    if not all(h.startswith("#") for h in hashtags):
        hashtags = [f"#{h.lstrip('#')}" for h in hashtags]
    
    return CaptionResponse(
        platform=request.platform.value,
        tone=request.tone.value,
        language=request.language,
        captions=captions,
        hashtags=hashtags
    )

