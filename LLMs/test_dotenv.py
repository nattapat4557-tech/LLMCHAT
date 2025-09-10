import os
from dotenv import load_dotenv


#Load Environment Variable
load_dotenv()

#Test load API KEY
print("API KEY:", os.getenv('GEMINI_API_KEY'))

