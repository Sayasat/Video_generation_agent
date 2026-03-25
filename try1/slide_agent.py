from strands import Agent
from strands.models.gemini import GeminiModel
from schemas import Presentation
from prompts import SYSTEM_PROMPT

def get_slide_agent(api_key: str):
    model = GeminiModel(
        model_id="gemini-2.5-pro",
        client_args={"api_key": api_key},
        params={
            "temperature": 0.4,     
            "max_output_tokens": 4096, 
            "top_p": 0.9,
            "top_k": 40
        }
    )
    
    return Agent(
        model=model,
        system_prompt=SYSTEM_PROMPT,
        structured_output_model=Presentation
    )