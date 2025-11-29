# MemoHeart: AI-Powered Personal Memory Concierge

**Track:** Concierge Agents
**Submission Type:** GitHub Repository / Kaggle Notebook

## Problem
In our fast-paced lives, maintaining deep personal connections is challenging. We often rely on generic "Happy Birthday" texts or forget important milestones entirely. Existing tools like calendars provide reminders but lack the *context* and *emotional intelligence* to help us celebrate meaningfully. We remember the date, but forget the shared memories that make the relationship special.

## Solution
**MemoHeart** is an AI-powered personal memory concierge that goes beyond simple reminders. It proactively manages your personal relationships by:
1.  **Tracking Events:** Syncing with Google Calendar to ensure no milestone is missed.
2.  **Recalling Context:** Retrieving specific memories (e.g., "She loves orchids", "We met in Rome") to enrich communications.
3.  **Crafting Personalized Messages:** Using an LLM (Gemini) to generate heartfelt, context-aware greetings.
4.  **Multi-Channel Delivery:** delivering messages via the recipient's preferred channel (WhatsApp, Email, Telegram).

## Key Features
MemoHeart demonstrates advanced agentic patterns:
*   **Multi-Agent Architecture:** A robust system of specialized agents (Scheduler, Writer, Delivery) coordinated by a central Orchestrator.
*   **Context Engineering:** Dynamic injection of long-term memories and user preferences into the generative process.
*   **Custom Tools & MCP:** Implementation of a Model Context Protocol (MCP) server to expose calendar and messaging tools.
*   **Observability:** Built-in structured logging, tracing, and metrics to monitor agent health and performance.
*   **Agent Evaluation:** An "LLM-as-a-Judge" evaluator that scores generated messages for tone and relevance before sending.
*   **Agent-to-Agent (A2A) Protocol:** A standardized interface for interacting with external agents (e.g., a Gift Idea Agent).

## Technical Implementation
The project is built with **Python** and follows a modular design:
*   **Database:** SQLite for persistent storage of events, people, and memories.
*   **LLM Integration:** Google Gemini (mocked for prototype) for high-quality content generation.
*   **Tooling:** Custom Python functions wrapped as tools for Calendar and Messaging APIs.
*   **Workflow:** A daily sequential pipeline that checks events, drafts messages, evaluates quality, requests approval, and executes delivery.

## Value & Impact
MemoHeart transforms the chore of "keeping in touch" into an opportunity for meaningful connection. By automating the logistics while enhancing the emotional content, it helps users nurture their relationships with less friction and more heart.
