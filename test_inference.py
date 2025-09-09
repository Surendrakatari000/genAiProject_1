# test_inference.py
from huggingface_hub import InferenceClient
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
token = os.getenv("HUGGING_FACE")

# Initialize the InferenceClient
client = InferenceClient(token=token)

def get_llm_response(user_input, model_name="mistralai/Mistral-7B-Instruct-v0.2", chat_history=[]):
    """
    Generates a response from the LLM based on user input and chat history.
    """
    # Prepend the chat history to the user's new message
    messages = chat_history + [{"role": "user", "content": user_input}]
    
    try:
        # Use a streaming response for a better user experience
        response_stream = client.chat_completion(
            messages=messages,
            model=model_name,
            max_tokens=500,
            stream=True
        )

        # Yield each chunk of the response as it arrives
        full_response = ""
        for chunk in response_stream:
            token = chunk.choices[0].delta.content
            if token:
                full_response += token
                yield token
                
    except Exception as e:
        # Yield an error message if something goes wrong
        yield f"An error occurred: {e}"