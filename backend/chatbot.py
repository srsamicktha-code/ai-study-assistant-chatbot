from llm_handler import get_gemini_response


def get_chatbot_reply(user_message, conversation_history=None):
    response = get_gemini_response(
        user_message,
        conversation_history
    )

    return response