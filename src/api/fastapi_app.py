"""
FastAPI application for SEO Tool
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Dict, Any, Optional
import uvicorn
import logging
import httpx
import re
from bs4 import BeautifulSoup

from .seo_service import SEOService
from ..config.config_loader import ConfigLoader
from ..utils.logger import setup_logger

# Setup logging
setup_logger()

app = FastAPI(
    title="SEO Tool API",
    description="Universal SEO optimization tool with CrewAI and OpenAI",
    version="1.0.0"
)

# CORS middleware - allow all origins for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins including file://
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS", "PUT", "DELETE"],
    allow_headers=["*"],
    expose_headers=["*"],
    max_age=3600,
)

# Load configuration
config_loader = ConfigLoader()
seo_service = SEOService(config_loader.config)

logger = logging.getLogger(__name__)


# Pydantic models
class ContentAnalysisRequest(BaseModel):
    content: str = Field(..., description="Content to analyze")
    language: str = Field(default="en", description="Content language (en/ru)")


class MetaTagsRequest(BaseModel):
    title: str = Field(..., description="Page title")
    description: str = Field(..., description="Page description")
    language: str = Field(default="en", description="Content language (en/ru)")


class KeywordsRequest(BaseModel):
    content: str = Field(..., description="Content for keyword generation")
    language: str = Field(default="en", description="Content language (en/ru)")
    num_keywords: int = Field(default=10, description="Number of keywords to generate")


class RecommendationsRequest(BaseModel):
    content: str = Field(..., description="Content to analyze")
    current_meta: Dict[str, str] = Field(default_factory=dict, description="Current meta tags")
    language: str = Field(default="en", description="Content language (en/ru)")


class FullOptimizationRequest(BaseModel):
    content: str = Field(..., description="Page content")
    title: str = Field(..., description="Page title")
    description: str = Field(..., description="Page description")
    language: str = Field(default="en", description="Content language (en/ru)")


class URLRequest(BaseModel):
    url: str = Field(..., description="URL to fetch and analyze")


# API Endpoints

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "SEO Tool API",
        "version": "1.0.0",
        "endpoints": {
            "analyze_content": "/api/v1/analyze/content",
            "generate_meta": "/api/v1/meta/generate",
            "generate_keywords": "/api/v1/keywords/generate",
            "get_recommendations": "/api/v1/recommendations",
            "full_optimization": "/api/v1/optimize/full",
            "health": "/api/v1/health",
            "cache": "/api/v1/cache"
        }
    }


@app.get("/api/v1/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "SEO Tool",
        "version": "1.0.0"
    }


@app.post("/api/v1/analyze/content")
async def analyze_content(request: ContentAnalysisRequest):
    """
    Analyze content for SEO optimization
    
    - **content**: Page content to analyze
    - **language**: Content language (en/ru)
    """
    try:
        result = await seo_service.analyze_content(
            content=request.content,
            language=request.language
        )
        
        if not result.get('success'):
            raise HTTPException(status_code=500, detail=result.get('error'))
        
        return result
    
    except Exception as e:
        logger.error(f"Error in analyze_content: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/meta/generate")
async def generate_meta_tags(request: MetaTagsRequest):
    """
    Generate optimized meta tags
    
    - **title**: Page title
    - **description**: Page description
    - **language**: Content language (en/ru)
    """
    try:
        result = await seo_service.generate_meta_tags(
            title=request.title,
            description=request.description,
            language=request.language
        )
        
        if not result.get('success'):
            raise HTTPException(status_code=500, detail=result.get('error'))
        
        return result
    
    except Exception as e:
        logger.error(f"Error in generate_meta_tags: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/keywords/generate")
async def generate_keywords(request: KeywordsRequest):
    """
    Generate semantic keywords
    
    - **content**: Content for keyword generation
    - **language**: Content language (en/ru)
    - **num_keywords**: Number of keywords to generate
    """
    try:
        result = await seo_service.generate_keywords(
            content=request.content,
            language=request.language,
            num_keywords=request.num_keywords
        )
        
        if not result.get('success'):
            raise HTTPException(status_code=500, detail=result.get('error'))
        
        return result
    
    except Exception as e:
        logger.error(f"Error in generate_keywords: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/recommendations")
async def get_recommendations(request: RecommendationsRequest):
    """
    Get SEO improvement recommendations
    
    - **content**: Page content
    - **current_meta**: Current meta tags
    - **language**: Content language (en/ru)
    """
    try:
        result = await seo_service.get_recommendations(
            content=request.content,
            current_meta=request.current_meta,
            language=request.language
        )
        
        if not result.get('success'):
            raise HTTPException(status_code=500, detail=result.get('error'))
        
        return result
    
    except Exception as e:
        logger.error(f"Error in get_recommendations: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/optimize/full")
async def full_optimization(request: FullOptimizationRequest):
    """
    Run full SEO optimization
    
    - **content**: Page content
    - **title**: Page title
    - **description**: Page description
    - **language**: Content language (en/ru)
    """
    try:
        result = await seo_service.full_optimization(
            content=request.content,
            title=request.title,
            description=request.description,
            language=request.language
        )
        
        if not result.get('success'):
            raise HTTPException(status_code=500, detail=result.get('error'))
        
        return result
    
    except Exception as e:
        logger.error(f"Error in full_optimization: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/cache/stats")
async def get_cache_stats():
    """Get cache statistics"""
    try:
        from ..utils.cache_manager import get_cache_manager
        cache = get_cache_manager()
        stats = cache.get_stats()
        
        return {
            "success": True,
            "stats": stats
        }
    
    except Exception as e:
        logger.error(f"Error getting cache stats: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/api/v1/cache")
async def clear_cache():
    """Clear the cache"""
    try:
        result = seo_service.clear_cache()
        
        if not result.get('success'):
            raise HTTPException(status_code=500, detail=result.get('error'))
        
        return result
    
    except Exception as e:
        logger.error(f"Error clearing cache: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/config")
async def get_config():
    """Get configuration (without sensitive data)"""
    config = config_loader.config
    
    # Remove sensitive data
    if 'openai' in config:
        config['openai']['api_key'] = '***REDACTED***'
    
    return config


@app.post("/api/v1/fetch-url")
async def fetch_url(request: URLRequest):
    """
    Fetch content from a URL (proxy to bypass CORS)
    
    - **url**: URL to fetch
    """
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
        
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(request.url, headers=headers, follow_redirects=True)
            
            if response.status_code != 200:
                raise HTTPException(
                    status_code=response.status_code,
                    detail=f"Failed to fetch URL: {response.status_code}"
                )
            
            html_content = response.text
            
            # Extract title and meta description
            soup = BeautifulSoup(html_content, 'html.parser')
            
            title = soup.find('title')
            title_text = title.get_text(strip=True) if title else ''
            
            meta_desc = soup.find('meta', attrs={'name': 'description'})
            desc_text = meta_desc.get('content', '') if meta_desc else ''
            
            # Extract main content (remove scripts, styles, etc.)
            for tag in soup(['script', 'style', 'nav', 'footer', 'header', 'aside']):
                tag.decompose()
            
            # Get text from body
            body = soup.find('body')
            content_text = body.get_text(separator='\n', strip=True) if body else html_content
            
            # Clean up content
            content_text = re.sub(r'\n+', '\n', content_text)
            content_text = content_text[:10000]  # Limit to 10000 characters
            
            return {
                "success": True,
                "data": {
                    "title": title_text,
                    "description": desc_text,
                    "content": content_text,
                    "url": request.url
                }
            }
    
    except Exception as e:
        logger.error(f"Error fetching URL: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


def start_server(host: str = "0.0.0.0", port: int = 8000):
    """Start the FastAPI server"""
    uvicorn.run(
        "src.api.fastapi_app:app",
        host=host,
        port=port,
        reload=True,
        log_level="info"
    )


if __name__ == "__main__":
    start_server()
