# CaptionCraft AI

AI-powered social media caption generator built with FastAPI and OpenAI.

## Features

- Generate optimized captions for Instagram, TikTok, LinkedIn, and X
- Multiple tone options (professional, casual, humorous, etc.)
- Multi-language support
- Returns 3 unique captions with emojis and hashtags
- OpenAPI spec ready for Custom GPT Actions

## Quick Start

### 1. Install dependencies

```bash
cd captioncraft_ai
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

### 3. Run the server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Health Check
```
GET /
```

### Generate Caption
```
POST /generate-caption
```

**Request body:**
```json
{
  "platform": "instagram",
  "tone": "casual",
  "language": "en",
  "topic": "Morning coffee routine and productivity tips"
}
```

**Response:**
```json
{
  "platform": "instagram",
  "tone": "casual",
  "language": "en",
  "captions": [
    {
      "text": "That first sip hits different ☕ Here's my morning ritual...",
      "emojis": ["☕"]
    }
  ],
  "hashtags": ["#morningroutine", "#productivity", "#coffeelover"]
}
```

## Platforms

| Platform | Character Limit | Style |
|----------|-----------------|-------|
| Instagram | 2200 (300 recommended) | Visual, storytelling |
| TikTok | 150 | Trendy, punchy |
| LinkedIn | 3000 | Professional, insightful |
| X | 280 | Direct, memorable |

## Tones

- `professional` - Business-appropriate
- `casual` - Relaxed, conversational
- `humorous` - Witty, playful
- `inspirational` - Motivating
- `bold` - Confident, assertive
- `friendly` - Warm, approachable
- `provocative` - Thought-provoking

## Documentation

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
- OpenAPI JSON: `http://localhost:8000/openapi.json`

## Custom GPT Integration

Use the OpenAPI spec at `/openapi.json` to create a Custom GPT Action.

