"""
CrewAI-based SEO optimization crew
"""

from crewai import Agent, Crew, Process, Task
from crewai.llm import LLM
from typing import Dict, Any
import logging
import os

logger = logging.getLogger(__name__)


class SEOCrew:
    """CrewAI crew for SEO optimization"""
    
    def __init__(self, openai_client, config: Dict[str, Any]):
        self.openai_client = openai_client
        self.config = config
        
        # Setup LLM with custom API base URL
        openai_config = config.get('openai', {})
        api_base = os.getenv('OPENAI_API_BASE') or openai_config.get('base_url', 'https://api.openai.com/v1')
        api_key = openai_config.get('api_key', '')
        model = openai_config.get('model', 'gpt-4o')
        
        # Create LLM instance with custom base URL
        self.llm = LLM(
            model=model,
            base_url=api_base,
            api_key=api_key
        )
        
        logger.info(f"Initialized CrewAI LLM with base_url: {api_base}")
    
    def create_agents(self) -> Dict[str, Agent]:
        """Create SEO specialist agents"""
        
        agents = {
            "content_analyst": Agent(
                role="Content Analyst",
                goal="Analyze content structure and readability",
                backstory="""You are an expert content analyst with deep knowledge 
                of SEO best practices and content optimization strategies.""",
                verbose=True,
                llm=self.llm
            ),
            
            "keyword_specialist": Agent(
                role="Keyword Specialist",
                goal="Generate and analyze keywords for semantic optimization",
                backstory="""You are a keyword research expert with experience in 
                building semantic cores and identifying high-value keywords.""",
                verbose=True,
                llm=self.llm
            ),
            
            "meta_tag_expert": Agent(
                role="Meta Tag Expert",
                goal="Create and optimize meta tags for maximum SEO impact",
                backstory="""You are an SEO specialist focused on meta tag optimization, 
                title tags, and meta descriptions that drive click-through rates.""",
                verbose=True,
                llm=self.llm
            ),
            
            "seo_strategist": Agent(
                role="SEO Strategist",
                goal="Provide comprehensive SEO recommendations and strategy",
                backstory="""You are a senior SEO strategist with years of experience 
                in helping content rank higher in search results.""",
                verbose=True,
                llm=self.llm
            )
        }
        
        return agents
    
    def create_tasks(self, content: str, meta_data: Dict[str, str], language: str = "en") -> Dict[str, Task]:
        """Create SEO optimization tasks"""
        
        tasks = {
            "analyze_content": Task(
                description=f"""Analyze the following content for SEO optimization:
                
Content: {content[:2000]}

Provide detailed analysis including:
- Readability score
- Keyword density
- Header structure
- Content length
- Any potential issues
                """,
                expected_output="Detailed content analysis report"
            ),
            
            "generate_keywords": Task(
                description=f"""Generate semantic keywords for the content:

Content: {content[:1000]}

Provide:
- Primary keywords (5-10)
- Secondary keywords (10-15)
- Long-tail keywords (15-20)
- Keyword difficulty estimate
                """,
                expected_output="Comprehensive keyword list with semantic relevance"
            ),
            
            "optimize_meta_tags": Task(
                description=f"""Optimize meta tags based on content:

Current Title: {meta_data.get('title', 'N/A')}
Current Description: {meta_data.get('description', 'N/A')}
Language: {language}

Generate optimized:
- Title tag (50-60 characters)
- Meta description (150-160 characters)
- Additional meta tags recommendations
                """,
                expected_output="Optimized meta tags with recommendations"
            ),
            
            "provide_recommendations": Task(
                description=f"""Based on the content analysis, keyword research, and meta tag optimization,
provide comprehensive SEO recommendations including:

- Priority issues to fix
- Quick wins for immediate improvement
- Long-term optimization strategy
- Specific actionable steps
                """,
                expected_output="Complete SEO optimization roadmap"
            )
        }
        
        return tasks
    
    def create_crew(
        self,
        content: str,
        meta_data: Dict[str, str],
        language: str = "en"
    ) -> Crew:
        """Create and return SEO crew"""
        
        agents = self.create_agents()
        tasks = self.create_tasks(content, meta_data, language)
        
        crew = Crew(
            agents=list(agents.values()),
            tasks=list(tasks.values()),
            process=Process.sequential,
            verbose=True
        )
        
        return crew
    
    async def run_analysis(
        self,
        content: str,
        meta_data: Dict[str, str],
        language: str = "en"
    ) -> Dict[str, Any]:
        """Run full SEO analysis using CrewAI"""
        
        logger.info("Starting SEO crew analysis")
        
        try:
            crew = self.create_crew(content, meta_data, language)
            result = crew.kickoff()
            
            logger.info("SEO crew analysis completed")
            return {
                "success": True,
                "result": str(result)
            }
        
        except Exception as e:
            logger.error(f"Error in SEO crew analysis: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }
