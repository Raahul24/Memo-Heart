from database import get_person_details
from llm_client import generate_message

def run_writer(event):
    """
    Generates a personalized message for the given event.
    """
    print(f"[Writer Agent] Generating message for event: {event['event_name']} ({event['person_name']})")
    
    person_id = event['person_id']
    person, memories, prefs = get_person_details(person_id)
    
    if not person:
        print(f"[Writer Agent] Error: Person ID {person_id} not found.")
        return None
        
    # Prepare context for LLM
    context = {
        'person_name': person['name'],
        'relation_type': person['relation_type'],
        'event_name': event['event_name'],
        'memories': memories,
        'language': prefs.get('preferred_language', 'English')
    }
    
    # Construct a prompt (simplified for prototype)
    prompt = f"Write a {event['event_name']} message for my {person['relation_type']}, {person['name']}."
    
    message = generate_message(prompt, context)
    return message
