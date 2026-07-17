# run.py
import os
from app import create_app

# Initialize the Flask application using the factory pattern
app = create_app()

if __name__ == "__main__":
    # Ensure the instance folder exists for the SQLite database
    os.makedirs(app.instance_path, exist_ok=True)
    
    # Run the application in debug mode for development ease
    app.run(debug=True, host="127.0.0.1", port=5000)