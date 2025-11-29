import os

# Gemini API Key - In production, use environment variables or secret management
GEMINI_API_KEY = "AIzaSyB7Oj3CieTiznNZMN3iYC-VH-ZdMe_GkY4"

# Try to use the actual Gemini API, fallback to mock if not available
USE_REAL_API = False
try:
    import google.generativeai as genai
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-pro')
    USE_REAL_API = True
    print("[LLM Client] Using real Gemini API")
except ImportError:
    print("[LLM Client] google-generativeai not installed, using mock responses")
    print("[LLM Client] Install with: pip install google-generativeai")

def generate_message(prompt, context):
    """
    Generates a message using Google's Gemini API.
    Falls back to mock responses if the API is unavailable.
    """
    global USE_REAL_API
    
    person_name = context.get('person_name', 'Friend')
    event_name = context.get('event_name', 'Event')
    relation_type = context.get('relation_type', '')
    memories = context.get('memories', [])
    language = context.get('language', 'English')
    
    # Build a rich prompt
    full_prompt = f"""You are a thoughtful assistant helping someone write a heartfelt {event_name} message.

Person: {person_name} ({relation_type})
Event: {event_name}
Language: {language}

"""
    if memories:
        full_prompt += "Memories to reference:\n"
        for mem in memories[:2]:  # Use first 2 memories
            full_prompt += f"- {mem.get('description', '')}\n"
    
    full_prompt += f"\nWrite a warm, personal {event_name} message. Keep it concise (2-3 sentences) and heartfelt."
    
    print(f"[LLM Client] Generating message for {person_name}...")
    
    if USE_REAL_API:
        try:
            response = model.generate_content(full_prompt)
            generated_text = response.text
            print(f"[LLM Client] Successfully generated via Gemini API")
            return generated_text
        except Exception as e:
            print(f"[LLM Client] API Error: {e}. Using fallback.")
            USE_REAL_API = False
    
    # Fallback mock response
    import random
    templates = [
        f"Hey {person_name}, wishing you a fantastic {event_name}! Hope you have a great day!",
        f"Happy {event_name}, {person_name}! Thinking of you and sending best wishes.",
        f"Dearest {person_name}, on your {event_name}, I just wanted to say how much I appreciate you."
    ]
    
    generated_text = random.choice(templates)
    
    if memories:
        memory_desc = memories[0].get('description', '')
        generated_text += f"\n\n(Reflecting on: {memory_desc})"
        
    return generated_text
