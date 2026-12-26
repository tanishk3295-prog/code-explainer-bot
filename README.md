# Code Explainer Bot

Code Explainer Bot is an AI-powered backend application that explains Python code in simple language using a local Ollama model.

## Features

- Explain Python code using AI
- Generate explanations through a REST API
- Store code and explanations in MySQL
- Retrieve previous code explanation history
- Delete history records by ID
- Validate API requests and handle invalid history IDs

## Tech Stack

- Python
- FastAPI
- MySQL
- SQLAlchemy
- Ollama
- Qwen 2.5 Coder

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Check API status |
| POST | /api/code/explain | Generate and save an explanation |
| GET | /api/code/history | Retrieve saved history |
| DELETE | /api/code/history/{history_id} | Delete a history record |

## Project Workflow

1. The user submits Python code.
2. FastAPI validates the request.
3. Ollama generates a code explanation.
4. MySQL stores the code and explanation.
5. The user can retrieve or delete history.

## Run the Project

Start MySQL and Ollama, then run the following command from the backend folder:

    python -m uvicorn main:app --reload

## Swagger API Documentation

http://127.0.0.1:8000/docs

## Author

Tanishk Sharma
