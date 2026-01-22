# SEO Tool API Documentation

## Overview

This document provides detailed API endpoint documentation for the SEO Tool integrated with Nginx.

Base URL: `http://your-domain.com/api/v1` (replace with your actual domain)

---

## API Endpoints

### 1. Root Endpoint
```
GET /
```

**Description:** Get API information and available endpoints.

**Response:**
```json
{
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
```

---

### 2. Health Check
```
GET /api/v1/health
```

**Description:** Check API health status.

**Response:**
```json
{
  "status": "healthy",
  "service": "SEO Tool",
  "version": "1.0.0"
}
```

---

### 3. Analyze Content
```
POST /api/v1/analyze/content
```

**Description:** Analyze content for SEO optimization.

**Request Body:**
```json
{
  "content": "Your page content here...",
  "language": "en"
}
```

**Parameters:**
- `content` (string, required): Page content to analyze
- `language` (string, optional): Content language ("en" or "ru"), default: "en"

**Response:**
```json
{
  "success": true,
  "basic_analysis": {
    "word_count": 500,
    "sentence_count": 25,
    "paragraph_count": 10,
    "avg_word_length": 5.2,
    "avg_sentence_length": 20,
    "readability_score": 75.5,
    "header_structure": {
      "h1": 1,
      "h2": 3,
      "h3": 5
    },
    "language": "en",
    "internal_links": 5,
    "external_links": 3
  },
  "ai_analysis": {
    "readability_score": 80,
    "keyword_density": {"keyword": 2.5},
    "header_structure": {"h1": 1, "h2": 3},
    "issues": [],
    "recommendations": ["Improve sentence structure"]
  },
  "language": "en"
}
```

---

### 4. Generate Meta Tags
```
POST /api/v1/meta/generate
```

**Description:** Generate optimized meta tags.

**Request Body:**
```json
{
  "title": "Your Page Title",
  "description": "Your page description",
  "language": "en"
}
```

**Parameters:**
- `title` (string, required): Page title
- `description` (string, required): Page description
- `language` (string, optional): Content language ("en" or "ru"), default: "en"

**Response:**
```json
{
  "success": true,
  "optimized_meta": {
    "title": "Optimized Title - 50-60 chars",
    "description": "Optimized description - 150-160 chars",
    "keywords": ["keyword1", "keyword2", "keyword3"]
  },
  "validation": {
    "title": {
      "is_valid": true,
      "warnings": [],
      "suggestions": [],
      "has_primary_keyword": true
    },
    "description": {
      "is_valid": true,
      "warnings": [],
      "suggestions": [],
      "has_primary_keyword": true
    }
  },
  "og_tags": {
    "og:title": "Optimized Title",
    "og:description": "Optimized description",
    "og:type": "article",
    "og:locale": "en_US"
  },
  "twitter_tags": {
    "twitter:card": "summary_large_image",
    "twitter:title": "Optimized Title",
    "twitter:description": "Optimized description"
  }
}
```

---

### 5. Generate Keywords
```
POST /api/v1/keywords/generate
```

**Description:** Generate semantic keywords for content.

**Request Body:**
```json
{
  "content": "Your page content here...",
  "language": "en",
  "num_keywords": 10
}
```

**Parameters:**
- `content` (string, required): Content for keyword generation
- `language` (string, optional): Content language ("en" or "ru"), default: "en"
- `num_keywords` (integer, optional): Number of keywords to generate, default: 10

**Response:**
```json
{
  "success": true,
  "keywords": {
    "primary_keywords": ["keyword1", "keyword2", "keyword3"],
    "secondary_keywords": ["keyword4", "keyword5", "keyword6"],
    "long_tail_keywords": ["keyword phrase 1", "keyword phrase 2"]
  },
  "competition": {
    "keyword1": "high",
    "keyword2": "medium",
    "keyword3": "low"
  }
}
```

---

### 6. Get Recommendations
```
POST /api/v1/recommendations
```

**Description:** Get SEO improvement recommendations.

**Request Body:**
```json
{
  "content": "Your page content here...",
  "current_meta": {
    "title": "Current Title",
    "description": "Current Description"
  },
  "language": "en"
}
```

**Parameters:**
- `content` (string, required): Page content
- `current_meta` (object, optional): Current meta tags
- `language` (string, optional): Content language ("en" or "ru"), default: "en"

