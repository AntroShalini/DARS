<<<<<<< HEAD
# DARS - Drug Addiction Recovery System

> A confidential, AI-powered web application providing supportive, personalized guidance for individuals on their journey to drug addiction recovery.

This project uses a locally-run AI model to ensure user data remains completely private and secure. It features an anonymous questionnaire that generates a real-time, streaming response tailored to the user's situation, including actionable steps and substance-specific information.

## Key Features

-   **Anonymous & Confidential:** No user accounts or data storage. All processing happens on your local machine.
-   **Personalized Guidance:** Generates a unique support plan based on user input (mood, sleep, substance, etc.).
-   **Real-time Streaming:** The AI's response is streamed word-by-word for an interactive and immediate user experience.
-   **Substance-Specific Information:** Includes factual details on the short-term and long-term risks of the specific substance the user is concerned about.
-   **Self-Contained:** The application automatically manages the local AI server process.

## Tech Stack

-   **Backend:** Python 3 with the Flask web framework.
-   **AI Engine:** Ollama, running the `gemma:2b` model locally.
-   **Frontend:** Standard HTML5, CSS3, and modern JavaScript.
-   **Python Libraries:** `ollama`, `markdown2`.

## Getting Started: Installation & Setup

Follow these steps to set up and run the project on a new machine.

### Phase 1: Prerequisites

You must install the following core software first.

#### 1. Python (3.10+)

The programming language for the backend.

-   **Download:** [python.org](https://www.python.org/downloads/)
-   **Installation (Windows):** During installation, **make sure to check the box that says "Add Python to PATH"**.
-   **Verify:** Open a new terminal and run:
    ```bash
    python --version
    ```


#### 2. Ollama

The engine that runs the local AI model.

-   **Download:** [ollama.com](https://ollama.com)
-   **Installation:** Run the downloaded installer.
-   **Download the AI Model:** After installing Ollama, you must download the specific model used by this project. Open a terminal and run:
    ```bash
    ollama pull gemma:2b
    ```
-   **Verify:** Run `ollama list` in your terminal to confirm that `gemma:2b` appears in the list.

### Phase 2: Project Setup

Now, set up the application code and its environment.

1.  **Create and Activate a Virtual Environment**
    This isolates the project's dependencies.
    ```bash
    # Create the virtual environment
    python -m venv venv

    # Activate it on Windows
    .\venv\Scripts\activate

    # Activate it on macOS or Linux
    source venv/bin/activate
    ```
    Your terminal prompt should now start with `(venv)`.

2.  **Install Dependencies**
    With the virtual environment active, install the required Python packages.
    ```bash
    pip install -r requirements.txt
    ```

## Running the Application

With the setup complete, you are ready to run the project.

1.  Make sure your terminal is in the `recovery_ally` root directory and your virtual environment is active.
2.  Run the Flask application:
    ```bash
    flask run
    ```
3.  The terminal will show that the Ollama and Flask servers are running. Open your web browser and navigate to:
    **[http://127.0.0.1:5000](http://127.0.0.1:5000)**

The application is now live! To stop the server, go back to the terminal and press `Ctrl + C`.
=======
# DARS
>>>>>>> b8243898b01c88777782f6370a35780f96c4c059
