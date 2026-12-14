# Day 04 - Structured Output and Data Extraction Using Pydantic

## Overview

On Day 04 of my Applied AI Engineering journey, I explored
how to convert unstructured text into structured,
machine-readable data using Large Language Models.

I implemented an AI-powered customer ticket information
extraction application using Groq and Pydantic.

## What I Learned

- Unstructured vs structured output.
- Pydantic and BaseModel.
- Python dictionary unpacking.
- Dynamic JSON Schema generation.
- JSON mode using response_format.
- JSON serialization and deserialization.
- Data validation and Python object creation.

## Practical Implementation

### Customer Ticket Information Extractor

The application extracts customer information from
natural-language support tickets and converts the
LLM-generated response into a validated Python object.

### Sample Input

```text
Hi, my name is Ashish Arora.
I have an iPhone which is not working at all.
My address is Delhi.
My email is abc@gmail.com.
My contact number is 9050000001.
```

### Pydantic Model

```python
from pydantic import BaseModel

class Ticket(BaseModel):
    name: str
    email: str
    issue: str
```

### Expected Output

```json
{
    "name": "Ashish Arora",
    "email": "abc@gmail.com",
    "issue": "iPhone is not working"
}
```

The exact generated issue description may vary.

## Application Workflow

```text
Unstructured Customer Ticket
            |
            v
    LLM + JSON Schema
            |
            v
      JSON Response
            |
            v
        json.loads()
            |
            v
    Pydantic Validation
            |
            v
    Validated Ticket Object
```

## Technologies Used

- Python 3.11
- Groq API
- GPT-OSS-120B
- Pydantic v2
- Python JSON module
- python-dotenv
- uv

## Setup and Execution

### 1. Navigate to the Day04 directory

```bash
cd Week01/Day04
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
uv pip install groq python-dotenv pydantic
```

### 5. Configure the API key

Create a `.env` file inside the Day04 directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit the actual API key to GitHub.

### 6. Run the application

```bash
python structured_output.py
```

### 7. Run the independent Pydantic example

```bash
python pydantic_practice.py
```

## Real-World Applications

- Customer support automation.
- Resume parsing.
- Invoice processing.
- Document information extraction.
- Email processing.
- AI-powered backend services.

## Detailed Learning Notes

For detailed explanations, implementation concepts,
validation scenarios and interview questions, refer to:

[Day 04 - Detailed Learning Notes](notes.md)

## Day 04 Outcome

Implemented an LLM-based information extraction workflow
using JSON Schema, JSON mode and Pydantic validation.

Understood how structured LLM responses can be integrated
with traditional backend applications.

**Status:** Completed