**Response:**
```json
{
  "success": true,
  "recommendations": {
    "priority_issues": [
      {
        "issue": "Title too long",
        "severity": "high",
        "solution": "Reduce title length to 50-60 characters"
      }
    ],
    "optimization_score": 75,
    "quick_wins": [
      "Add internal links",
      "Optimize meta description"
    ],
    "long_term_improvements": [
      "Create more quality content",
      "Build backlinks"
    ]
  }
}
```

---

### 7. Full Optimization
```
POST /api/v1/optimize/full
```

**Description:** Run complete SEO optimization (combines all features).

**Request Body:**
```json
{
  "content": "Your page content here...",
  "title": "Your Page Title",
  "description": "Your page description",
  "language": "en"
}
```

**Parameters:**
- `content` (string, required): Page content
- `title` (string, required): Page title
- `description` (string, required): Page description
- `language` (string, optional): Content language ("en" or "ru"), default: "en"

**Response:**
```json
{
  "success": true,
  "content_analysis": {
    "success": true,
    "basic_analysis": {...},
    "ai_analysis": {...},
    "language": "en"
  },
  "meta_tags": {
    "success": true,
    "optimized_meta": {...},
    "validation": {...},
    "og_tags": {...},
    "twitter_tags": {...}
  },
  "keywords": {
    "success": true,
    "keywords": {...},
    "competition": {...}
  },
  "recommendations": {
    "success": true,
    "recommendations": {...}
  },
  "overall_score": 82.5,
  "summary": {
    "issues_fixed": ["Title tag optimized"],
    "improvements_made": ["Generated 10 primary keywords"],
    "priority_actions": ["Improve content readability"]
  }
}
```

---

### 8. Cache Statistics
```
GET /api/v1/cache/stats
```

**Description:** Get cache statistics.

**Response:**
```json
{
  "success": true,
  "stats": {
    "size": 50,
    "max_size": 1000,
    "ttl": 3600
  }
}
```

---

### 9. Clear Cache
```
DELETE /api/v1/cache
```

**Description:** Clear the application cache.

**Response:**
```json
{
  "success": true,
  "message": "Cache cleared successfully"
}
```

---

### 10. Get Configuration
```
GET /api/v1/config
```

**Description:** Get current configuration (sensitive data redacted).

**Response:**
```json
{
  "openai": {
    "api_key": "***REDACTED***",
    "model": "gpt-4o",
    "temperature": 0.7,
    "max_tokens": 2000
  },
  "crewai": {
    "verbose": true,
    "process": "sequential"
  },
  "seo": {
    "min_keyword_density": 0.02,
    "max_keyword_density": 0.05,
    "optimal_title_length": 60,
    "optimal_description_length": 160,
    "max_header_levels": 6
  },
  "cache": {
    "enabled": true,
    "ttl": 3600,
    "backend": "memory"
  },
  "languages": ["ru", "en"]
}
```

---

## Error Responses

All endpoints may return error responses:

```json
{
  "detail": "Error message describing what went wrong"
}
```

Common HTTP status codes:
- `200` - Success
- `400` - Bad Request (invalid input)
- `500` - Internal Server Error

---

## Rate Limiting

The following endpoints are rate-limited to 10 requests per second:
- `/api/v1/optimize/full`
- `/api/v1/keywords/generate`
- `/api/v1/analyze/content`
- `/api/v1/recommendations`

Burst limit: 20 requests

---

## Authentication

Currently, the API does not require authentication. For production use, consider adding:
- API key authentication
- OAuth2
- JWT tokens

---

## Nginx Configuration

The Nginx configuration file is located at `nginx/nginx.conf`.

Key features:
- Gzip compression
- Security headers
- Rate limiting
- CORS support
- Timeout configuration (120s)

---

## Example Usage

### cURL Examples

**Analyze Content:**
```bash
curl -X POST http://your-domain.com/api/v1/analyze/content \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Your page content here...",
    "language": "en"
  }'
```

**Full Optimization:**
```bash
curl -X POST http://your-domain.com/api/v1/optimize/full \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Your page content here...",
    "title": "Your Page Title",
    "description": "Your page description",
    "language": "en"
  }'
```

### Python Example

```python
import requests

base_url = "http://your-domain.com/api/v1"

# Full optimization
response = requests.post(
    f"{base_url}/optimize/full",
    json={
        "content": "Your page content here...",
        "title": "Your Page Title",
        "description": "Your page description",
        "language": "en"
    }
)

result = response.json()
print(f"Overall Score: {result['overall_score']}")
```

---

## Support

For issues or questions, please refer to the project documentation or contact the development team.
