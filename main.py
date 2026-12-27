from dotenv import load_dotenv 
from langchain_mistralai import ChatMistralAI
load_dotenv()

model = ChatMistralAI(model_name="mistral-small-2603")

result = model.invoke ("Hello, how are you?")

print(result.content)