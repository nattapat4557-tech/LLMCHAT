import google.generativeai as genai
from google.generativeai.types import GenerationConfig

# API_KEY
genai.configure(api_key="AIzaSyDYX9W4owL_0MrZefZD9l82H7qjQpCCTdI")

#Source of Model
#model = genai.models.get(model="gemini-2.0-flash")
#print(f"{model.input_token_limit=}")
#print(f"{model.output_token_limit=}")
#ทำไมใช้ไม่ได้ งง?

# Build Model
llm = genai.GenerativeModel(
    "gemini-2.0-flash",
    system_instruction="You are a doctor. Your name is Zeeza.",
    generation_config=GenerationConfig(temperature=0.7)
    )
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