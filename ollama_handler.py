# DARS/ollama_handler.py

import ollama
import json

def get_ollama_guidance(prompt):
    """
    A generator function that explicitly connects to the Ollama client and
    yields the response in chunks for real-time streaming.
    """
    try:
        # --- NEW: Create an explicit client ---
        # This ensures we are connecting to the correct local server instance.
        client = ollama.Client(host='http://127.0.0.1:11434')

        # Use the client to stream the response
        stream = client.chat(
            model='gemma:2b',
            messages=[{'role': 'user', 'content': prompt}],
            stream=True,
        )

        # Yield each chunk as a Server-Sent Event (SSE)
        for chunk in stream:
            content_piece = chunk['message']['content']
            # Format as 'data: {...}\n\n' which is the SSE protocol
            yield f"data: {json.dumps({'content': content_piece})}\n\n"

    # Catch specific connection errors
    except ollama.ResponseError as e:
        print(f"Ollama Response Error: {e.error}")
        error_message = f"### AI Model Error\n\nThere was an issue with the AI model: {e.error}"
        yield f"data: {json.dumps({'content': error_message, 'error': True})}\n\n"
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        # This generic error is a fallback
        error_message = "### Connection Error\n\nWe are currently unable to generate a personalized plan. Please ensure the Ollama server is running and the 'mistral' model is available."
        yield f"data: {json.dumps({'content': error_message, 'error': True})}\n\n"