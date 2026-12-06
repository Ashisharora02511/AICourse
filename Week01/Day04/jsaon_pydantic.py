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
from pydantic import BaseModel
class Ticket(BaseModel):
   name:str
   email:str
   issue:str
schema=Ticket.model_json_schema()
response_format={
   "type":"json_object"
}
system_prompt=f"""Extract the personal information from the ticket  strictly based on the 
              and give me json output
       {schema}
schema"""
message_system={
   "role":"system",
   "content": system_prompt
}
text="HI my name is ashish arora.I have an i phone which is not working at all.My address is delhi. My email is abc@gmail.com.My contact number is 9050000001"
prompt= f""" This is customer ticket .Please extract personal information this.
          {text}
      
"""
role="user"
#prompt="Do you know Rohit Sharma"
message={
       "role":role,
       "content":prompt
         
         
         }
messages=[message_system,message]
response=client.chat.completions.create(model=model,messages=messages,response_format=response_format)
print(response.choices[0].message.content)
# how to read this json
import json
raw_json=response.choices[0].message.content
data_file=json.loads(raw_json)
ticket=Ticket(**data_file)
print(ticket.name)
print(ticket.issue)