# How to Run MemoHeart

## Quick Start (3 Steps)

### Step 1: Install Dependencies
```bash
pip install google-generativeai
```

### Step 2: Run the Program
```bash
python main.py
```

### Step 3: Check the Output
You should see:
- Database initialization
- Event detection for "tomorrow"
- AI-generated personalized message
- Message quality evaluation
- Simulated message delivery

## What You'll See

The program will:
1. Create a SQLite database (`memoheart.db`)
2. Add test data (Mom's birthday tomorrow, Alex's event another day)
3. Use Google Gemini AI to generate a heartfelt birthday message for Mom
4. Evaluate the message quality (score out of 10)
5. Suggest a gift idea via A2A protocol
6. Simulate sending via WhatsApp

## Troubleshooting

**Problem:** `ModuleNotFoundError: No module named 'google.generativeai'`
**Solution:** Run `pip install google-generativeai`

**Problem:** No events found
**Solution:** The test data creates an event for "tomorrow". Check `seed_data.py` to modify the date.

**Problem:** Unicode/emoji errors on Windows
**Solution:** Already fixed! We removed emojis from console output.

## Testing the Code

To verify everything works:
1. Delete `memoheart.db` if it exists
2. Run `python main.py`
3. Look for "Message successfully sent to Mom"

## GitHub Upload Instructions

See `GITHUB_SETUP.md` for detailed steps to upload this project to GitHub.
