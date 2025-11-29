import json
from observability import obs

def send_a2a_request(agent_name, payload):
    """
    Simulates sending a request to another agent via a standardized protocol.
    """
    obs.log("A2AProtocol", f"Sending request to {agent_name}", payload)
    
    # Mock response from a "Gift Idea Agent"
    if agent_name == "GiftAgent":
        event_type = payload.get("event_type", "unknown")
        response = {
            "status": "success",
            "data": {
                "gift_suggestion": f"A personalized photo album for {event_type}",
                "estimated_cost": "$30"
            }
        }
        obs.log("A2AProtocol", f"Received response from {agent_name}", response)
        return response
        
    return {"status": "error", "message": "Agent not found"}

def get_gift_suggestion(event):
    """
    Helper to call the GiftAgent.
    """
    payload = {
        "event_type": event['event_name'],
        "recipient_relation": "Parent" # Simplified
    }
    response = send_a2a_request("GiftAgent", payload)
    if response['status'] == 'success':
        return response['data']['gift_suggestion']
    return None
