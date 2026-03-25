"""LLM interaction handler for AI Data Analyst."""
from typing import Optional
from langchain_community.llms import Ollama
from config import config
from logger import app_logger


class LLMHandler:
    """Handler for LLM interactions with error handling."""
    
    def __init__(self, model: str = config.LLM_MODEL, timeout: int = config.LLM_TIMEOUT):
        """
        Initialize LLM handler.
        
        Args:
            model: Model name
            timeout: Timeout in seconds
        """
        self.model = model
        self.timeout = timeout
        self.llm = None
        self._initialize_llm()
    
    def _initialize_llm(self) -> None:
        """Initialize the LLM connection."""
        try:
            self.llm = Ollama(
                model=self.model,
                base_url="http://localhost:11434"
            )
            app_logger.info(f"LLM initialized with model: {self.model}")
        except Exception as e:
            app_logger.error(f"Failed to initialize LLM: {str(e)}")
            raise
    
    def generate_eda_code(self, schema_info: dict) -> Optional[str]:
        """
        Generate EDA code using LLM.
        
        Args:
            schema_info: Dictionary with dataset schema information
            
        Returns:
            Generated Python code or None if error occurs
        """
        prompt = f"""You are an expert data scientist.
Here is dataset metadata: {schema_info}

Write Python code using pandas, matplotlib, and seaborn to:
1. Generate summary statistics
2. Plot distributions for numerical columns
3. Plot correlation heatmap
4. Identify missing values visually

Requirements:
- Only return executable Python code
- Do not include markdown formatting like ```python
- Include error handling
- Add comments explaining each section
- The code should work standalone"""
        
        try:
            app_logger.info("Generating EDA code...")
            code = self.llm.invoke(prompt)
            app_logger.info("EDA code generated successfully")
            return code
        except TimeoutError:
            app_logger.error("LLM request timed out")
            return None
        except Exception as e:
            app_logger.error(f"Error generating EDA code: {str(e)}")
            return None
    
    def generate_insights(self, analysis_summary: str) -> Optional[str]:
        """
        Generate data insights using LLM.
        
        Args:
            analysis_summary: String with summary statistics
            
        Returns:
            Generated insights or None if error occurs
        """
        prompt = f"""You are a senior data scientist with expertise in data analysis.

Here are summary statistics: {analysis_summary}

Provide a detailed analysis including:
- Key patterns and trends
- Potential data quality issues
- Interesting correlations and relationships
- Recommendations for modeling
- Suggestions for feature engineering

Format the response nicely using Markdown with clear sections."""
        
        try:
            app_logger.info("Generating insights...")
            insights = self.llm.invoke(prompt)
            app_logger.info("Insights generated successfully")
            return insights
        except TimeoutError:
            app_logger.error("LLM request timed out")
            return None
        except Exception as e:
            app_logger.error(f"Error generating insights: {str(e)}")
            return None
