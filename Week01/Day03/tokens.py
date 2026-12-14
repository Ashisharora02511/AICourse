import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
# get api key from enviroment
env_path = Path(__file__).resolve().parent / ".env"

print("Env file exists:", env_path.exists())

load_dotenv(dotenv_path=env_path)

my_api_key = os.getenv("GROQ_API_KEY")

print("API key loaded:", my_api_key is not None)
my_api_key=os.getenv("GROQ_API_KEY")
if not my_api_key:
  raise ValueError("API Error")
# register yourselef as client
client=Groq(api_key=my_api_key)
model="openai/gpt-oss-120b"
role="user"
prompt="Suggest me a name "
message_system = {
    "role": "system",
     "content": "You are a senior Java developer."
}
message=   {
        "role": "user",
        "content": "Explain HashMap."
    }
messages=[message_system,message]
# temperature is by default zero meaning safe 
response=client.chat.completions.create(model=model,messages=messages,temperature=1)
print(response.choices[0].message.content)
print("Response:", response.choices[0].message.content)

print("Input Tokens:", response.usage.prompt_tokens)

print("Output Tokens:", response.usage.completion_tokens)

print("Total Tokens:", response.usage.total_tokens)