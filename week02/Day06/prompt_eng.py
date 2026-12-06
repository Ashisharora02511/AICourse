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
def llm_ans(prompt):
   message={
      "role":"user",
      "content":prompt
   }
   messages=[message]
   response=client.chat.completions.create(model=model,messages=messages)
   ans=response.choices[0].message.content
   return ans
bad_prompt="""
   #ROLE:
    Your are a support assistant at a mobile/ laptop company
   #TASK
    You have the classify the issue in a category
   #CONSTRAINT
    You have to classify the issue in one of three categories namely billing,technical,return
   #OUTPUT FORMAT
    your answer should be in one word only.The one word should be one of the categories given in constraints
   #Example
    for instance if a user compalin  says he wants refund  then the category is Return.
   #FALLBACK
    if the issue is unrelated to any of the categories mentioned in constraints, then the answer should be OTHER 
    This is a user complaint:
   
    My Girlfriend left me
   
    

"""
#role_prompt=
print(llm_ans(bad_prompt))