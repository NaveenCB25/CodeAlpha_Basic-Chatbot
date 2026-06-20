# Advanced Rule-Based Chatbot

An advanced, feature-rich console-based rule-based chatbot implemented in Python for the **CodeAlpha Python Programming Internship (Task 4)**. This chatbot interacts with the user continuously, utilizes regular expressions and keyword checks for flexible pattern matching, selects randomized responses, performs calculations, tells date and time, personalizes interactions, and logs conversation transcripts.

---

## Description
This project is a clean, well-documented, and beginner-friendly Python application that implements an advanced conversational assistant operating within the command terminal. By building upon the basic if-elif-else matching structure, the script uses modular functions, pattern containment, dynamic response pools, and string processing to provide interactive conversation. It also integrates calculations, logging, and color-coded outputs.

---

## Features
- **User Personalization**: Queries the user's name on startup and addresses them personally throughout the chat.
- **Flexible Pattern Matching**: Uses regex and substring containment so the user doesn't have to match exact strings (e.g., "Hello chatbot" or "Hey there" both trigger a greeting).
- **Dynamic Randomized Responses**: Features lists of alternative replies for each intent and selects one randomly using Python's `random.choice` to make the conversation feel alive.
- **Arithmetic Solver**: Parses basic math expressions in the user input (e.g., `"calculate 12 * 5"` or `"what is 3.14 + 2.8"`) and evaluates them safely.
- **System Date & Time Retrieval**: Responds dynamically to requests about the current system date and time using Python's `datetime` module.
- **Conversation Logging**: Automatically saves full chat history transcripts (including timestamps, speaker identity, and content) to a local file named `chat_history.log` in the workspace root.
- **Terminal Styling**: Utilizes ANSI escape sequences to output color-coded dialogues (Blue for Chatbot, Green for User, Cyan for System) for enhanced terminal presentation.
- **Modular Code Design**: Organized into dedicated functions for logging, greeting, parsing calculations, response selection, and the main input loop.

---

## Technologies Used
- **Language**: Python 3.x
- **Libraries (Standard Library only)**:
  - `datetime` (for fetching system date and time)
  - `random` (for response pool selections)
  - `re` (for regular expression pattern parsing)
  - `os` (for console styling initialization)

---

## Concepts Used
1. **Functions**: Modularizes logging, greeting, math parsing, responding, and looping.
2. **Loops**: Employs a `while True` loop to keep the chat running continuously.
3. **Control Statements**: Evaluates inputs using logical gates and `if-elif-else` branches.
4. **Regular Expressions (`re` module)**: Searches for patterns like math operators or greeting boundaries.
5. **File I/O**: Opens and appends chat transcripts to a log file (`chat_history.log`).
6. **Console Formatting**: Enhances console interfaces using ANSI colors.

---

## Algorithm
1. **Start**: Initialize the script. Call `greet_user()` to setup terminal colors and print the welcome header.
2. **Name Input**: Prompt the user to enter their name (fallback to `"User"` if empty).
3. **Log Initialization**: Log the session start timestamp and greeting in `chat_history.log`.
4. **Loop Initialization**: Enter the main execution `while True` loop.
5. **Capture & Log Input**: Prompt the user using `input()`, clean the string (trim whitespace), and append to the log file.
6. **Preprocess & Detect Intent**:
   - Check if the input contains a simple math expression (two numbers and an operator `+`, `-`, `*`, `/`). If found, solve it and set response.
   - Check for keywords matching `time` or `date`. Retrieve details from `datetime.now()` if matched.
   - Check if the input corresponds to `"help"`. Retrieve the command menu.
   - Match remaining inputs against keyword lists (greetings, how are you, name queries, exit command) using boundary matching regex:
     - Select a response randomly from the appropriate pool.
     - Inject the user's name where suitable.
   - Fallback to a randomized default error response if no rules match.
7. **Display & Log Response**: Print the chatbot's response in Blue text. Log the response to `chat_history.log`.
8. **Evaluate Exit Condition**: If the user's input matches the exit intent (`bye`, `goodbye`, `exit`, `quit`), break the loop.
9. **End**: Gracefully close and return terminal control.

---

## Folder Structure
```text
BASIC_CHATBOT/
│
├── chatbot.py
├── chat_history.log   # Automatically generated upon running
└── README.md
```

---

## How to Run the Program

1. Make sure Python (version 3.6 or later) is installed on your computer.
2. Open a Command Prompt, PowerShell, or Terminal window.
3. Navigate to the project folder (`BASIC_CHATBOT`):
   ```bash
   cd "d:\Basic Chatbot"
   ```
4. Start the application:
   ```bash
   python chatbot.py
   ```

---

## Sample Input and Output

Below is a demonstration of a sample interaction run in a terminal:

```text
=======================================================
         WELCOME TO THE ADVANCED PYTHON CHATBOT        
=======================================================
Chatbot: Hello! I am an advanced rule-based chatbot.
Please enter your name: Naveena
Chatbot: Nice to meet you, Naveena!
         Ask me questions, ask for math/time, or type 'help'.
         Type 'bye' to exit the conversation.
-------------------------------------------------------
Naveena: Hello there!
Chatbot: Hey there, Naveena! Glad to chat with you.

Naveena: How are you?
Chatbot: I'm fine, thanks for asking!

Naveena: What is your name?
Chatbot: My name is Chatbot. I'm a rule-based virtual assistant.

Naveena: what time is it?
Chatbot: The current system time is 02:30 PM.

Naveena: calculate 15 * 6
Chatbot: 15 * 6 is 90.

Naveena: Help
Chatbot: I can perform the following actions:
  - Greet you back (say 'hello' or 'hey')
  - Answer how I am doing ('how are you')
  - Tell you my name ('what is your name')
  - Show the system time/date (ask 'what time is it?' or 'what is the date?')
  - Solve simple arithmetic expressions (e.g. 'calculate 15 * 6' or '45 + 5')
  - Exit the conversation (say 'bye')

Naveena: Unknown text
Chatbot: Could you rephrase that, Naveena? I didn't quite catch it.

Naveena: bye
Chatbot: Bye Naveena! Talk to you later!
```

---

## Author
**Naveena C B**  
*CodeAlpha Python Programming Intern*
