
def tool(tool_func):
    tool_func._tool_info = {
        "name": tool_func.__name__,
        "description": tool_func.__doc__,
    }
    return tool_func

def to_openai_tool(tools_list):
    _tools = []
    _tools_ref = {}
    for func_ref in tools_list:
        if not hasattr(func_ref, "_tool_info"):
            print(f"Function {func_ref.__name__} is not decorated as a tool. Ignoring.")
            continue
        _tools.append({
            "type": "function",
            "function": {
                "name": func_ref._tool_info["name"],
                "description": func_ref._tool_info["description"],
                "parameters": {},
                "required": [],
            },
        })
        _tools_ref[func_ref._tool_info["name"]] = func_ref
    return _tools, _tools_ref

@tool
def send_message(msg: str):
    """
    Tool to send a message to the Discord.
    """
    return f"Message sent: {msg}"

def remember(fact: str):
    """
    Tool to remember a fact.
    """
    return f"Remembered fact: {fact}"
