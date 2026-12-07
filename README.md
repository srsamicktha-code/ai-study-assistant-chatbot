# AI Study Assistant Chatbot

## About the Project

I created this project as part of my internship. The main idea of this project is to develop a chatbot that can help students with their studies.

Students can ask questions related to different subjects, programming, mathematics, and other topics. The chatbot uses the Google Gemini API to understand the questions and generate answers.

I have developed a web-based interface where users can type their questions and receive answers from the chatbot.

## Technologies Used

- Python – For backend development.
- Flask – To connect the frontend and backend.
- Google Gemini API – To generate AI responses.
- HTML – To create the webpage structure.
- CSS – To design the chatbot interface.
- JavaScript – To handle user messages and chatbot responses.

## Features

1. Users can ask questions on different topics.
2. The chatbot provides answers using Google Gemini.
3. It can understand follow-up questions using previous conversation history.
4. Answers are provided in simple English.
5. Responses are organized using headings, bullet points, and numbered points wherever appropriate.
6. The interface displays messages between the user and the chatbot.
7. It displays a message when the chatbot is generating a response.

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
├── venv/
├── .gitignore
├── .env
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Install the required packages

Open the project folder in VS Code and run the following command in the terminal:

```bash
py -m pip install -r requirements.txt
```

### 2. Set up the Gemini API key

Create a `.env` file in the main project folder and add your Gemini API key.

```env
GEMINI_API_KEY=your_api_key
```

### 3. Run the application

Open the VS Code terminal and execute:

```bash
py backend/app.py
```

### 4. Open the chatbot

After starting the Flask server, open the following address in your browser:

```text
http://127.0.0.1:5000
```

The chatbot interface will open, and you can start asking questions.

## Sample Questions for Testing

The following questions can be used to test the chatbot:

1. What is Machine Learning?
2. Can you give me an example?
3. What was my previous question?
4. What is Python?
5. Explain the advantages of Python.
6. Give me an example of Python code.

## Testing

I tested the chatbot with different questions to check whether it provides correct answers and understands previous messages.

The main things I checked were:

- Whether the chatbot gives relevant answers.
- Whether it understands follow-up questions.
- Whether it remembers previous questions.
- Whether the answers are displayed properly.
- Whether it responds to programming-related questions.

The test results are recorded in the `tests` folder.

## Future Improvements

Some features that can be added to this project in the future are:

- Option to clear the conversation.
- Saving previous chat history.
- Uploading documents and asking questions from them.
- Generating short notes from study materials.
- Improving error handling and response reliability.

## Conclusion

Through this project, I got the opportunity to work with Python, Flask, JavaScript, and the Google Gemini API.

I also learned how to connect an AI API with a web application and how conversation history can be used to understand follow-up questions.

This project helped me understand the basic development process of an AI chatbot.

## Screenshots

### AI Response
![AI Response](screenshots/chat-response.png)

### Conversation Memory
![Conversation Memory](screenshots/conversation-memory.png)
