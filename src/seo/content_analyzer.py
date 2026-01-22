"""
Content analyzer module
"""

import re
from typing import Dict, Any, List
import logging
from langdetect import detect, LangDetectException

logger = logging.getLogger(__name__)


class ContentAnalyzer:
    """Analyze content for SEO metrics"""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
    
    def analyze(self, content: str) -> Dict[str, Any]:
        """Perform basic content analysis"""
        
        result = {
            "word_count": self._count_words(content),
            "sentence_count": self._count_sentences(content),
            "paragraph_count": self._count_paragraphs(content),
            "avg_word_length": self._avg_word_length(content),
            "avg_sentence_length": self._avg_sentence_length(content),
            "readability_score": self._calculate_readability(content),
            "header_structure": self._analyze_headers(content),
            "language": self._detect_language(content),
            "internal_links": self._count_links(content),
            "external_links": self._count_links(content, internal=False)
        }
        
        logger.info(f"Content analysis completed: {result['word_count']} words")
        return result
    
    def _count_words(self, content: str) -> int:
        """Count words in content"""
        words = re.findall(r'\b\w+\b', content)
        return len(words)
    
    def _count_sentences(self, content: str) -> int:
        """Count sentences in content"""
        sentences = re.split(r'[.!?]+', content)
        return len([s for s in sentences if s.strip()])
    
    def _count_paragraphs(self, content: str) -> int:
        """Count paragraphs in content"""
        paragraphs = content.split('\n\n')
        return len([p for p in paragraphs if p.strip()])
    
    def _avg_word_length(self, content: str) -> float:
        """Calculate average word length"""
        words = re.findall(r'\b\w+\b', content)
        if not words:
            return 0
        total_chars = sum(len(word) for word in words)
        return round(total_chars / len(words), 2)
    
    def _avg_sentence_length(self, content: str) -> float:
        """Calculate average sentence length"""
        sentences = re.split(r'[.!?]+', content)
        sentences = [s for s in sentences if s.strip()]
        if not sentences:
            return 0
        words = sum(len(re.findall(r'\b\w+\b', s)) for s in sentences)
        return round(words / len(sentences), 2)
    
    def _calculate_readability(self, content: str) -> float:
        """Calculate readability score (simplified Flesch)"""
        sentences = self._count_sentences(content)
        words = self._count_words(content)
        
        if sentences == 0 or words == 0:
            return 0
        
        # Simplified readability score
        avg_sentence_length = words / sentences
        avg_syllables = self._estimate_syllables(content) / words
        
        score = 206.835 - (1.015 * avg_sentence_length) - (84.6 * avg_syllables)
        return max(0, min(100, round(score, 2)))
    
    def _estimate_syllables(self, content: str) -> int:
        """Estimate syllable count (simplified)"""
        vowels = 'aeiouyAEIOUYаиоуыэеёюяАИОУЫЭЕЁЮЯ'
        count = 0
        prev_is_vowel = False
        
        for char in content:
            is_vowel = char in vowels
            if is_vowel and not prev_is_vowel:
                count += 1
            prev_is_vowel = is_vowel
        
        return count
    
    def _analyze_headers(self, content: str) -> Dict[str, int]:
        """Analyze header structure"""
        headers = {
            "h1": len(re.findall(r'#+\s*\*\*([^*]+)\*\*', content)) + 
                   len(re.findall(r'<h1[^>]*>(.*?)</h1>', content, re.IGNORECASE)),
            "h2": len(re.findall(r'##+\s*\*\*([^*]+)\*\*', content)) + 
                   len(re.findall(r'<h2[^>]*>(.*?)</h2>', content, re.IGNORECASE)),
            "h3": len(re.findall(r'###+\s*\*\*([^*]+)\*\*', content)) + 
                   len(re.findall(r'<h3[^>]*>(.*?)</h3>', content, re.IGNORECASE))
        }
        return headers
    
    def _detect_language(self, content: str) -> str:
        """Detect content language"""
        try:
            lang = detect(content[:500])
            return 'ru' if lang == 'ru' else 'en'
        except LangDetectException:
            return 'en'
    
    def _count_links(self, content: str, internal: bool = True) -> int:
        """Count internal/external links"""
        if internal:
            # Simple check for relative links
            pattern = r'\[([^\]]+)\]\((?!http)([^\)]+)\)'
        else:
            # External links
            pattern = r'\[([^\]]+)\]\((http[s]?://[^\)]+)\)'
        
        return len(re.findall(pattern, content))
    
    def check_keyword_density(
        self,
        content: str,
        keywords: List[str]
    ) -> Dict[str, float]:
        """Check keyword density"""
        words = re.findall(r'\b\w+\b', content.lower())
        total_words = len(words)
        
        if total_words == 0:
            return {}
        
        density = {}
        for keyword in keywords:
            keyword_lower = keyword.lower()
            count = sum(1 for word in words if keyword_lower in word)
            density[keyword] = round((count / total_words) * 100, 2)
        
        return density
    
    def analyze_meta_tags(
        self,
        title: str,
        description: str
    ) -> Dict[str, Any]:
        """Analyze meta tags"""
        optimal_title_len = self.config.get('optimal_title_length', 60)
        optimal_desc_len = self.config.get('optimal_description_length', 160)
        
        title_score = self._calculate_meta_score(len(title), optimal_title_len)
        desc_score = self._calculate_meta_score(len(description), optimal_desc_len)
        
        return {
            "title": {
                "length": len(title),
                "optimal_length": optimal_title_len,
                "score": title_score,
                "status": "optimal" if title_score > 80 else "needs_improvement"
            },
            "description": {
                "length": len(description),
                "optimal_length": optimal_desc_len,
                "score": desc_score,
                "status": "optimal" if desc_score > 80 else "needs_improvement"
            }
        }
    
    def _calculate_meta_score(self, actual: int, optimal: int) -> int:
        """Calculate meta tag score"""
        if actual == 0:
            return 0
        
        ratio = optimal / actual
        if 0.9 <= ratio <= 1.1:
            return 100
        elif 0.8 <= ratio <= 1.2:
            return 80
        elif 0.7 <= ratio <= 1.3:
            return 60
        elif 0.5 <= ratio <= 1.5:
            return 40
        else:
            return 20
