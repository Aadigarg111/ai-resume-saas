import os
import sys
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Ensure the parent directory is in the Python path for module imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from flask import Flask, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from src.database.config import mongo
from src.routes.profile import profile_bp
from src.routes.resume import resume_bp
from src.routes.sample_resume import sample_resume_bp
from src.routes.user import user_bp

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Configure JWT
app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY', 'your-secret-key-change-in-production')
jwt = JWTManager(app)

# Configure MongoDB - use provided MongoDB URI or fallback
app.config['MONGO_URI'] = os.environ.get('MONGO_URI', 'mongodb+srv://aadileetcode:3PyPy3AbgYSbTtrZ@cluster0.ppfyozj.mongodb.net/resume_saas?retryWrites=true&w=majority')
mongo.init_app(app)

# Register blueprints
app.register_blueprint(user_bp, url_prefix='/api/auth')
app.register_blueprint(profile_bp, url_prefix='/api/profile')
app.register_blueprint(resume_bp, url_prefix='/api/resume')
app.register_blueprint(sample_resume_bp, url_prefix='/api')

# Serve React App
static_folder_path = os.path.join(os.path.dirname(__file__), '../../frontend/dist')

@app.route('/')
def serve_root():
    return send_from_directory(static_folder_path, 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    if os.path.exists(os.path.join(static_folder_path, path)):
        return send_from_directory(static_folder_path, path)
    else:
        return send_from_directory(static_folder_path, 'index.html') # Fallback for client-side routing

@app.route('/api/health')
def health_check():
    print('Health check endpoint hit!') # Added print statement
    return {'status': 'healthy', 'message': 'AI Resume SaaS API is running'}

if __name__ == '__main__':
    print('Starting Flask app...') # Added print statement
    # Set environment variables if not already set
    if not os.environ.get('GEMINI_API_KEY'):
        os.environ['GEMINI_API_KEY'] = 'AIzaSyDmlVE0m_eesKqQexv0K7T2OKG9PEn8KeU'
    
    app.run(host='0.0.0.0', port=5000, debug=True)


