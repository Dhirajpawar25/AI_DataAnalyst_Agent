"""Flask web application for AI Data Analyst."""
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
import os
import pandas as pd
from config import config, Config
from logger import app_logger
from data_processor import extract_schema_info, get_summary_statistics, validate_dataframe
from llm_handler import LLMHandler
from datetime import datetime

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = config.MAX_FILE_SIZE_MB * 1024 * 1024
app.config['UPLOAD_FOLDER'] = 'uploads'
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'dev-key-change-in-production')

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize LLM handler
llm_handler = None


def initialize_llm():
    """Initialize LLM handler."""
    global llm_handler
    try:
        llm_handler = LLMHandler()
        app_logger.info("LLM handler initialized")
    except Exception as e:
        app_logger.error(f"Failed to initialize LLM: {str(e)}")


@app.before_request
def before_request():
    """Setup before each request."""
    if llm_handler is None:
        initialize_llm()


@app.route('/')
def index():
    """Render main page."""
    return render_template('index.html')


@app.route('/api/upload', methods=['POST'])
def upload_file():
    """Handle file upload and return preview."""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Debug logging
        app_logger.info(f"DEBUG: file.filename = '{file.filename}'")
        app_logger.info(f"DEBUG: file.filename.lower() = '{file.filename.lower()}'")
        app_logger.info(f"DEBUG: ends with .csv = {file.filename.lower().endswith('.csv')}")
        
        # Validate filename first
        if not file.filename.lower().endswith('.csv'):
            app_logger.error(f"File validation failed: {file.filename}")
            return jsonify({'error': 'Invalid file type. Allowed: csv'}), 400
        
        # Save file temporarily
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], timestamp + filename)
        file.save(filepath)
        
        app_logger.info(f"File uploaded: {filename}")
        
        # Load CSV from saved file
        try:
            df = pd.read_csv(filepath)
        except Exception as e:
            os.remove(filepath)
            return jsonify({'error': f'Failed to read CSV: {str(e)}'}), 400
        
        # Validate dataframe
        try:
            validate_dataframe(df)
        except ValueError as e:
            os.remove(filepath)
            return jsonify({'error': str(e)}), 400
        
        # Prepare response
        file_size_kb = os.path.getsize(filepath) / 1024
        response = {
            'filename': filename,
            'filepath': filepath,
            'shape': df.shape,
            'columns': df.columns.tolist(),
            'dtypes': df.dtypes.astype(str).to_dict(),
            'preview': df.head(5).to_dict('records'),
            'missing_values': df.isnull().sum().to_dict(),
            'schema_info': extract_schema_info(df),
            'file_size_kb': file_size_kb
        }
        
        return jsonify(response), 200
    
    except Exception as e:
        app_logger.error(f"Error uploading file: {str(e)}")
        return jsonify({'error': f'Upload failed: {str(e)}'}), 500


@app.route('/api/generate-analysis', methods=['POST'])
def generate_analysis():
    """Generate EDA code and insights."""
    try:
        if llm_handler is None:
            return jsonify({
                'error': 'LLM service not available. Please ensure Ollama is running (ollama serve)',
                'details': 'Visit https://ollama.ai to install Ollama'
            }), 503
        
        data = request.json
        filepath = data.get('filepath')
        
        if not filepath or not os.path.exists(filepath):
            return jsonify({'error': 'Invalid file path'}), 400
        
        # Load dataframe
        try:
            df = pd.read_csv(filepath)
        except Exception as e:
            return jsonify({'error': f'Failed to read CSV: {str(e)}'}), 400
        
        # Generate analysis
        try:
            schema_info = extract_schema_info(df)
            app_logger.info(f"Extracting schema from {len(df)} rows, {len(df.columns)} columns")
            
            # Generate code
            app_logger.info("Requesting EDA code generation from LLM...")
            eda_code = llm_handler.generate_eda_code(schema_info)
            
            if not eda_code:
                return jsonify({
                    'error': 'Failed to generate EDA code. LLM may be unresponsive.',
                    'details': 'Try restarting Ollama: ollama serve'
                }), 500
            
            # Generate insights
            app_logger.info("Requesting insights generation from LLM...")
            analysis_summary = get_summary_statistics(df)
            insights = llm_handler.generate_insights(analysis_summary)
            
            if not insights:
                return jsonify({
                    'error': 'Failed to generate insights. LLM may be unresponsive.',
                    'details': 'Try restarting Ollama: ollama serve'
                }), 500
            
            # Clean up file
            try:
                os.remove(filepath)
            except:
                pass
            
            return jsonify({
                'code': eda_code,
                'insights': insights
            }), 200
        
        except TimeoutError:
            return jsonify({
                'error': 'Analysis generation timed out. LLM is taking too long to respond.',
                'details': 'Try with a smaller dataset or check Ollama performance'
            }), 504
        except ConnectionError as e:
            return jsonify({
                'error': 'Cannot connect to LLM service. Ollama may not be running.',
                'details': f'Error: {str(e)}. Start Ollama with: ollama serve'
            }), 503
        except Exception as e:
            app_logger.error(f"LLM Error: {str(e)}")
            return jsonify({
                'error': 'LLM processing failed',
                'details': str(e)
            }), 500
    
    except Exception as e:
        app_logger.error(f"Error generating analysis: {str(e)}")
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint with detailed diagnostics."""
    health_info = {
        'status': 'healthy',
        'llm_available': llm_handler is not None,
        'llm_initialized': False,
        'ollama_running': False,
        'errors': []
    }
    
    try:
        import requests
        # Check if Ollama is running
        try:
            response = requests.get("http://localhost:11434/api/tags", timeout=5)
            if response.status_code == 200:
                health_info['ollama_running'] = True
                models = response.json().get('models', [])
                health_info['available_models'] = [m.get('name', 'unknown') for m in models]
        except Exception as e:
            health_info['errors'].append(f"Ollama not accessible: {str(e)}")
        
        # Check if LLM handler is initialized
        if llm_handler is not None:
            health_info['llm_initialized'] = True
    except Exception as e:
        health_info['errors'].append(f"Health check error: {str(e)}")
    
    status_code = 200 if health_info['ollama_running'] and health_info['llm_initialized'] else 503
    return jsonify(health_info), status_code


@app.errorhandler(413)
def request_entity_too_large(error):
    """Handle file too large error."""
    return jsonify({
        'error': f'File too large. Maximum: {config.MAX_FILE_SIZE_MB}MB'
    }), 413


@app.errorhandler(500)
def internal_error(error):
    """Handle internal server error."""
    app_logger.error(f"Internal server error: {str(error)}")
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    # Initialize on startup
    initialize_llm()
    
    # Run app
    debug_mode = os.getenv('FLASK_ENV') == 'development'
    app.run(
        host='0.0.0.0',
        port=int(os.getenv('FLASK_PORT', 5000)),
        debug=debug_mode
    )
