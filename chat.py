import os
from dotenv import load_dotenv
from google import genai

# Load API keys from .env file
load_dotenv()

# Set up our personality and creativity
my_config = {
    "temperature": 0.7,
    "system_instruction": "You are a helpful, friendly AI assistant."
}

# Initialize the client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

print("--- Gemini Chatbot (Streaming Mode) ---")

while True:
    user_input = input("\nYou: ")
    
    if user_input.lower() in ["quit", "exit", "bye"]:
        print("Goodbye!")
        break
        
    print("\nTEJA AI: ", end="", flush=True) # Prepare to print on the same line
    
    try:
        # 1. Use 'generate_content_stream' instead of just 'generate_content'
        response_stream = client.models.generate_content_stream(
            model="gemini-flash-latest",
            contents=user_input,
            config=my_config
        )
        
        # 2. Use a loop to print each piece of text as it arrives
        for chunk in response_stream:
            print(chunk.text, end="", flush=True)
            
        print("\n") # Add a new line when the AI is finished
        
        
    except Exception as e:
        print(f"\nAn error occurred: {e}")
