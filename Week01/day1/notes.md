# Day 01 - First LLM API Integration Using Python and Groq
## 1. Introduction:
- The objective of Day 01 was to understand how to communicate with a Large Language Model (LLM) using a Python application and an API.
I created a Python application that connects to the Groq API, sends a user message to an LLM, and receives a generated response.
This practical helped me understand the basic workflow of an LLM API integration.
## 2. Technologies Used
 - Python 3.11
 - Groq API
 - Groq Python SDK
 - python-dotenv 
 - VS Code
 - uv
 ## 3.Environment Setup
   ### Step 1: Initialize the project:
       uv init
       This initializes a Python project.
   ### Step 2: Create a virtual environment:
       uv venv --python 3.11
       This creates an isolated Python environment using Python 3.11.
   ### Step 3: Activate the virtual environment
        For Windows PowerShell:
        .\.venv\Scripts\Activate.ps1
   ### Step 4: Install required dependencies
        uv pip install groq python-dotenv
   ### Step 5: Configure the API key
      Create a .env file in the same directory as the Python script.
      GROQ_API_KEY=your_groq_api_key
      Important: Never upload the actual .env file or API key to GitHub.
 ### 4. Project Structure
      Day01/
       │
       ├── .venv/
       ├── .env
       ├── main.py
       └── pyproject.toml
 ### 5. Understanding the Implementation
  #### Step 1: Import required libraries
      import os
      from pathlib import Path
      from dotenv import load_dotenv
      from groq import Groq
      ---------------------------------------
      os: Access environment variables.
      Path: Work with file and directory paths.
      load_dotenv: Load environment variables from a .env file.
      Groq: Create a client to communicate with the Groq API.
  #### Step 2: Load environment variables
     env_path = Path(__file__).resolve().parent / ".env"
     print("Env file exists:", env_path.exists())
     load_dotenv(dotenv_path=env_path)
     ---------------------------------------------
     Explanation:
      __file__ represents the current Python script.
      resolve() provides the absolute path.
      parent identifies the directory containing the script.
      .env is located in the same directory.
      load_dotenv() loads the environment variables.
  #### Step 3: Read the API key
      my_api_key = os.getenv("GROQ_API_KEY")
      if not my_api_key:
      raise ValueError("API key not found")
      os.getenv() retrieves the API key from environment variables.
      If the key is unavailable, the application raises an error instead of making an API request.
  #### Step 4: Initialize the Groq client
      client = Groq(api_key=my_api_key)
      The client is used to communicate with the Groq API.
      The API key authenticates our application.
  #### Step 5: Select the model
       model = "openai/gpt-oss-120b"
       We specify the model that should generate the response.
      The model ID must be supported and accessible to our Groq API account.  
  #### Step 6: Create a message
     role = "user"
     prompt = "Do you know Rohit Sharma?"
     message = {
      "role": role,
       "content": prompt
     } 
     messages = [message] 
     ----------------------------------
     A chat message contains two important fields:
      role: Identifies the message sender.
      content: Contains the actual message.
     The messages are passed as a list to the chat completion API.  
 #### Step 7: Make the LLM API call
       response = client.chat.completions.create(
       model=model,
       messages=messages
       )
       The API receives the selected model and conversation messages, processes the request and returns a response.
 #### Step 8: Print the response
       print(response)
       This prints the complete response object, including generated choices and usage information.
       To print only the generated answer:
       print(response.choices[0].message.content)
 ### 6. Complete Execution Flow
       1.Initialize the Python project.
       2.Create and activate the virtual environment.
       3.Install the required packages.
       4.Load the API key from the .env file.
       5.Initialize the Groq client.
       6.Select an available LLM model.
       7.Prepare the user message.
       8.Send the API request.
       9.Receive and print the model response.
