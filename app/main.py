from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.schemas import CaptionRequest, CaptionResponse, HealthResponse
from app.caption import generate_captions

settings = get_settings()

app = FastAPI(
    title="CaptionCraft AI",
    description="AI-powered social media caption generator optimized for Instagram, TikTok, LinkedIn, and X",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """Health check endpoint to verify the API is running."""
    return HealthResponse()


@app.post(
    "/generate-caption",
    response_model=CaptionResponse,
    tags=["Captions"],
    summary="Generate social media captions",
    description="Generate 3 optimized captions with emojis and hashtags for the specified platform"
)
async def create_caption(request: CaptionRequest):
    """
    Generate AI-powered social media captions.
    
    - **platform**: Target social media platform (instagram, tiktok, linkedin, x)
    - **tone**: Desired tone (professional, casual, humorous, inspirational, bold, friendly, provocative)
    - **language**: Language code (e.g., 'en', 'fr', 'es')
    - **topic**: The subject or topic for the caption (3-500 characters)
    
    Returns 3 unique captions with naturally integrated emojis and 5-10 relevant hashtags.
    """
    try:
        return await generate_captions(request)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Caption generation failed: {str(e)}"
        )

