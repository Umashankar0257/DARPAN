"""
utils/memory.py
Chat history / conversation memory management.
"""
from langchain.memory import ConversationBufferWindowMemory
from langchain_core.messages import HumanMessage, AIMessage


def create_memory(k: int = 5) -> ConversationBufferWindowMemory:
    """
    Create a sliding-window conversation memory.
    k=5 means it keeps the last 5 turns (10 messages).
    """
    return ConversationBufferWindowMemory(
        k=k,
        return_messages=True,
        memory_key="chat_history",
        output_key="output",
    )


def format_chat_history(memory: ConversationBufferWindowMemory) -> str:
    """Format memory as a readable string for inclusion in prompts."""
    messages = memory.chat_memory.messages
    if not messages:
        return ""

    formatted = []
    for msg in messages:
        if isinstance(msg, HumanMessage):
            formatted.append(f"Employee: {msg.content}")
        elif isinstance(msg, AIMessage):
            formatted.append(f"Assistant: {msg.content}")
    return "\n".join(formatted)


def get_last_topic(memory: ConversationBufferWindowMemory) -> str:
    """
    Extract the last topic/context from memory.
    Useful for resolving pronouns like 'them', 'it', 'those'.
    """
    messages = memory.chat_memory.messages
    if not messages:
        return ""
    # Return last human message content as context
    for msg in reversed(messages):
        if isinstance(msg, HumanMessage):
            return msg.content
    return ""
