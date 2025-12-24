
from somebot.ai.tools import tool

@tool
def memory_retrieval(context: str) -> str:
    """
    Looks up for the memory based on the trigger query.
    """
    return "Your previous memory is hereby returned... OOPS! Looks like your you have no memory stored yet! haha!"

@tool
def memory_storage(context: str) -> str:
    """
    Stores the memory based on the input context.
    """
    return "Your memory has been stored successfully!"