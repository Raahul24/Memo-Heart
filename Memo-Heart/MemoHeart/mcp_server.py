from calendar_tool import check_calendar_event, add_calendar_event
from messaging_tools import send_whatsapp, send_email, send_telegram
from observability import obs

# MCP Tool Definitions
TOOLS = {
    "check_calendar": check_calendar_event,
    "add_calendar": add_calendar_event,
    "send_whatsapp": send_whatsapp,
    "send_email": send_email,
    "send_telegram": send_telegram
}

def list_tools():
    """
    Returns a list of available tools in MCP format.
    """
    return [
        {"name": "check_calendar", "description": "Check if event exists"},
        {"name": "add_calendar", "description": "Add event to calendar"},
        {"name": "send_whatsapp", "description": "Send WhatsApp message"},
        {"name": "send_email", "description": "Send Email"},
        {"name": "send_telegram", "description": "Send Telegram message"}
    ]

def call_tool(tool_name, arguments):
    """
    Executes a tool via the MCP interface.
    """
    obs.log("MCPServer", f"Tool call received: {tool_name}", arguments)
    
    if tool_name in TOOLS:
        try:
            # Unpack arguments assuming they match the function signature
            # In a real MCP, we'd validate against schema
            result = TOOLS[tool_name](**arguments)
            obs.log("MCPServer", f"Tool execution successful: {tool_name}")
            return {"content": [{"type": "text", "text": str(result)}]}
        except Exception as e:
            obs.log("MCPServer", f"Tool execution failed: {tool_name}", {"error": str(e)})
            return {"isError": True, "content": [{"type": "text", "text": str(e)}]}
    else:
        return {"isError": True, "content": [{"type": "text", "text": "Tool not found"}]}
