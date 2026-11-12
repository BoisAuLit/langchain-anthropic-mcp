import dataclasses
import json
from rich.console import Console
from rich.theme import Theme
from rich.json import JSON
from rich.panel import Panel

def ppm(message):
    """Pretty print all details of a LangChain message."""
    data = {
        "type": message.__class__.__name__,
        "content": message.content,
        "additional_kwargs": message.additional_kwargs,
        "response_metadata": message.response_metadata,
        "id": message.id,
        "tool_calls": message.tool_calls if hasattr(message, "tool_calls") else [],
        "invalid_tool_calls": message.invalid_tool_calls
        if hasattr(message, "invalid_tool_calls")
        else [],
        "usage_metadata": dict(message.usage_metadata)
        if message.usage_metadata
        else None,
    }
    print(json.dumps(data, indent=2, default=str))


def ppms(messages):
    """Pretty print messages from LangChain (list) or LangGraph (dict with 'messages' key)."""
    # Handle LangGraph state dict
    if isinstance(messages, dict):
        messages = messages["messages"]

    # Handle single message object (not a list)
    if not isinstance(messages, list):
        messages = [messages]

    for i, msg in enumerate(messages):
        print(f"\n--- Message {i + 1} ---")

        # Handle plain strings (e.g. raw prompt strings in a message list)
        if isinstance(msg, str):
            print(f"Type: str")
            print(f"Content: {msg}")
            continue

        print(f"Type: {msg.__class__.__name__}")
        print(f"ID: {msg.id}")

        if hasattr(msg, "content") and msg.content:
            print(f"Content: {msg.content}")

        if hasattr(msg, "tool_calls") and msg.tool_calls:
            print("Tool Calls:")
            for tc in msg.tool_calls:
                print(f"  - name: {tc['name']}")
                print(f"    args: {tc['args']}")

        if hasattr(msg, "name"):
            print(f"Tool Name: {msg.name}")

        if hasattr(msg, "usage_metadata") and msg.usage_metadata:
            print("Usage:")
            print(msg.usage_metadata)

from rich.console import Console
from rich.theme import Theme
from rich.json import JSON
from rich.panel import Panel

# 全局 console（只初始化一次）
_custom_theme = Theme({
    "json.key": "bold bright_white",
    "json.str": "bold bright_yellow",
    "json.string": "bold bright_yellow",
    "json.number": "bright_cyan",
    "json.bool": "bright_magenta",
    "json.true": "bright_magenta",
    "json.false": "bright_magenta",
    "json.null": "bold bright_red",
})

_console = Console(theme=_custom_theme)


def _to_data(obj):
    """递归地把任意对象转成 JSON 能表示的 dict / list / 基本类型。"""
    if obj is None or isinstance(obj, (str, int, float, bool)):
        return obj
    # NamedTuple（如 LangGraph 的 StateSnapshot）：要在 tuple 之前判断，否则会变成没有字段名的 list
    if isinstance(obj, tuple) and hasattr(obj, "_asdict"):
        return {k: _to_data(v) for k, v in obj._asdict().items()}
    if isinstance(obj, dict):
        return {str(k): _to_data(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple, set, frozenset)):
        return [_to_data(v) for v in obj]
    # Pydantic v2（LangChain 消息等）；v1 的 .dict() 作为后备
    for method in ("model_dump", "dict"):
        if hasattr(obj, method):
            try:
                return _to_data(getattr(obj, method)())
            except Exception:
                pass
    if dataclasses.is_dataclass(obj) and not isinstance(obj, type):
        return _to_data(dataclasses.asdict(obj))
    return str(obj)


def debug(obj, title="🧠 Debug", width=None):
    """
    Pretty print any object (Item, dict, state, StateSnapshot, message, etc.) in a readable JSON format.

    Args:
        obj: Any object (Item, dict, list, NamedTuple, Pydantic model, etc.)
        title: Optional title for the output panel
        width: Optional panel width in characters (default: rich's detected width)
    """
    json_view = JSON.from_data(_to_data(obj))
    # rich 的 JSON 默认 no_wrap=True，超宽部分会被裁掉；改成折行显示
    json_view.text.no_wrap = False
    json_view.text.overflow = "fold"

    _console.print(
        Panel(
            json_view,
            title=title,
            border_style="cyan",
        ),
        width=width,
    )
