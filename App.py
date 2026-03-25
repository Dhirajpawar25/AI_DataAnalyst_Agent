"""
AI Data Analyst Agent - Production-grade Streamlit Application
Generates EDA code and insights using local LLMs.
"""
import streamlit as st
from config import config
from logger import app_logger
from file_handler import load_csv_file
from data_processor import extract_schema_info, get_summary_statistics, validate_dataframe
from llm_handler import LLMHandler


def initialize_session_state() -> None:
    """Initialize Streamlit session state variables."""
    if "llm_handler" not in st.session_state:
        try:
            st.session_state.llm_handler = LLMHandler()
        except Exception as e:
            app_logger.error(f"Failed to initialize LLM handler: {str(e)}")
            st.session_state.llm_handler = None


def main() -> None:
    """Main Streamlit application."""
    # Configure the page layout
    st.set_page_config(
        page_title=config.APP_PAGE_TITLE,
        layout=config.APP_LAYOUT,
        initial_sidebar_state="expanded"
    )
    
    # Initialize session state
    initialize_session_state()
    
    # Page title and description
    st.title(config.APP_TITLE)
    st.markdown(
        "Upload a CSV file and let local AI generate EDA code and statistical insights. "
        "Powered by Ollama and LangChain."
    )
    
    # Check LLM availability
    if st.session_state.llm_handler is None:
        st.error(
            "⚠️ Failed to connect to Ollama. "
            "Please ensure Ollama is running (`ollama serve`) and the model is available."
        )
        return
    
    # Sidebar controls
    with st.sidebar:
        st.header("📁 Upload Data")
        uploaded_file = st.file_uploader(
            "Choose a CSV file",
            type=["csv"],
            help=f"Maximum file size: {config.MAX_FILE_SIZE_MB}MB"
        )
        
        st.divider()
        st.subheader("ℹ️ Help")
        st.info(
            "1. Upload a CSV file\n"
            "2. Preview the data\n"
            "3. Click 'Generate Analysis' to get AI-powered insights\n"
            "4. View generated code and recommendations"
        )
    
    # Process uploaded file
    if uploaded_file is not None:
        try:
            # Load and validate CSV
            df, error_msg = load_csv_file(uploaded_file)
            if error_msg:
                st.error(f"❌ {error_msg}")
                return
            
            # Validate dataframe
            try:
                validate_dataframe(df)
            except ValueError as e:
                st.error(f"❌ Data validation error: {str(e)}")
                return
            
            # Display data preview
            st.subheader("📊 Data Preview")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Rows", df.shape[0])
            with col2:
                st.metric("Columns", df.shape[1])
            with col3:
                st.metric("File Size", f"{len(uploaded_file.getvalue()) / 1024:.2f}KB")
            
            # Show dataframe
            st.dataframe(df.head(config.DEFAULT_PREVIEW_ROWS), use_container_width=True)
            
            # Data quality info
            with st.expander("📋 Data Quality Summary"):
                missing_pct = (df.isnull().sum() / len(df) * 100)
                st.write("Missing Values:")
                st.dataframe(missing_pct[missing_pct > 0].to_frame("Percentage"), use_container_width=True)
            
            # Extract schema information
            schema_info = extract_schema_info(df)
            
            # Generate analysis button
            if st.button("🚀 Generate Analysis Code & Insights", use_container_width=True):
                try:
                    # Generate EDA code
                    st.subheader("💻 Generated EDA Code")
                    with st.spinner("Writing EDA code..."):
                        generated_code = st.session_state.llm_handler.generate_eda_code(schema_info)
                        
                        if generated_code:
                            st.code(generated_code, language="python")
                            col1, col2 = st.columns(2)
                            with col1:
                                st.download_button(
                                    label="📥 Download Code",
                                    data=generated_code,
                                    file_name="eda_code.py",
                                    mime="text/plain"
                                )
                        else:
                            st.error("❌ Failed to generate EDA code. Please check Ollama connection.")
                    
                    # Generate insights
                    st.subheader("🧠 AI Insights & Recommendations")
                    with st.spinner("Analyzing statistics..."):
                        analysis_summary = get_summary_statistics(df)
                        insights = st.session_state.llm_handler.generate_insights(analysis_summary)
                        
                        if insights:
                            st.markdown(insights)
                        else:
                            st.error("❌ Failed to generate insights. Please check Ollama connection.")
                
                except Exception as e:
                    app_logger.error(f"Error during analysis generation: {str(e)}")
                    st.error(f"❌ An error occurred: {str(e)}")
        
        except Exception as e:
            app_logger.error(f"Unexpected error in file processing: {str(e)}")
            st.error(f"❌ An unexpected error occurred: {str(e)}")
    
    else:
        # Show welcome message when no file is uploaded
        st.info("👈 Upload a CSV file to get started")


if __name__ == "__main__":
    main()    