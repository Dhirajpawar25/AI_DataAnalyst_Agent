"""File handling utilities for AI Data Analyst."""
import pandas as pd
from typing import Tuple, Optional
import io
from config import config
from logger import app_logger


def validate_file(uploaded_file) -> Tuple[bool, str]:
    """
    Validate uploaded file.
    
    Args:
        uploaded_file: Streamlit uploaded file object
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if uploaded_file is None:
        return False, "No file uploaded"
    
    # Check file type
    if not uploaded_file.name.endswith('.csv'):
        return False, f"Invalid file type. Allowed: {', '.join(config.ALLOWED_FILE_TYPES)}"
    
    # Check file size
    file_size_mb = len(uploaded_file.getvalue()) / (1024 * 1024)
    if file_size_mb > config.MAX_FILE_SIZE_MB:
        return False, f"File size ({file_size_mb:.2f}MB) exceeds maximum ({config.MAX_FILE_SIZE_MB}MB)"
    
    app_logger.info(f"File validation passed: {uploaded_file.name} ({file_size_mb:.2f}MB)")
    return True, ""


def load_csv_file(uploaded_file) -> Tuple[Optional[pd.DataFrame], Optional[str]]:
    """
    Load CSV file with error handling.
    
    Args:
        uploaded_file: Streamlit uploaded file object
        
    Returns:
        Tuple of (dataframe, error_message)
    """
    try:
        # Validate file first
        is_valid, error_msg = validate_file(uploaded_file)
        if not is_valid:
            app_logger.warning(f"File validation failed: {error_msg}")
            return None, error_msg
        
        # Load CSV
        df = pd.read_csv(uploaded_file)
        
        # Validate dataframe
        if df.empty:
            return None, "CSV file is empty"
        
        if df.shape[1] == 0:
            return None, "CSV file has no columns"
        
        app_logger.info(f"CSV loaded successfully: {df.shape}")
        return df, None
        
    except pd.errors.ParserError as e:
        error_msg = f"CSV parsing error: {str(e)}"
        app_logger.error(error_msg)
        return None, error_msg
    except Exception as e:
        error_msg = f"Error loading file: {str(e)}"
        app_logger.error(error_msg)
        return None, error_msg
