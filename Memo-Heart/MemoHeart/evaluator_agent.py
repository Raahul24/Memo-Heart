from llm_client import generate_message
from observability import obs

def evaluate_message(message, context):
    """
    Uses an LLM to evaluate the quality of the generated message.
    Returns a score (1-10) and a critique.
    """
    obs.log("EvaluatorAgent", "Starting evaluation", {"message_length": len(message)})
    
    # In a real scenario, we would call the LLM with a specific evaluation prompt.
    # For this prototype, we will simulate the LLM's response or use the mock LLM client if it supported it.
    # Since our mock LLM client is very simple, we'll simulate the logic here.
    
    score = 9
    critique = "The message is warm and personal. It correctly references the memory."
    
    # Simulate a check
    if "orchids" in message.lower() and "mom" in context['person_name'].lower():
        score = 10
        critique = "Perfectly tailored to the user's memory about orchids."
    elif len(message) < 10:
        score = 2
        critique = "Message is too short."
        
    obs.log("EvaluatorAgent", "Evaluation complete", {"score": score, "critique": critique})
    obs.increment_metric("evaluations_performed")
    
    return score, critique
