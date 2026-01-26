# Docker Hub Deployment

## Quick Start

### Pull and Run
```bash
docker pull mirash2008/crewai-seo-tool:latest
docker run -d -p 8000:8000 --env-file .env mirash2008/crewai-seo-tool:latest
```

### With Docker Compose
```yaml
version: '3.8'
services:
  seo-tool:
    image: mirash2008/crewai-seo-tool:latest
    container_name: crewai-seo-tool
    ports:
      - "8000:8000"
    env_file:
      - .env
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
```

## Environment Variables

Required variables (create `.env` file):
```
OPENAI_API_KEY=your-openai-api-key
OPENAI_API_BASE=https://api.openai.com/v1  # or proxy URL
```

Optional variables:
```
PROXY=http://proxy-server:port
CACHE_TTL=3600
MAX_CACHE_SIZE=100
```

## Health Check

The container includes a health check:
```bash
curl http://localhost:8000/health
```

Response:
```json
{"status": "healthy", "timestamp": "2026-01-22T19:00:00Z"}
```

## Available Tags

- `latest` - Latest stable release
- `v1.0.0` - Specific version
- `main` - Development branch

## Architecture

### Multi-stage Build
1. **Builder stage**: Installs dependencies with gcc
2. **Runtime stage**: Minimal runtime with only required packages

### Security
- Runs as non-root user (appuser)
- Minimal attack surface
- Health checks enabled

## Build Locally

```bash
# Build
docker build -t crewai-seo-tool .

# Run
docker run -d -p 8000:8000 --env-file .env crewai-seo-tool
```

## Troubleshooting

### Container won't start
```bash
docker logs crewai-seo-tool
```

### Check health status
```bash
docker inspect crewai-seo-tool --format='{{.State.Health.Status}}'
```

### Access container shell
```bash
docker exec -it crewai-seo-tool /bin/bash
```

## Support

For issues and questions:
- GitHub: https://github.com/mirash21/Crewai-seo-tool
- Docker Hub: https://hub.docker.com/r/mirash2008/crewai-seo-tool
