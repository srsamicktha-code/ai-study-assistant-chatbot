# Conversation Memory for AI Study Assistant

class ConversationMemory:

    def __init__(self):
        self.conversations = {}

    # Create a new conversation
    def create_conversation(self, session_id):
        if session_id not in self.conversations:
            self.conversations[session_id] = []

    # Store user message
    def add_user_message(self, session_id, message):

        self.create_conversation(session_id)

        self.conversations[session_id].append({
            "role": "user",
            "content": message
        })

    # Store AI response
    def add_ai_message(self, session_id, message):

        self.create_conversation(session_id)

        self.conversations[session_id].append({
            "role": "assistant",
            "content": message
        })

    # Retrieve conversation history
    def get_history(self, session_id):

        self.create_conversation(session_id)

        return self.conversations[session_id]

    # Clear conversation history
    def clear_history(self, session_id):

        self.conversations[session_id] = []