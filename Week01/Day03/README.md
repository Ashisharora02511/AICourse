# Day 03 - Tokenization and Token Usage in LLMs

## Overview

On Day 03 of my Applied AI Engineering journey, I explored
how Large Language Models process text using tokens.

I extended my existing Groq API integration to extract,
monitor and understand token consumption.

## What I Learned

- Tokenization and token IDs.
- Input tokens and output tokens.
- Total token consumption.
- Token usage in LLM API responses.
- Context window fundamentals.
- Importance of token management in production applications.

## Practical Implementation

The application sends a technical question to an LLM
and displays the generated response along with its token usage.

### System Prompt

```text
You are a senior Java developer.
```

### User Prompt

```text
Explain HashMap.
```

### Actual Output

```text
Input Tokens: 85
Output Tokens: 3072
Total Tokens: 3157
```

This experiment demonstrates how a short input prompt
can result in significantly higher output token consumption.

## Technologies Used

- Python 3.11
- Groq API
- Groq Python SDK
- python-dotenv
- uv

## Setup and Execution

### 1. Navigate to the Day03 directory

```bash
cd Week01/Day03
```

### 2. Create a virtual environment

```bash
uv venv --python 3.11
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
uv pip install groq python-dotenv
```

### 5. Configure the API key

Create a `.env` file in the Day03 directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit the actual API key to GitHub.

### 6. Run the application

```bash
python tokens.py
```

## Detailed Learning Notes

For detailed explanations of tokenization, token usage,
context windows and production considerations, refer to:

[Day 03 - Detailed Learning Notes](notes.md)

## Day 03 Outcome

Successfully implemented token usage tracking in an
LLM-powered Python application and understood the
fundamentals of token management.

**Status:** Completed
