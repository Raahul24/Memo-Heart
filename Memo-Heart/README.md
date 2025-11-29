# MemoHeart 🎉

**AI-Powered Personal Memory Concierge**

MemoHeart is an intelligent agent designed to help you manage and celebrate personal memories. It tracks important events, recalls shared moments, and composes personalized messages using Google's Gemini AI to keep you connected with loved ones.

## ✨ Features
- **Smart Scheduling**: Automatically syncs events with Google Calendar
- **AI-Powered Messaging**: Uses Google Gemini to generate heartfelt, personalized messages
- **Context-Aware**: References specific past memories (e.g., "Remember our trip to Rome?")
- **Multi-Channel Support**: Sends via WhatsApp, Email, or Telegram based on recipient preference
- **Agent Evaluation**: Built-in "LLM-as-a-Judge" ensures message quality
- **Observability**: Comprehensive logging and metrics for system monitoring
- **A2A Protocol**: Communicates with external agents (e.g., Gift Suggestion Agent)

## 📁 Project Structure
```
memoheart/
├── database.py        # SQLite schema and CRUD
├── orchestrator.py    # Main workflow coordinator
├── scheduler_agent.py # Event checking logic
├── writer_agent.py    # Message generation logic
├── delivery_agent.py  # Message sending logic
├── evaluator_agent.py # Quality assurance agent
├── observability.py   # Logging and metrics
├── a2a_protocol.py    # Agent-to-Agent communication
├── mcp_server.py      # Model Context Protocol simulation
└── ...
main.py                # Entry point
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/memoheart.git
   cd memoheart
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the prototype**:
   ```bash
   python main.py
   ```

### What Happens When You Run It?

The program will:
1. ✅ Initialize the SQLite database (`memoheart.db`)
2. ✅ Seed dummy data with sample events and memories
3. ✅ Check for events happening "tomorrow"
4. ✅ Generate personalized messages using Google Gemini AI
5. ✅ Evaluate message quality
6. ✅ Simulate sending messages via the preferred channel

### Expected Output

You should see output similar to:
```
Initializing MemoHeart Prototype...
Seeding database with test data...
Database initialized at memoheart.db
...
[LLM Client] Using real Gemini API
...
[Generated Draft]:
Happy Birthday, Mom! 🎂 Wishing you a day as beautiful as your garden...

[Evaluator] Score: 10/10. Critique: Perfectly tailored...
[A2A - GiftAgent] Suggestion: A personalized photo album for Birthday
[WhatsApp Tool] Sending message to +1234567890...
[System] Message successfully sent to Mom.
```

## 🔧 Configuration

### API Keys
The Gemini API key is already configured. For production use with real messaging:
- **Google Calendar**: Update `GOOGLE_CALENDAR_API_KEY` in `calendar_tool.py`
- **WhatsApp/Twilio**: Update credentials in `messaging_tools.py`
- **SendGrid (Email)**: Update `SENDGRID_API_KEY` in `messaging_tools.py`
- **Telegram**: Update `TELEGRAM_BOT_TOKEN` in `messaging_tools.py`

### Database
- Default: `memoheart.db` (SQLite)
- Location: Project root directory

## 📦 Dependencies
- `google-generativeai` - Google's Gemini API client

Install all dependencies with:
```bash
pip install -r requirements.txt
```

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'google.generativeai'"
Run: `pip install google-generativeai`

### "No events found"
The seeded data creates an event for "tomorrow". If you want to test with a specific date, modify `seed_data.py` to set the event date.

### Database locked error
Close any other programs that might be accessing `memoheart.db` and try again.

## 📄 License
MIT

## 🎯 Capstone Submission
This project is submitted for the **Google AI Agents Intensive Capstone** (Concierge Agents track).

**Key Features Demonstrated:**
- ✅ Multi-agent systems
- ✅ Custom tools & MCP
- ✅ Context engineering & memory management
- ✅ Observability (logging, tracing, metrics)
- ✅ Agent evaluation
- ✅ A2A protocol
