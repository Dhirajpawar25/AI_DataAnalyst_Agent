"""Unit tests for AI Data Analyst."""
import pytest
import pandas as pd
from io import BytesIO
from data_processor import extract_schema_info, validate_dataframe, get_summary_statistics
from file_handler import validate_file


class TestDataProcessor:
    """Test data processing utilities."""
    
    @pytest.fixture
    def sample_dataframe(self):
        """Create a sample dataframe for testing."""
        return pd.DataFrame({
            'id': [1, 2, 3, 4, 5],
            'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
            'score': [85.5, 90.0, 78.5, 92.0, 88.5],
            'age': [25, 30, 28, 35, 22]
        })
    
    def test_extract_schema_info(self, sample_dataframe):
        """Test schema information extraction."""
        schema = extract_schema_info(sample_dataframe)
        
        assert schema['shape'] == (5, 4)
        assert len(schema['columns']) == 4
        assert 'id' in schema['columns']
        assert 'numeric_columns' in schema
        assert 'categorical_columns' in schema
    
    def test_validate_dataframe_success(self, sample_dataframe):
        """Test successful dataframe validation."""
        try:
            validate_dataframe(sample_dataframe)
        except ValueError:
            pytest.fail("Validation should pass for valid dataframe")
    
    def test_validate_dataframe_empty(self):
        """Test validation fails for empty dataframe."""
        empty_df = pd.DataFrame()
        
        with pytest.raises(ValueError, match="empty"):
            validate_dataframe(empty_df)
    
    def test_get_summary_statistics(self, sample_dataframe):
        """Test summary statistics generation."""
        stats = get_summary_statistics(sample_dataframe)
        
        assert isinstance(stats, str)
        assert 'count' in stats.lower()
        assert 'mean' in stats.lower()


class TestFileHandler:
    """Test file handling utilities."""
    
    def test_validate_file_no_file(self):
        """Test validation fails when no file is uploaded."""
        is_valid, error = validate_file(None)
        assert not is_valid
        assert "No file" in error
    
    def test_validate_file_invalid_type(self):
        """Test validation fails for invalid file type."""
        class MockFile:
            name = "data.txt"
        
        is_valid, error = validate_file(MockFile())
        assert not is_valid
        assert "Invalid file type" in error


class TestConfig:
    """Test configuration."""
    
    def test_config_validation(self):
        """Test configuration validation."""
        from config import config
        
        try:
            config.validate()
        except ValueError:
            pytest.fail("Valid config should not raise ValueError")
    
    def test_config_defaults(self):
        """Test configuration defaults."""
        from config import config
        
        assert config.MAX_FILE_SIZE_MB > 0
        assert config.LLM_TIMEOUT > 0
        assert config.DEFAULT_PREVIEW_ROWS > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
