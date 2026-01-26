"""
Main entry point for SEO Tool
"""

import asyncio
import os
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.config.config_loader import ConfigLoader
from src.utils.logger import setup_logger, get_logger
from src.api.fastapi_app import start_server


def main():
    """Main entry point"""
    
    # Load configuration
    try:
        config_loader = ConfigLoader()
        logtail_config = config_loader.logging.get('logtail', {})
        logger = setup_logger(
            name="seo_tool",
            log_file=config_loader.logging.get('file'),
            level=config_loader.logging.get('level'),
            format_str=config_loader.logging.get('format'),
            enable_logtail=logtail_config.get('enabled', True)
        )
        
        logger.info("=" * 60)
        logger.info("SEO Tool Starting...")
        logger.info("=" * 60)
        
        # Check OpenAI API key
        if not os.getenv('OPENAI_API_KEY') and config_loader.openai.get('api_key', '').startswith('${'):
            logger.error("OPENAI_API_KEY environment variable not set!")
            logger.error("Please set it using: set OPENAI_API_KEY=your_key_here")
            sys.exit(1)
        
        logger.info("Configuration loaded successfully")
        logger.info(f"OpenAI Model: {config_loader.openai.get('model')}")
        logger.info(f"Supported Languages: {config_loader.languages}")
        logger.info(f"Cache Enabled: {config_loader.cache.get('enabled')}")
        
        # Start server
        host = os.getenv('HOST', '0.0.0.0')
        port = int(os.getenv('PORT', 8000))
        
        logger.info(f"Starting server on {host}:{port}")
        logger.info("API Documentation: http://localhost:8000/docs")
        logger.info("=" * 60)
        
        start_server(host=host, port=port)
    
    except Exception as e:
        logger.error(f"Failed to start SEO Tool: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
