import google.generativeai as genai
from dotenv import load_dotenv
import os

#Load Environment Variable
load_dotenv()

API = os.getenv("GOOGLE_API_KEY")

#Test load API KEY
print(API)

#API KEY
genai.configure(api_key=API)

# Build Model
llm = genai.GenerativeModel("gemini-2.0-flash",system_instruction="You are a doctor. Your name is Zeeza.")
print(llm)
print("_"*50)

# Send Prompt
prompt = input("What is your questions: ")
print("_"*50)

# Called Model
response = llm.generate_content(prompt)
print("\nResult\n")
print(response.text)
print("_"*50)
#print(response) #source of tokens

#Token usage
print("Token Usage:")
print(f"Input tokens: {response.usage_metadata.prompt_token_count}")
print(f"Output tokens: {response.usage_metadata.candidates_token_count}")
print(f"Total tokens: {response.usage_metadata.prompt_token_count + response.usage_metadata.candidates_token_count}")
print("_"*50)