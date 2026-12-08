# Day 02 - System Prompts, Message Roles and Temperature

## Overview

On Day 02 of my Applied AI Engineering journey, I extended my
basic LLM API integration by introducing system prompts,
role-based messages, and temperature configuration.

I implemented a simple AI-powered brand name generator using
Python and the Groq API.

## What I Learned

- System, User, and Assistant message roles.
- System prompts and role-based instructions.
- Sending multiple messages to an LLM.
- Guiding model behaviour using instructions.
- Understanding the temperature parameter.
- Generating creative responses using LLMs.

## Practical Implementation

### AI Brand Name Generator

The application uses a system prompt to instruct the LLM
to act as a professional brand manager.

The model is instructed to suggest a single-word name
for a food company.

### Example Input

```text
Suggest me a name
```

### Example Output

```text
Flavoria
```

The actual output may vary between requests.

## Technologies Used

- Python 3.11
- Groq API
- Groq Python SDK
- python-dotenv
- uv

## Setup and Execution

### 1. Navigate to the Day02 directory

```bash
cd Week01/Day02
```

### 2. Create a virtual environment

```bash
uv venv --python 3.11
```

### 3. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
uv pip install groq python-dotenv
```

### 5. Configure the API key

Create a `.env` file in the Day02 directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit the actual API key to GitHub.

### 6. Run the application

```bash
python main.py
```

## Detailed Learning Notes

For detailed explanations, code examples, message roles,
and temperature concepts, refer to:

[Day 02 - Detailed Learning Notes](notes.md)

## Day 02 Outcome

Successfully extended the basic LLM integration to generate
responses using system instructions, user prompts,
and temperature configuration.

**Status:** Completed
