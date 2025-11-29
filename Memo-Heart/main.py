import sys
import os

# Add the memoheart directory to sys.path
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'memoheart'))

from orchestrator import run_daily_workflow
from seed_data import seed

def main():
    print("=" * 60)
    print("  MemoHeart - AI-Powered Personal Memory Concierge")
    print("  Initializing prototype...")
    print("=" * 60)
    print()
    
    # Seed database with test data
    print("[DATABASE] Seeding database with test data...")
    seed()
    print("-" * 60)
    print()
    
    # Run the daily workflow
    print("[WORKFLOW] Running Daily Workflow...")
    run_daily_workflow()
    print("-" * 60)
    print()
    print("[SUCCESS] Prototype execution finished.")
    print()

if __name__ == "__main__":
    main()
