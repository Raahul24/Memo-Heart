from database import init_db, add_person, add_event, add_memory, add_preference
from datetime import datetime, timedelta

def seed():
    init_db()
    
    # Calculate tomorrow's date for testing
    tomorrow = datetime.now() + timedelta(days=1)
    tomorrow_str = tomorrow.strftime("%Y-%m-%d")
    
    print(f"Seeding data for testing. Tomorrow is {tomorrow_str}")

    # Person 1: Mom
    p1 = add_person("Mom", "Parent", email="mom@example.com", phone="+1234567890")
    add_event(p1, "Birthday", tomorrow_str) # Event for tomorrow
    add_memory(p1, "She loves orchids.", place="Home garden")
    add_memory(p1, "We went to Italy together in 2018.", date="2018-06-15", place="Rome")
    add_preference(p1, language="English", channel="whatsapp", notify=True)

    # Person 2: Best Friend
    p2 = add_person("Alex", "Best Friend", telegram="@alex_bestie")
    add_event(p2, "Friendversary", "2020-11-25") # Some other date
    add_memory(p2, "Met at the coffee shop on 5th street.", date="2015-08-20")
    add_preference(p2, language="Spanish", channel="telegram", notify=True)

    print("Database seeded successfully.")

if __name__ == "__main__":
    seed()
