# AI Study Assistant Chatbot

## About the Project

I created this AI Study Assistant Chatbot as part of my internship project.

The main idea of this project is to create a chatbot that helps students with their studies. Students can ask questions related to academics, programming, mathematics and other topics.

I used the Google Gemini API to generate answers. The chatbot also maintains conversation history so that users can ask follow-up questions.

## Technologies Used

- Python
- Flask
- Google Gemini API
- HTML
- CSS
- JavaScript

## Features

- Ask questions and receive AI-generated answers.
- Supports follow-up questions.
- Maintains conversation history during the session.
- Provides explanations in simple English.
- Displays answers in a readable format.
- Interactive chat interface.
- Loading indicator while generating responses.

## Project Folder Structure

```text
ai chatbot application/
│
├── backend/
│   ├── app.py
│   ├── chatbot.py
│   ├── llm_handler.py
│   └── memory.py
│
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── tests/
│   └── test_questions.md
│
├── ScreenShots/
│   ├── chat-response.png
│   └── conversation-memory.png
│
├── venv/
├── .env
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/srsamicktha-code/ai-study-assistant-chatbot.git
```

### 2. Open the Project Folder

```bash
cd ai-study-assistant-chatbot
```

### 3. Create a Virtual Environment

```bash
py -m venv venv
```

### 4. Activate the Virtual Environment

```powershell
.\venv\Scripts\Activate
```

### 5. Install the Required Packages

```bash
py -m pip install -r requirements.txt
```

### 6. Configure the Gemini API Key

Create a `.env` file in the main project folder.

Add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your own API key.

### 7. Run the Application

```bash
py backend/app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

## Screenshots

### AI Response

![AI Response](ScreenShots/chat-response.png)

### Conversation Memory

![Conversation Memory](ScreenShots/conversation-memory.png)

## Testing

I tested the chatbot using different types of questions.

The testing included:

- Basic questions.
- Follow-up questions.
- Conversation history.
- Programming questions.
- Answer formatting.
- Error handling.

The test questions and results are available in `tests/test_questions.md`.

## Future Improvements

- Add an option to clear the conversation.
- Store previous conversations permanently.
- Add document upload functionality.
- Improve error handling.
- Add more study-related features.

## Conclusion

Through this project, I learned how to connect a Python application with an AI API and build a web-based chatbot.

I also got practical experience with Flask, frontend development, API integration and conversation memory.
