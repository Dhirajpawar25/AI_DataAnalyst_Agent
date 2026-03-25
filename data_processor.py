"""Data processing utilities for AI Data Analyst."""
import pandas as pd
from typing import Dict, Any
from logger import app_logger


def validate_dataframe(df: pd.DataFrame, max_rows: int = 1_000_000) -> None:
    """
    Validate dataframe for processing.
    
    Args:
        df: Pandas dataframe to validate
        max_rows: Maximum allowed rows
        
    Raises:
        ValueError: If validation fails
    """
    if df.empty:
        raise ValueError("Dataset is empty")
    
    if len(df) > max_rows:
        raise ValueError(f"Dataset exceeds maximum rows ({max_rows})")
    
    if df.shape[1] == 0:
        raise ValueError("Dataset has no columns")
    
    app_logger.info(f"Validated dataframe: {df.shape}")


def extract_schema_info(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Extract structural information from dataframe.
    
    Args:
        df: Pandas dataframe
        
    Returns:
        Dictionary with schema information
    """
    schema_info = {
        "columns": df.columns.tolist(),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "missing_values": df.isnull().sum().to_dict(),
        "shape": df.shape,
        "missing_percentage": (df.isnull().sum() / len(df) * 100).to_dict(),
        "numeric_columns": df.select_dtypes(include=['number']).columns.tolist(),
        "categorical_columns": df.select_dtypes(include=['object']).columns.tolist(),
    }
    
    app_logger.info(f"Extracted schema info: {schema_info['shape']}")
    return schema_info


def get_summary_statistics(df: pd.DataFrame) -> str:
    """
    Generate summary statistics from dataframe.
    
    Args:
        df: Pandas dataframe
        
    Returns:
        String representation of statistics
    """
    try:
        summary = df.describe(include="all").to_string()
        app_logger.info("Generated summary statistics")
        return summary
    except Exception as e:
        app_logger.error(f"Error generating statistics: {str(e)}")
        raise
