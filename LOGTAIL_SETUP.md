# Better Stack LogTail Integration

This project now includes integration with Better Stack LogTail for centralized log management.

## What is Better Stack?

Better Stack (formerly LogTail) is a modern log management platform that provides:
- Real-time log streaming and live tail
- Structured log search and filtering
- Custom dashboards and alerts
- AI-powered log analysis

## Setup Instructions

### 1. Get Your Source Token

1. Go to [Better Stack](https://betterstack.com/logs)
2. Sign up or log in to your account
3. Create a new source (select "Python" as the platform)
4. Copy the **Source Token** from the source settings

### 2. Configure Environment Variables

Create a `.env` file in the project root or update your existing `.env` file:

```bash
# Copy the example file
cp .env.example .env

# Edit the .env file and add your LogTail source token
LOGTAIL_SOURCE_TOKEN=your_actual_source_token_here
LOGTAIL_INGEST_HOST=in.logs.betterstack.com
```

### 3. Update Docker Compose

The `docker-compose-hub.yml` already includes the env_file configuration:

```yaml
services:
  seo-tool:
    env_file:
      - .env
```

### 4. Test Locally (Optional)

To test LogTail integration before deploying:

```bash
# Install dependencies locally
pip install -r requirements.txt

# Set environment variables
export LOGTAIL_SOURCE_TOKEN=your_token_here
export OPENAI_API_KEY=your_openai_key

# Run the application
python main.py
```

You should see logs appearing in the Better Stack dashboard under "Live tail".

### 5. Deploy with LogTail

The integration is automatic when you deploy with Docker. Make sure:

1. The `.env` file exists on the server with your LogTail source token
2. The environment variables are properly configured

Then deploy as usual:

```bash
# Build and push to Docker Hub
./docker-build.bat
./build-push.bat

# Deploy to remote server
./deploy-hub.bat
```

## How It Works

The integration uses the `logtail-python` library to send logs to Better Stack:

- **Console logs**: Displayed in Docker container output
- **File logs**: Stored in `logs/seo_tool.log` inside the container
- **LogTail logs**: Sent to Better Stack for centralized management

All three outputs are enabled simultaneously.

## Viewing Logs

### In Better Stack Dashboard

1. Go to [Better Stack](https://betterstack.com/logs)
2. Select your source
3. Click "Live tail" to see real-time logs
4. Use filters to search and analyze logs

### In Docker Container

```bash
# View logs from running container
docker logs crewai-seo-tool

# Follow logs in real-time
docker logs -f crewai-seo-tool
```

### On the Server

```bash
# View nginx logs
docker logs crewai-nginx

# View application logs
docker logs crewai-seo-tool
```

## Structured Logging

You can send structured data with your logs:

```python
logger.info("User action", extra={
    'user_id': 123,
    'action': 'seo_analysis',
    'url': 'https://example.com'
})
```

This structured data will be searchable in Better Stack.

## Troubleshooting

### Logs not appearing in Better Stack

1. Verify `LOGTAIL_SOURCE_TOKEN` is set correctly
2. Check that the `logtail-python` package is installed (`pip list | grep logtail`)
3. Look for warning messages in the logs about LogTail setup
4. Ensure your Better Stack account is active

### Application won't start

If the application fails to start due to LogTail:

- The integration gracefully degrades if LogTail setup fails
- Application continues with console and file logging
- Check logs for specific error messages

## Additional Resources

- [Better Stack Python Documentation](https://betterstack.com/docs/logs/python)
- [logtail-python GitHub Repository](https://github.com/betterstack/logtail-python)
- [Better Stack Pricing](https://betterstack.com/pricing)

## Notes

- LogTail integration can be disabled by setting `logtail.enabled: false` in `config.yaml`
- The integration is optional - the app works fine without it
- LogTail requires Python 3.7 or higher
