document.addEventListener("DOMContentLoaded", function () {

    // Get HTML elements
    const userInput = document.getElementById("userInput");
    const sendButton = document.getElementById("sendButton");
    const chatMessages = document.getElementById("chatMessages");

    // Check whether required elements exist
    if (!userInput || !sendButton || !chatMessages) {
        console.error("Chatbot HTML elements could not be found.");
        return;
    }

    // Display messages
    function addMessage(message, sender) {

        const messageDiv = document.createElement("div");
        messageDiv.classList.add("message", sender + "-message");

        // Add AI avatar
        if (sender === "bot") {

            const avatar = document.createElement("div");
            avatar.classList.add("message-avatar");
            avatar.textContent = "AI";

            messageDiv.appendChild(avatar);
        }

        // Create message content
        const content = document.createElement("div");
        content.classList.add("message-content");

        const paragraph = document.createElement("p");

        // Preserve line breaks and display plain text safely
        paragraph.textContent = message;

        content.appendChild(paragraph);
        messageDiv.appendChild(content);

        chatMessages.appendChild(messageDiv);

        // Scroll to latest message
        chatMessages.scrollTop = chatMessages.scrollHeight;

        return messageDiv;
    }


    // Send message to Flask backend
    async function sendMessage() {

        const message = userInput.value.trim();

        // Prevent empty messages
        if (!message) {
            return;
        }

        // Hide welcome section
        const welcome = document.querySelector(".welcome-section");

        if (welcome) {
            welcome.style.display = "none";
        }

        // Display user's message
        addMessage(message, "user");

        // Clear input
        userInput.value = "";
        userInput.style.height = "auto";

        // Disable button while waiting
        sendButton.disabled = true;

        // Display loading message
        const loadingMessage = addMessage(
            "Thinking... Please wait.",
            "bot"
        );

        try {

            // Send request to Flask
            const response = await fetch("/chat", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    message: message
                })

            });

            // Read server response
            const data = await response.json();

            // Remove loading message
            loadingMessage.remove();

            // Check for server errors
            if (!response.ok) {
                throw new Error(
                    data.error || "Server error: " + response.status
                );
            }

            // Display AI response
            if (data.response) {

                addMessage(data.response, "bot");

            } else {

                addMessage(
                    "Sorry, I couldn't generate a response. Please try again.",
                    "bot"
                );

            }

        }

        catch (error) {

            // Remove loading message
            loadingMessage.remove();

            console.error("Chatbot Error:", error);

            // Display actual error in chat
            addMessage(
                "Unable to get a response. " + error.message,
                "bot"
            );

        }

        finally {

            // Enable send button again
            sendButton.disabled = false;

            userInput.focus();

        }

    }


    // Send button click
    sendButton.addEventListener("click", sendMessage);


    // Enter key to send message
    userInput.addEventListener("keydown", function (event) {

        if (event.key === "Enter" && !event.shiftKey) {

            event.preventDefault();

            sendMessage();

        }

    });


    // Automatically adjust textarea height
    userInput.addEventListener("input", function () {

        this.style.height = "auto";

        this.style.height = this.scrollHeight + "px";

    });

});