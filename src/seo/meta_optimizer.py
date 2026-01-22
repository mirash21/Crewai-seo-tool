"""
Meta tags optimizer module
"""

import json
import re
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)


class MetaOptimizer:
    """Optimize meta tags for SEO"""
    
    def __init__(self, openai_client, config: Dict[str, Any]):
        self.openai_client = openai_client
        self.config = config
    
    async def generate_meta_tags(
        self,
        title: str,
        description: str,
        language: str = "en"
    ) -> Dict[str, Any]:
        """Generate optimized meta tags using AI"""
        
        try:
            response = await self.openai_client.generate_meta_tags(
                title=title,
                description=description,
                language=language
            )
            
            content_text = response['choices'][0]['message']['content']
            
            # Parse JSON from response
            json_match = re.search(r'\{[\s\S]*\}', content_text)
            if json_match:
                meta_data = json.loads(json_match.group())
                
                logger.info("Generated optimized meta tags")
                return meta_data
            else:
                logger.warning("Could not parse JSON from response")
                return self._fallback_meta_generation(title, description)
        
        except Exception as e:
            logger.error(f"Error generating meta tags: {str(e)}")
            return self._fallback_meta_generation(title, description)
    
    def _fallback_meta_generation(
        self,
        title: str,
        description: str
    ) -> Dict[str, Any]:
        """Fallback meta tag generation"""
        
        optimal_title_len = self.config.get('optimal_title_length', 60)
        optimal_desc_len = self.config.get('optimal_description_length', 160)
        
        # Truncate if needed
        optimized_title = title[:optimal_title_len] if len(title) > optimal_title_len else title
        optimized_desc = description[:optimal_desc_len] if len(description) > optimal_desc_len else description
        
        return {
            "title": optimized_title,
            "description": optimized_desc,
            "keywords": self._extract_keywords(title + " " + description)
        }
    
    def _extract_keywords(self, text: str) -> list:
        """Extract simple keywords from text"""
        words = re.findall(r'\b\w+\b', text.lower())
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with'}
        
        keywords = [word for word in words if word not in stop_words and len(word) > 3]
        return list(set(keywords))[:5]
    
    def validate_meta_tags(
        self,
        title: str,
        description: str
    ) -> Dict[str, Any]:
        """Validate meta tags against SEO best practices"""
        
        optimal_title_len = self.config.get('optimal_title_length', 60)
        optimal_desc_len = self.config.get('optimal_description_length', 160)
        
        validation = {
            "title": {
                "is_valid": True,
                "warnings": [],
                "suggestions": []
            },
            "description": {
                "is_valid": True,
                "warnings": [],
                "suggestions": []
            }
        }
        
        # Validate title
        if len(title) == 0:
            validation["title"]["is_valid"] = False
            validation["title"]["warnings"].append("Title is empty")
        elif len(title) < 30:
            validation["title"]["warnings"].append("Title is too short (less than 30 characters)")
        elif len(title) > optimal_title_len * 1.2:
            validation["title"]["warnings"].append(f"Title is too long (greater than {optimal_title_len * 1.2} characters)")
            validation["title"]["suggestions"].append(f"Consider reducing title length to around {optimal_title_len} characters")
        
        # Validate description
        if len(description) == 0:
            validation["description"]["is_valid"] = False
            validation["description"]["warnings"].append("Description is empty")
        elif len(description) < 120:
            validation["description"]["warnings"].append("Description is too short (less than 120 characters)")
        elif len(description) > optimal_desc_len * 1.2:
            validation["description"]["warnings"].append(f"Description is too long (greater than {optimal_desc_len * 1.2} characters)")
            validation["description"]["suggestions"].append(f"Consider reducing description length to around {optimal_desc_len} characters")
        
        # Check for keywords in meta tags
        validation["title"]["has_primary_keyword"] = self._has_primary_keyword(title)
        validation["description"]["has_primary_keyword"] = self._has_primary_keyword(description)
        
        return validation
    
    def _has_primary_keyword(self, text: str) -> bool:
        """Check if text contains primary keywords (simplified check)"""
        # In a real implementation, this would check against known keywords
        return len(text) > 0
    
    def generate_og_tags(self, meta_data: Dict[str, Any]) -> Dict[str, str]:
        """Generate Open Graph tags"""
        
        og_tags = {
            "og:title": meta_data.get("title", ""),
            "og:description": meta_data.get("description", ""),
            "og:type": "article",
            "og:locale": "en_US"
        }
        
        return og_tags
    
    def generate_twitter_card(self, meta_data: Dict[str, Any]) -> Dict[str, str]:
        """Generate Twitter Card tags"""
        
        twitter_tags = {
            "twitter:card": "summary_large_image",
            "twitter:title": meta_data.get("title", ""),
            "twitter:description": meta_data.get("description", "")
        }
        
        return twitter_tags
