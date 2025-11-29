from messaging_tools import send_whatsapp, send_email, send_telegram
from database import get_person_details

def run_delivery(event, message):
    """
    Sends the generated message via the user's preferred channel.
    """
    person_id = event['person_id']
    person, _, prefs = get_person_details(person_id)
    
    channel = prefs.get('preferred_channel', 'email').lower()
    person_name = person['name']
    
    print(f"[Delivery Agent] preparing to send to {person_name} via {channel}...")
    
    success = False
    if channel == 'whatsapp':
        if person['contact_phone']:
            success = send_whatsapp(person['contact_phone'], message)
        else:
            print(f"[Delivery Agent] Error: No phone number for {person_name}")
            
    elif channel == 'email':
        if person['contact_email']:
            success = send_email(person['contact_email'], f"Happy {event['event_name']}!", message)
        else:
            print(f"[Delivery Agent] Error: No email for {person_name}")
            
    elif channel == 'telegram':
        if person['contact_telegram']:
            success = send_telegram(person['contact_telegram'], message)
        else:
            print(f"[Delivery Agent] Error: No telegram handle for {person_name}")
            
    else:
        print(f"[Delivery Agent] Unknown channel: {channel}")
        
    return success
