# DARS/app.py

from flask import Flask, render_template, request, Response, stream_with_context
from prompt_builder import create_recovery_prompt
from ollama_handler import get_ollama_guidance

import subprocess
import atexit
import time
import platform

# Global variable to hold the ollama server process
ollama_process = None

app = Flask(__name__)

def start_ollama_server():
    """Starts the 'ollama serve' command as a background process."""
    global ollama_process
    try:
        print("INFO: Attempting to start Ollama server...")
        # Use CREATE_NO_WINDOW flag on Windows to hide the console
        creationflags = 0
        if platform.system() == "Windows":
            creationflags = subprocess.CREATE_NO_WINDOW
        
        ollama_process = subprocess.Popen(
            ["ollama", "serve"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            creationflags=creationflags
        )
        print("INFO: Ollama server process started successfully.")
        # Give the server a moment to initialize
        time.sleep(5)
    except FileNotFoundError:
        print("ERROR: 'ollama' command not found. Please ensure Ollama is installed.")
        ollama_process = None
    except Exception as e:
        print(f"ERROR: Failed to start Ollama server: {e}")
        ollama_process = None

def stop_ollama_server():
    """Stops the background Ollama server process when the app exits."""
    global ollama_process
    if ollama_process:
        print("INFO: Shutting down Ollama server...")
        ollama_process.terminate()
        ollama_process.wait()
        print("INFO: Ollama server shut down.")

# Register the shutdown function to run when the application exits
atexit.register(stop_ollama_server)


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/start')
def start_questionnaire():
    return render_template('questionnaire.html')

@app.route('/generate-guidance', methods=['POST'])
def generate_guidance_page():
    """
    Renders the guidance page and passes the form data to the template,
    which will then be used by JavaScript to initiate the stream.
    """
    # Using request.form.lists() handles multiple checkbox values correctly
    user_data = dict(request.form.lists())
    return render_template('guidance.html', user_data=user_data)


# This route is specifically for streaming the AI response
@app.route('/stream', methods=['GET'])
def stream():
    """
    Handles the GET request from the guidance page's JavaScript.
    It reads user data from URL parameters and streams the Ollama response.
    """
    # request.args is used to get data from URL query parameters
    user_data = request.args
    prompt = create_recovery_prompt(user_data)
    
    # Return a streaming response
    return Response(stream_with_context(get_ollama_guidance(prompt)), mimetype='text/event-stream')


if __name__ == '__main__':
    # Start the Ollama server in the background
    start_ollama_server()
    # Run the Flask web application
    app.run(debug=True)