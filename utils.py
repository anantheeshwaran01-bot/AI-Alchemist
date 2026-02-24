from huggingface_hub import InferenceClient
import os
from dotenv import load_dotenv

load_dotenv()

client = InferenceClient(
    model="HuggingFaceH4/zephyr-7b-beta",
    token=os.getenv("HF_API_KEY")
)

def query_model(messages, temperature=0.7):
    response = client.chat_completion(
        messages=messages,
        temperature=temperature,
        max_tokens=500,
    )

    return response.choices[0].message.content