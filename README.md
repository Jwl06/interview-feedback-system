# AI Interview Feedback System

This is a full-stack web application that simulates an AI interview evaluator.

## Features

- Displays a technical interview question
- Allows users to type their answer
- Sends the answer to a backend API for evaluation
- Uses OpenAI API to generate feedback including score, strengths, weaknesses, and suggestions
- Displays the AI feedback on the webpage

## Tech Stack

- Backend: Python FastAPI
- Frontend: HTML + JavaScript
- AI: OpenAI API

## Setup Instructions

1. **Install Python:**
   - Download and install Python from https://www.python.org/downloads/
   - Make sure to check "Add Python to PATH" during installation
   - Alternatively, on Windows, you can install from Microsoft Store

2. **Install pip (if not included):**
   - Download get-pip.py from https://bootstrap.pypa.io/get-pip.py
   - Run `python get-pip.py` or `py get-pip.py`

3. **Install Dependencies:**
   - Navigate to the `backend` directory
   - Install Python dependencies: `pip install -r requirements.txt` or `py -m pip install -r requirements.txt`

4. **Set Up OpenAI API Key:**
   - Get an API key from OpenAI (https://platform.openai.com/)
   - Set the environment variable: `set OPENAI_API_KEY=your-api-key-here`
   - Or edit `backend/ai_evaluator.py` and replace `"your-api-key-here"` with your key

5. **Run the Backend:**
   - From the `backend` directory: `python main.py` or `py main.py`
   - The server will start on `http://localhost:8000`

6. **Run the Frontend:**
   - From the `frontend` directory: `python -m http.server 3000` or `py -m http.server 3000`
   - Or simply open `frontend/index.html` in a web browser (but CORS might prevent API calls)

7. **Use the Application:**
   - Open `http://localhost:3000` in a web browser
   - Read the question on the page
   - Type your answer in the textarea
   - Click "Submit Answer"
   - View the AI-generated feedback

## Project Structure

```
backend/
  main.py          # FastAPI server and endpoints
  ai_evaluator.py  # OpenAI API integration
  requirements.txt # Python dependencies

frontend/
  index.html       # Main HTML page
  script.js        # Frontend JavaScript logic

README.md          # This file
```

## Notes

- The question is currently hardcoded in the HTML. For a more dynamic system, you could add an endpoint to fetch questions from a database.
- Make sure to handle your OpenAI API key securely in a production environment.
- The application uses CORS to allow frontend-backend communication.
- If you encounter issues with Python/pip, ensure they are properly installed and added to your system's PATH.