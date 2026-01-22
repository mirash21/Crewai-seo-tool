"""
Configuration loader for SEO Tool
"""

import os
import yaml
from typing import Dict, Any
from pathlib import Path


class ConfigLoader:
    """Load and manage configuration from YAML file"""
    
    def __init__(self, config_path: str = "config.yaml"):
        self.config_path = Path(config_path)
        self._config: Dict[str, Any] = {}
        self.load_config()
    
    def load_config(self) -> None:
        """Load configuration from YAML file"""
        if not self.config_path.exists():
            raise FileNotFoundError(f"Config file not found: {self.config_path}")
        
        # Load .env file if exists
        self._load_dotenv()
        
        with open(self.config_path, 'r', encoding='utf-8') as f:
            self._config = yaml.safe_load(f)
        
        # Replace environment variables
        self._replace_env_vars()
    
    def _load_dotenv(self) -> None:
        """Load environment variables from .env file"""
        env_path = Path('.env')
        if env_path.exists():
            with open(env_path, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#') and '=' in line:
                        key, value = line.split('=', 1)
                        os.environ[key.strip()] = value.strip()
    
    def _replace_env_vars(self) -> None:
        """Replace ${VAR} patterns with environment variables"""
        
        def replace_in_dict(d: Dict[str, Any]) -> Dict[str, Any]:
            result = {}
            for key, value in d.items():
                if isinstance(value, dict):
                    result[key] = replace_in_dict(value)
                elif isinstance(value, str) and value.startswith('${') and value.endswith('}'):
                    env_var = value[2:-1]
                    result[key] = os.getenv(env_var, value)
                else:
                    result[key] = value
            return result
        
        self._config = replace_in_dict(self._config)
    
    @property
    def config(self) -> Dict[str, Any]:
        """Get full configuration dictionary"""
        return self._config
    
    @property
    def openai(self) -> Dict[str, Any]:
        """Get OpenAI configuration"""
        return self._config.get('openai', {})
    
    @property
    def crewai(self) -> Dict[str, Any]:
        """Get CrewAI configuration"""
        return self._config.get('crewai', {})
    
    @property
    def seo(self) -> Dict[str, Any]:
        """Get SEO configuration"""
        return self._config.get('seo', {})
    
    @property
    def cache(self) -> Dict[str, Any]:
        """Get cache configuration"""
        return self._config.get('cache', {})
    
    @property
    def logging(self) -> Dict[str, Any]:
        """Get logging configuration"""
        return self._config.get('logging', {})
    
    @property
    def languages(self) -> list:
        """Get supported languages"""
        return self._config.get('languages', ['en'])
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value by key path"""
        keys = key.split('.')
        value = self._config
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        return value
