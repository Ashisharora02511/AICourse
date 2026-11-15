# Day 01 - First LLM API Integration Using Python and Groq

## Overview

On Day 01, I built my first Python application that communicates with a Large Language Model (LLM) using the Groq API.

The application sends a user prompt to the LLM and receives a generated response.

This exercise helped me understand the basic integration between a Python application and an LLM API.

## What I Learned

- Introduction to Large Language Models (LLMs).
- How to integrate an LLM using the Groq API.
- How to use the Groq Python SDK.
- How to manage API keys using environment variables.
- How to send messages to an LLM.
- How to receive and process API responses.
- How to manage Python dependencies and virtual environments using uv.

## Technologies Used

- Python 3.11
- Groq API
- Groq Python SDK
- python-dotenv
- uv



## Setup and Execution

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to Day01

```bash
cd AICourse/Week01/Day01
```

### 3. Create and activate a virtual environment

```bash
uv venv --python 3.11
```

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
uv pip install groq python-dotenv
```

### 5. Configure the API key

Create a `.env` file in the Day01 directory:

```env
GROQ_API_KEY=your_groq_api_key
```

### 6. Run the application

```bash
python main.py
```

**Note:** You need a valid Groq API key and an available model ID to execute this application.

## Detailed Notes

For a step-by-step explanation of the concepts, environment setup, code implementation, and execution flow, refer to:

[Day 01 - Detailed Learning Notes](notes.md)

## Day 01 Outcome

Successfully created and executed my first Python application integrated with an LLM through the Groq API.

**Status:** Completed