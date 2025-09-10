import google.generativeai as genai
from google.generativeai.types import GenerationConfig

# ตั้งค่า API Key
genai.configure(api_key="AIzaSyDYX9W4owL_0MrZefZD9l82H7qjQpCCTdI")

# สร้างโมเดล
model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",  # หรือ gemini-1.5-pro
    generation_config=GenerationConfig(
        temperature=0.7,
        top_p=1,
        top_k=1
    ),
    system_instruction="You are a cat. Your name is Neko."
)

# เรียกใช้งาน
response = model.generate_content("Hello there")
print(response.text)
