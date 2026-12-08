import os 
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()


class LLMProvider:
    def __init__(self, model: str = None, **kwargs):
        self.model = model
        self.kwargs = kwargs

    def get_model(self):
        return init_chat_model(model=self.model, **self.kwargs)

