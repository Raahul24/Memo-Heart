from database import get_events_for_date
from calendar_tool import check_calendar_event, add_calendar_event

def run_scheduler(target_date):
    """
    Checks for events on the target date and ensures they are in the calendar.
    Returns a list of event objects found/processed.
    """
    print(f"[Scheduler Agent] Checking events for {target_date}...")
    events = get_events_for_date(target_date)
    
    if not events:
        print("[Scheduler Agent] No events found.")
        return []
        
    print(f"[Scheduler Agent] Found {len(events)} events.")
    
    for event in events:
        event_name = event['event_name']
        person_name = event['person_name']
        full_event_name = f"{event_name} for {person_name}"
        
        # Sync with Calendar
        in_calendar = check_calendar_event(target_date, full_event_name)
        if not in_calendar:
            print(f"[Scheduler Agent] Event '{full_event_name}' missing from calendar. Adding it.")
            add_calendar_event(target_date, full_event_name, description=f"MemoHeart Reminder: {event_name}")
        else:
            print(f"[Scheduler Agent] Event '{full_event_name}' already in calendar.")
            
    return events
