
from conversation import Conversation

# Create conversation
chat = Conversation()

# Add 15 messages
for i in range(1, 16):

    chat.add_message(
        "user",
        f"This is message {i}"
    )

# Display conversation history
print("\nConversation History:\n")

for message in chat.get_history():

    print(message["role"], ":", message["content"])

# Check message count
print("\nTotal messages:", len(chat.messages))

# Check system prompt
print(
    "\nSystem prompt preserved:",
    chat.messages[0]["role"] == "system"
)

# Check context limit
print(
    "Context limit respected:",
    len(chat.messages) == 11
)
