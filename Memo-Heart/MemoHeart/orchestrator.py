from datetime import datetime, timedelta
from scheduler_agent import run_scheduler
from writer_agent import run_writer
from delivery_agent import run_delivery
from database import get_person_details
from observability import obs
from evaluator_agent import evaluate_message
from a2a_protocol import get_gift_suggestion

def run_daily_workflow(target_date=None):
    """
    Main entry point for the daily agent workflow.
    """
    obs.start_trace()
    obs.log("Orchestrator", "Starting daily workflow")
    
    if target_date is None:
        target_date = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
        
    print(f"\n=== Starting MemoHeart Daily Workflow for {target_date} ===\n")
    
    # 1. Scheduler: Check events and sync calendar
    events = run_scheduler(target_date)
    
    if not events:
        print("No events to process.")
        obs.log("Orchestrator", "No events found")
        return

    # 2. Process each event
    for event in events:
        print(f"\n--- Processing Event: {event['event_name']} for {event['person_name']} ---")
        obs.log("Orchestrator", "Processing event", {"event": event['event_name'], "person": event['person_name']})
        
        # 3. Writer: Generate Message
        message = run_writer(event)
        print(f"\n[Generated Draft]:\n{message}\n")
        
        # 3.5 [NEW] Evaluator Agent
        score, critique = evaluate_message(message, {'person_name': event['person_name']})
        print(f"[Evaluator] Score: {score}/10. Critique: {critique}")
        
        if score < 5:
            print("[Evaluator] Warning: Message quality is low. (Skipping regeneration for prototype)")
            obs.log("Orchestrator", "Low quality message detected", {"score": score})

        # 3.6 [NEW] A2A: Gift Suggestion
        gift_idea = get_gift_suggestion(event)
        if gift_idea:
            print(f"[A2A - GiftAgent] Suggestion: {gift_idea}")
            obs.log("Orchestrator", "Gift suggestion received", {"gift": gift_idea})
        
        # 4. Check Preferences for Notification
        person_id = event['person_id']
        _, _, prefs = get_person_details(person_id)
        
        notify = prefs.get('notify_user_before_send', True)
        
        approved = True
        if notify:
            print(f"[Notification] User approval required for {event['person_name']}.")
            print("[Notification] Simulating user approval... APPROVED.")
            approved = True
            
        if approved:
            # 5. Delivery: Send Message
            offset = prefs.get('schedule_offset_hours', 6)
            print(f"[Scheduler] Scheduling delivery {offset} hours before event... (Simulated immediate send)")
            
            success = run_delivery(event, message)
            if success:
                print(f"[System] Message successfully sent to {event['person_name']}.")
                obs.increment_metric("messages_sent")
            else:
                print(f"[System] Failed to send message to {event['person_name']}.")
                obs.increment_metric("messages_failed")
        else:
            print(f"[System] Message for {event['person_name']} was not approved.")

    print("\n=== Daily Workflow Complete ===")
    obs.log("Orchestrator", "Workflow complete", {"metrics": obs.get_metrics()})

if __name__ == "__main__":
    run_daily_workflow()
