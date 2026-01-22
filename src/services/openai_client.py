"""
OpenAI API client with async support
"""

import asyncio
import aiohttp
from typing import Dict, Any, Optional
import logging
from langdetect import detect, LangDetectException
from ..utils.cache_manager import get_cache_manager

logger = logging.getLogger(__name__)


class OpenAIClient:
    """Async OpenAI API client"""
    
    def __init__(
        self,
        api_key: str,
        model: str = "gpt-4o",
        temperature: float = 0.7,
        max_tokens: int = 2000,
        use_cache: bool = True,
        proxy: Optional[str] = None,
        base_url: Optional[str] = None
    ):
        self.api_key = api_key
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.use_cache = use_cache
        self.cache = get_cache_manager() if use_cache else None
        
        # Use custom base_url from config or default to OpenAI
        if base_url:
            self.base_url = base_url.rstrip('/') + "/chat/completions"
        else:
            self.base_url = "https://api.openai.com/v1/chat/completions"
        
        self.proxy = proxy
        logger.info(f"Using OpenAI API base URL: {self.base_url}")
    
    def _detect_language(self, text: str) -> str:
        """Detect content language"""
        try:
            lang = detect(text)
            return 'ru' if lang == 'ru' else 'en'
        except LangDetectException:
            return 'en'
    
    async def generate_completion(
        self,
        messages: list,
        **kwargs
    ) -> Dict[str, Any]:
        """Generate completion with caching and error handling"""
        
        cache_key = {
            "model": self.model,
            "messages": messages,
            "temperature": kwargs.get('temperature', self.temperature),
            "max_tokens": kwargs.get('max_tokens', self.max_tokens)
        }
        
        # Try cache first
        if self.cache:
            cached = self.cache.get(cache_key)
            if cached:
                logger.info("Returning cached response")
                return cached
        
        # Make API request
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": kwargs.get('model', self.model),
            "messages": messages,
            "temperature": kwargs.get('temperature', self.temperature),
            "max_tokens": kwargs.get('max_tokens', self.max_tokens)
        }
        
        try:
            connector = None
            if self.proxy:
                connector = aiohttp.TCPConnector()
            
            async with aiohttp.ClientSession(connector=connector) as session:
                kwargs = {
                    "headers": headers,
                    "json": payload,
                    "timeout": aiohttp.ClientTimeout(total=60)
                }
                
                if self.proxy:
                    kwargs["proxy"] = self.proxy
                
                async with session.post(self.base_url, **kwargs) as response:
                    if response.status != 200:
                        error_text = await response.text()
                        raise Exception(f"API Error {response.status}: {error_text}")
                    
                    result = await response.json()
                    
                    # Cache the response
                    if self.cache:
                        self.cache.set(cache_key, result)
                    
                    return result
        
        except asyncio.TimeoutError:
            logger.error("Request timeout")
            raise Exception("Request timeout: OpenAI API took too long to respond")
        
        except aiohttp.ClientError as e:
            logger.error(f"HTTP client error: {str(e)}")
            raise Exception(f"HTTP client error: {str(e)}")
        
        except Exception as e:
            logger.error(f"Unexpected error: {str(e)}")
            raise
    
    async def analyze_content(self, content: str, language: str = "en") -> Dict[str, Any]:
        """Analyze content for SEO"""
        
        lang = self._detect_language(content)
        lang_code = 'ru' if lang == 'ru' else 'en'
        
        system_prompt = {
            "ru": "Ты эксперт по SEO-анализу. Проанализируй контент и предоставь рекомендации по оптимизации.",
            "en": "You are an SEO analysis expert. Analyze the content and provide optimization recommendations."
        }
        
        user_prompt = {
            "ru": f"""Проанализируй следующий контент для SEO:

{content[:3000]}

Предоставь анализ в формате JSON:
{{
    "readability_score": 0-100,
    "keyword_density": {{"keyword": density}},
    "header_structure": {{"h1": count, "h2": count, ...}},
    "issues": ["issue1", "issue2"],
    "recommendations": ["rec1", "rec2"]
}}""",
            "en": f"""Analyze the following content for SEO:

{content[:3000]}

Provide analysis in JSON format:
{{
    "readability_score": 0-100,
    "keyword_density": {{"keyword": density}},
    "header_structure": {{"h1": count, "h2": count, ...}},
    "issues": ["issue1", "issue2"],
    "recommendations": ["rec1", "rec2"]
}}"""
        }
        
        messages = [
            {"role": "system", "content": system_prompt[lang_code]},
            {"role": "user", "content": user_prompt[lang_code]}
        ]
        
        response = await self.generate_completion(messages)
        return response
    
    async def generate_meta_tags(
        self,
        title: str,
        description: str,
        language: str = "en"
    ) -> Dict[str, Any]:
        """Generate optimized meta tags"""
        
        lang_code = language if language in ['ru', 'en'] else 'en'
        
        system_prompt = {
            "ru": "Ты эксперт по SEO и мета-тегам. Сгенерируй оптимизированные мета-теги.",
            "en": "You are an SEO and meta tags expert. Generate optimized meta tags."
        }
        
        user_prompt = {
            "ru": f"""На основе следующей информации сгенерируй оптимизированные SEO-мета-теги:

Заголовок: {title}
Описание: {description}

Верни результат в формате JSON:
{{
    "title": "оптимизированный заголовок (50-60 символов)",
    "description": "оптимизированное описание (150-160 символов)",
    "keywords": ["keyword1", "keyword2", ...]
}}""",
            "en": f"""Based on the following information, generate optimized SEO meta tags:

Title: {title}
Description: {description}

Return result in JSON format:
{{
    "title": "optimized title (50-60 characters)",
    "description": "optimized description (150-160 characters)",
    "keywords": ["keyword1", "keyword2", ...]
}}"""
        }
        
        messages = [
            {"role": "system", "content": system_prompt[lang_code]},
            {"role": "user", "content": user_prompt[lang_code]}
        ]
        
        response = await self.generate_completion(messages)
        return response
    
    async def generate_keywords(
        self,
        content: str,
        language: str = "en",
        num_keywords: int = 10
    ) -> Dict[str, Any]:
        """Generate semantic keywords"""
        
        lang = self._detect_language(content)
        lang_code = 'ru' if lang == 'ru' else 'en'
        
        system_prompt = {
            "ru": "Ты эксперт по SEO и семантическому ядру. Сгенерируй релевантные ключевые слова.",
            "en": "You are an SEO and semantic core expert. Generate relevant keywords."
        }
        
        user_prompt = {
            "ru": f"""На основе контента сгенерируй семантическое ядро из {num_keywords} ключевых слов:

{content[:3000]}

Верни результат в формате JSON:
{{
    "primary_keywords": ["keyword1", "keyword2", ...],
    "secondary_keywords": ["keyword3", "keyword4", ...],
    "long_tail_keywords": ["keyword phrase1", "keyword phrase2", ...]
}}""",
            "en": f"""Based on the content, generate a semantic core of {num_keywords} keywords:

{content[:3000]}

Return result in JSON format:
{{
    "primary_keywords": ["keyword1", "keyword2", ...],
    "secondary_keywords": ["keyword3", "keyword4", ...],
    "long_tail_keywords": ["keyword phrase1", "keyword phrase2", ...]
}}"""
        }
        
        messages = [
            {"role": "system", "content": system_prompt[lang_code]},
            {"role": "user", "content": user_prompt[lang_code]}
        ]
        
        response = await self.generate_completion(messages)
        return response
    
    async def get_recommendations(
        self,
        content: str,
        current_meta: Dict[str, str],
        language: str = "en"
    ) -> Dict[str, Any]:
        """Get SEO improvement recommendations"""
        
        lang = self._detect_language(content)
        lang_code = 'ru' if lang == 'ru' else 'en'
        
        system_prompt = {
            "ru": "Ты эксперт по SEO-оптимизации. Предоставь конкретные рекомендации по улучшению.",
            "en": "You are an SEO optimization expert. Provide specific improvement recommendations."
        }
        
        current_meta_str = f"Title: {current_meta.get('title', 'N/A')}\nDescription: {current_meta.get('description', 'N/A')}"
        
        user_prompt = {
            "ru": f"""Проанализируй контент и текущие мета-теги, затем предоставь рекомендации:

{current_meta_str}

Контент:
{content[:3000]}

Верни результат в формате JSON:
{{
    "priority_issues": [
        {{"issue": "description", "severity": "high/medium/low", "solution": "solution"}}
    ],
    "optimization_score": 0-100,
    "quick_wins": ["action1", "action2", ...],
    "long_term_improvements": ["improvement1", "improvement2", ...]
}}""",
            "en": f"""Analyze the content and current meta tags, then provide recommendations:

{current_meta_str}

Content:
{content[:3000]}

Return result in JSON format:
{{
    "priority_issues": [
        {{"issue": "description", "severity": "high/medium/low", "solution": "solution"}}
    ],
    "optimization_score": 0-100,
    "quick_wins": ["action1", "action2", ...],
    "long_term_improvements": ["improvement1", "improvement2", ...]
}}"""
        }
        
        messages = [
            {"role": "system", "content": system_prompt[lang_code]},
            {"role": "user", "content": user_prompt[lang_code]}
        ]
        
        response = await self.generate_completion(messages)
        return response
