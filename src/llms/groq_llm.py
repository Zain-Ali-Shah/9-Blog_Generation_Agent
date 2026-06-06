from langchain_groq import ChatGroq
from dotenv import load_dotenv

class GroqLLM:
    def __init__(self):
        load_dotenv()
        
    def get_llm(self):
        try:
            llm = ChatGroq(model="llama-3.1-8b-instant")
            return llm
        except Exception as e:
            raise ValueError(f"Error occurred with exception: {e}")