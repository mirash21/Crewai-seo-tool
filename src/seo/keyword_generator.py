"""
Keyword generator module
"""

import json
import re
from typing import Dict, Any, List
import logging

logger = logging.getLogger(__name__)


class KeywordGenerator:
    """Generate and analyze keywords"""
    
    def __init__(self, openai_client, config: Dict[str, Any]):
        self.openai_client = openai_client
        self.config = config
    
    async def generate_keywords(
        self,
        content: str,
        language: str = "en",
        num_keywords: int = 10
    ) -> Dict[str, Any]:
        """Generate semantic keywords using AI"""
        
        try:
            response = await self.openai_client.generate_keywords(
                content=content,
                language=language,
                num_keywords=num_keywords
            )
            
            content_text = response['choices'][0]['message']['content']
            
            # Parse JSON from response
            json_match = re.search(r'\{[\s\S]*\}', content_text)
            if json_match:
                keywords_data = json.loads(json_match.group())
                
                logger.info(f"Generated {len(keywords_data.get('primary_keywords', []))} primary keywords")
                return keywords_data
            else:
                logger.warning("Could not parse JSON from response")
                return {"primary_keywords": [], "secondary_keywords": [], "long_tail_keywords": []}
        
        except Exception as e:
            logger.error(f"Error generating keywords: {str(e)}")
            return {"primary_keywords": [], "secondary_keywords": [], "long_tail_keywords": []}
    
    def extract_keywords_from_text(self, text: str, top_n: int = 10) -> List[str]:
        """Extract keywords using simple frequency analysis"""
        # Remove common stop words (simplified)
        stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'been',
            'и', 'в', 'на', 'с', 'по', 'к', 'от', 'для', 'что', 'это', 'как'
        }
        
        # Extract words
        words = re.findall(r'\b\w+\b', text.lower())
        
        # Filter stop words and short words
        filtered_words = [
            word for word in words
            if word not in stop_words and len(word) > 3
        ]
        
        # Count frequency
        word_freq = {}
        for word in filtered_words:
            word_freq[word] = word_freq.get(word, 0) + 1
        
        # Sort by frequency
        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        
        return [word for word, _ in sorted_words[:top_n]]
    
    def generate_long_tail_keywords(
        self,
        primary_keywords: List[str],
        language: str = "en"
    ) -> List[str]:
        """Generate long-tail keyword variations"""
        
        templates = {
            "en": [
                "best {keyword}",
                "how to {keyword}",
                "{keyword} for beginners",
                "{keyword} guide",
                "top {keyword}",
                "{keyword} tips"
            ],
            "ru": [
                "лучший {keyword}",
                "как {keyword}",
                "{keyword} для начинающих",
                "гид по {keyword}",
                "топ {keyword}",
                "советы по {keyword}"
            ]
        }
        
        long_tail = []
        lang_templates = templates.get(language, templates["en"])
        
        for keyword in primary_keywords[:5]:
            for template in lang_templates:
                long_tail.append(template.format(keyword=keyword))
        
        return long_tail
    
    def analyze_keyword_competition(self, keywords: List[str]) -> Dict[str, str]:
        """Analyze keyword competition (simplified)"""
        
        competition = {}
        for keyword in keywords:
            # Simplified competition based on keyword characteristics
            length = len(keyword.split())
            if length == 1:
                competition[keyword] = "high"
            elif length == 2:
                competition[keyword] = "medium"
            else:
                competition[keyword] = "low"
        
        return competition
