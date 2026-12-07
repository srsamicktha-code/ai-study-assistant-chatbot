import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Locate the main project directory
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# Get Gemini API key
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Connect to Gemini
client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"


# Generate AI Study Assistant responses
def get_gemini_response(user_message, conversation_history=None):

    try:
        contents = []

        # Add previous conversation history
        if conversation_history:
            for message in conversation_history:

                role = message["role"]

                if role == "assistant":
                    role = "model"

                contents.append({
                    "role": role,
                    "parts": [
                        {"text": message["content"]}
                    ]
                })

        # Instructions for generating well-formatted answers
        instructions = """
You are an intelligent and friendly AI Study Assistant.

Your purpose is to help school and college students understand
subjects, concepts, programming, mathematics and technology.

RESPONSE STYLE:

1. Use simple, clear and understandable English.
2. Explain concepts step by step.
3. Avoid huge paragraphs.
4. Divide answers into meaningful headings.
5. Use bullet points (•) to explain important points.
6. Use numbered lists for steps, procedures and sequences.
7. Keep paragraphs short, preferably 2-3 sentences.
8. Give practical and easy-to-understand examples.
9. Highlight important terms using clear headings.
10. Provide detailed explanations when the question requires them.
11. Avoid unnecessary information and repeated sentences.
12. Answer follow-up questions using the previous conversation context.
13. If the question is simple, give a short and direct answer.
14. If the question is complex, explain it in smaller sections.
15. For programming questions, explain the logic and provide
    relevant code examples.
16. For comparison questions, organize the differences clearly.
17. End with a short summary when it is useful.

FORMATTING RULES:

1. Do not write the entire answer as one paragraph.
2. Do not use Markdown symbols such as **, ###, or ---.
3. Use CAPITAL LETTERS for main headings.
4. Use bullet points and numbered points wherever appropriate.
5. Keep enough spacing between different sections.
6. Make the answer easy to read on a chatbot screen.

IMPORTANT:

Do not give unnecessarily long answers.
Do not sacrifice important information just to make an answer short.
Choose the best format according to the student's question.
Be accurate, helpful, friendly and educational.
"""

        # Add the current question and instructions
        contents.append({
            "role": "user",
            "parts": [
                {
                    "text": (
                        instructions
                        + "\n\nSTUDENT'S QUESTION:\n"
                        + user_message
                    )
                }
            ]
        })

        # Generate response using Gemini
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=contents
        )

        generated_text = response.text

        if not generated_text:
            return "Sorry, I couldn't generate a response. Please try again."

        return generated_text.strip()

    except Exception as error:

        print("Gemini API Error:", error)

        return "Sorry, I am unable to generate a response right now. Please try again."


# Test the chatbot and conversation memory
if __name__ == "__main__":

    print("AI STUDY ASSISTANT")
    print("Type 'exit' to end the conversation.")

    history = []

    while True:

        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            print("\nConversation ended.")
            break

        if not question:
            continue

        print("\nAI is thinking...\n")

        answer = get_gemini_response(question, history)

        print("\nAI STUDY ASSISTANT:\n")
        print(answer)

        # Store successful responses in conversation history
        if not answer.startswith("Sorry, I am unable"):
            history.append({
                "role": "user",
                "content": question
            })

            history.append({
                "role": "assistant",
                "content": answer
            })