
from prompts import SYSTEM_PROMPT


class Conversation:

    # Maximum number of user and assistant messages
    MAX_MESSAGES = 10

    def __init__(self):

        # System prompt is always preserved
        self.messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

    # Add a new message
    def add_message(self, role, content):

        self.messages.append({
            "role": role,
            "content": content
        })

        # Manage conversation context
        self.trim_history()

    # Keep only the latest 10 messages
    def trim_history(self):

        # Preserve system messages
        system_messages = [
            message for message in self.messages
            if message["role"] == "system"
        ]

        # Get user and assistant messages
        chat_messages = [
            message for message in self.messages
            if message["role"] != "system"
        ]

        # Keep only the latest 10 messages
        chat_messages = chat_messages[-self.MAX_MESSAGES:]

        # Rebuild conversation history
        self.messages = system_messages + chat_messages

    # Return conversation history
    def get_history(self):
        return self.messages
