from langchain_core.tools import tool


@tool
def multiply(a: int, b: int) -> int:
    """Multiply two integers."""
    return a * b


@tool
def get_current_city() -> str:
    """Return a fixed city for demo purposes."""
    return "Beijing"
