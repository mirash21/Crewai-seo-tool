"""
SEO Service - Main service for SEO operations
"""

import asyncio
from typing import Dict, Any, Optional
import logging

from ..services.openai_client import OpenAIClient
from ..seo.content_analyzer import ContentAnalyzer
from ..seo.keyword_generator import KeywordGenerator
from ..seo.meta_optimizer import MetaOptimizer
from ..seo.crew import SEOCrew
from ..utils.cache_manager import get_cache_manager

logger = logging.getLogger(__name__)


class SEOService:
    """Main SEO service"""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        
        # Initialize OpenAI client
        openai_config = config.get('openai', {})
        
        # Check for custom API base URL from environment
        import os
        api_base = os.getenv('OPENAI_API_BASE') or openai_config.get('base_url')
        
        self.openai_client = OpenAIClient(
            api_key=openai_config.get('api_key', ''),
            model=openai_config.get('model', 'gpt-4o'),
            temperature=openai_config.get('temperature', 0.7),
            max_tokens=openai_config.get('max_tokens', 2000),
            use_cache=config.get('cache', {}).get('enabled', True),
            proxy=openai_config.get('proxy'),
            base_url=api_base
        )
        
        # Initialize SEO modules
        seo_config = config.get('seo', {})
        self.content_analyzer = ContentAnalyzer(seo_config)
        self.keyword_generator = KeywordGenerator(self.openai_client, seo_config)
        self.meta_optimizer = MetaOptimizer(self.openai_client, seo_config)
        self.seo_crew = SEOCrew(self.openai_client, config)
        
        logger.info("SEO Service initialized successfully")
    
    async def analyze_content(
        self,
        content: str,
        language: str = "en"
    ) -> Dict[str, Any]:
        """Analyze content for SEO"""
        
        logger.info(f"Analyzing content ({len(content)} chars)")
        
        try:
            # Basic content analysis
            basic_analysis = self.content_analyzer.analyze(content)
            
            # AI-powered analysis
            ai_analysis = await self.openai_client.analyze_content(content, language)
            
            return {
                "success": True,
                "basic_analysis": basic_analysis,
                "ai_analysis": ai_analysis,
                "language": basic_analysis.get("language", "en")
            }
        
        except Exception as e:
            logger.error(f"Error analyzing content: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }
    
    async def generate_meta_tags(
        self,
        title: str,
        description: str,
        language: str = "en"
    ) -> Dict[str, Any]:
        """Generate optimized meta tags"""
        
        logger.info(f"Generating meta tags for: {title[:50]}...")
        
        try:
            optimized_meta = await self.meta_optimizer.generate_meta_tags(
                title=title,
                description=description,
                language=language
            )
            
            # Validate the generated meta tags
            validation = self.meta_optimizer.validate_meta_tags(
                title=optimized_meta.get("title", title),
                description=optimized_meta.get("description", description)
            )
            
            # Generate OG and Twitter tags
            og_tags = self.meta_optimizer.generate_og_tags(optimized_meta)
            twitter_tags = self.meta_optimizer.generate_twitter_card(optimized_meta)
            
            return {
                "success": True,
                "optimized_meta": optimized_meta,
                "validation": validation,
                "og_tags": og_tags,
                "twitter_tags": twitter_tags
            }
        
        except Exception as e:
            logger.error(f"Error generating meta tags: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }
    
    async def generate_keywords(
        self,
        content: str,
        language: str = "en",
        num_keywords: int = 10
    ) -> Dict[str, Any]:
        """Generate semantic keywords"""
        
        logger.info(f"Generating keywords ({num_keywords} requested)")
        
        try:
            keywords_data = await self.keyword_generator.generate_keywords(
                content=content,
                language=language,
                num_keywords=num_keywords
            )
            
            # Analyze keyword competition
            all_keywords = (
                keywords_data.get('primary_keywords', []) +
                keywords_data.get('secondary_keywords', []) +
                keywords_data.get('long_tail_keywords', [])
            )
            
            competition = self.keyword_generator.analyze_keyword_competition(all_keywords)
            
            return {
                "success": True,
                "keywords": keywords_data,
                "competition": competition
            }
        
        except Exception as e:
            logger.error(f"Error generating keywords: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }
    
    async def get_recommendations(
        self,
        content: str,
        current_meta: Dict[str, str],
        language: str = "en"
    ) -> Dict[str, Any]:
        """Get SEO improvement recommendations"""
        
        logger.info("Getting SEO recommendations")
        
        try:
            recommendations = await self.openai_client.get_recommendations(
                content=content,
                current_meta=current_meta,
                language=language
            )
            
            return {
                "success": True,
                "recommendations": recommendations
            }
        
        except Exception as e:
            logger.error(f"Error getting recommendations: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }
    
    async def full_optimization(
        self,
        content: str,
        title: str,
        description: str,
        language: str = "en"
    ) -> Dict[str, Any]:
        """Run full SEO optimization"""
        
        logger.info("Starting full SEO optimization")
        
        try:
            # Run all optimizations in parallel
            results = await asyncio.gather(
                self.analyze_content(content, language),
                self.generate_meta_tags(title, description, language),
                self.generate_keywords(content, language, 10),
                self.get_recommendations(content, {'title': title, 'description': description}, language)
            )
            
            content_analysis, meta_tags, keywords, recommendations = results
            
            # Calculate overall score
            optimization_score = self._calculate_overall_score(
                content_analysis,
                meta_tags,
                keywords
            )
            
            return {
                "success": True,
                "content_analysis": content_analysis,
                "meta_tags": meta_tags,
                "keywords": keywords,
                "recommendations": recommendations,
                "overall_score": optimization_score,
                "summary": self._generate_summary(content_analysis, meta_tags, keywords)
            }
        
        except Exception as e:
            logger.error(f"Error in full optimization: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }
    
    def _calculate_overall_score(
        self,
        content_analysis: Dict[str, Any],
        meta_tags: Dict[str, Any],
        keywords: Dict[str, Any]
    ) -> float:
        """Calculate overall SEO score"""
        
        score = 0
        
        # Content analysis score (30%)
        if content_analysis.get('success'):
            basic = content_analysis.get('basic_analysis', {})
            score += min(basic.get('readability_score', 0), 100) * 0.3
        
        # Meta tags score (30%)
        if meta_tags.get('success'):
            validation = meta_tags.get('validation', {})
            if validation.get('title', {}).get('is_valid'):
                score += 50 * 0.3
            if validation.get('description', {}).get('is_valid'):
                score += 50 * 0.3
        
        # Keywords score (20%)
        if keywords.get('success'):
            kw_data = keywords.get('keywords', {})
            num_keywords = len(kw_data.get('primary_keywords', []))
            score += min(num_keywords * 10, 100) * 0.2
        
        # Base score (20%)
        score += 20
        
        return round(min(score, 100), 2)
    
    def _generate_summary(
        self,
        content_analysis: Dict[str, Any],
        meta_tags: Dict[str, Any],
        keywords: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Generate optimization summary"""
        
        summary = {
            "issues_fixed": [],
            "improvements_made": [],
            "priority_actions": []
        }
        
        if content_analysis.get('success'):
            basic = content_analysis.get('basic_analysis', {})
            if basic.get('readability_score', 0) < 60:
                summary['priority_actions'].append("Improve content readability")
        
        if meta_tags.get('success'):
            validation = meta_tags.get('validation', {})
            if not validation.get('title', {}).get('is_valid'):
                summary['issues_fixed'].append("Title tag optimized")
            if not validation.get('description', {}).get('is_valid'):
                summary['issues_fixed'].append("Meta description optimized")
        
        if keywords.get('success'):
            kw_data = keywords.get('keywords', {})
            summary['improvements_made'].append(
                f"Generated {len(kw_data.get('primary_keywords', []))} primary keywords"
            )
        
        return summary
    
    def clear_cache(self) -> Dict[str, Any]:
        """Clear the cache"""
        
        try:
            cache = get_cache_manager()
            cache.clear()
            
            return {
                "success": True,
                "message": "Cache cleared successfully"
            }
        
        except Exception as e:
            logger.error(f"Error clearing cache: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }
