from conversation import Conversation

conversation = Conversation()

conversation.add_message("user", "What is Python?")
conversation.add_message("assistant", "Python is a programming language.")

print(conversation.get_history())