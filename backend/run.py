#!/usr/bin/env python3
"""
Simple startup script for the AI Resume SaaS backend
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import the app after loading environment variables
from src.main import app

if __name__ == '__main__':
    # Get port from environment or default to 5000
    port = int(os.environ.get('PORT', 5000))
    
    # Run the app
    app.run(
        host='0.0.0.0',
        port=port,
        debug=os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    )