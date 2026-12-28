from dotenv import load_dotenv 
from langchain.chat_models import init_chat_model
load_dotenv()

model = init_chat_model(
    "openai/gpt-oss-120b",
    temperature=1,
    model_provider="groq",
    max_tokens=200,)

result = model.invoke ("Hello, how are you?")

print(result.content)