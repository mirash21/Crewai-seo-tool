"""
Cache manager for API requests
"""

import hashlib
import json
from typing import Any, Optional
from cachetools import TTLCache
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class CacheManager:
    """Cache manager with TTL support"""
    
    def __init__(self, ttl: int = 3600, max_size: int = 1000):
        self.cache = TTLCache(maxsize=max_size, ttl=ttl)
        self.ttl = ttl
    
    def _generate_key(self, data: dict) -> str:
        """Generate cache key from data"""
        data_str = json.dumps(data, sort_keys=True)
        return hashlib.sha256(data_str.encode()).hexdigest()
    
    def get(self, key_data: dict) -> Optional[Any]:
        """Get cached value"""
        key = self._generate_key(key_data)
        if key in self.cache:
            logger.debug(f"Cache hit for key: {key[:16]}...")
            return self.cache[key]
        logger.debug(f"Cache miss for key: {key[:16]}...")
        return None
    
    def set(self, key_data: dict, value: Any) -> None:
        """Set cached value"""
        key = self._generate_key(key_data)
        self.cache[key] = value
        logger.debug(f"Cached value for key: {key[:16]}...")
    
    def clear(self) -> None:
        """Clear all cache"""
        self.cache.clear()
        logger.info("Cache cleared")
    
    def get_stats(self) -> dict:
        """Get cache statistics"""
        return {
            "size": len(self.cache),
            "max_size": self.cache.maxsize,
            "ttl": self.ttl
        }


# Global cache instance
_cache_manager: Optional[CacheManager] = None


def get_cache_manager(ttl: int = 3600, max_size: int = 1000) -> CacheManager:
    """Get or create cache manager instance"""
    global _cache_manager
    if _cache_manager is None:
        _cache_manager = CacheManager(ttl=ttl, max_size=max_size)
    return _cache_manager
