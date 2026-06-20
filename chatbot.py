# CodeAlpha Python Programming Internship
# Task 4: Advanced Chatbot
# Author: Naveena C B

import datetime
import random
import re
import os

# ANSI escape codes for coloring console text (works on modern terminals/Windows 10+)
COLOR_RESET = "\033[0m"
COLOR_BOT = "\033[94m"      # Light Blue
COLOR_USER = "\033[92m"     # Light Green
COLOR_SYSTEM = "\033[36m"   # Cyan
COLOR_ERROR = "\033[91m"    # Light Red


def log_chat(speaker, message):
    """
    Logs the conversation turn to a text file with a timestamp.
    
    Parameters:
    speaker (str): Name of the speaker (e.g. User or Chatbot).
    message (str): Text message to log.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_line = f"[{timestamp}] {speaker}: {message}\n"
    try:
        # Write to chat_history.log in append mode
        with open("chat_history.log", "a", encoding="utf-8") as log_file:
            log_file.write(log_line)
    except Exception:
        # Silently ignore write failures to keep the program running
        pass


def greet_user():
    """
    Greets the user, initializes the terminal colors, and queries the user's name.
    
    Returns:
    str: The name of the user.
    """
    # Enable ANSI escape sequences on Windows Command Prompt/PowerShell if needed
    if os.name == 'nt':
        os.system('')

    print(COLOR_SYSTEM + "=" * 55)
    print("         WELCOME TO THE ADVANCED PYTHON CHATBOT        ")
    print("=" * 55 + COLOR_RESET)
    print(COLOR_BOT + "Chatbot: Hello! I am an advanced rule-based chatbot." + COLOR_RESET)
    
    # Prompt user for their name to personalize interactions
    user_name = input(COLOR_USER + "Please enter your name: " + COLOR_RESET).strip()
    if not user_name:
        user_name = "User"
        
    print(COLOR_BOT + f"Chatbot: Nice to meet you, {user_name}!" + COLOR_RESET)
    print(COLOR_BOT + "         Ask me questions, ask for math/time, or type 'help'." + COLOR_RESET)
    print(COLOR_BOT + "         Type 'bye' to exit the conversation." + COLOR_RESET)
    print(COLOR_SYSTEM + "-" * 55 + COLOR_RESET)
    
    # Log the initial interaction
    log_chat("System", "Chatbot initialized.")
    log_chat("Chatbot", f"Hello! Nice to meet you, {user_name}!")
    
    return user_name


def solve_math(cleaned_input):
    """
    Detects if the user input is a basic math query and evaluates the expression.
    Supported operations: addition (+), subtraction (-), multiplication (*), division (/).
    
    Parameters:
    cleaned_input (str): Preprocessed user input.
    
    Returns:
    str or None: Evaluation result message, or None if no math match is found.
    """
    # Look for math patterns like "12 + 4" or "calculate 50 * 2.5"
    math_pattern = r"(?:calculate|what is)?\s*(\d+(?:\.\d+)?)\s*([\+\-\*\/])\s*(\d+(?:\.\d+)?)"
    match = re.search(math_pattern, cleaned_input)
    
    if match:
        num1 = float(match.group(1))
        operator = match.group(2)
        num2 = float(match.group(3))
        
        # Convert float to integer if it represents a whole number (e.g. 5.0 -> 5)
        num1_fmt = int(num1) if num1.is_integer() else num1
        num2_fmt = int(num2) if num2.is_integer() else num2
        
        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                return "I cannot divide by zero! That is mathematically undefined."
            result = num1 / num2
            
        result_fmt = int(result) if isinstance(result, float) and result.is_integer() else round(result, 4)
        return f"{num1_fmt} {operator} {num2_fmt} is {result_fmt}."
        
    return None


def generate_response(user_input, user_name):
    """
    Main response generation function. Preprocesses the input and matches it
    against intents using regex, keywords, and specialized solvers.
    
    Parameters:
    user_input (str): The raw text entered by the user.
    user_name (str): The user's name.
    
    Returns:
    str: The chatbot's reply.
    """
    cleaned_input = user_input.strip().lower()
    
    # Define query matching lists
    greetings = ["hello", "hi", "hey", "greetings", "hola"]
    how_are_you_queries = ["how are you", "how's it going", "how do you do", "how are you doing"]
    name_queries = ["what is your name", "who are you", "your name"]
    bye_queries = ["bye", "goodbye", "exit", "quit"]
    
    # 1. Check for math queries first
    math_response = solve_math(cleaned_input)
    if math_response:
        return math_response
        
    # 2. Check for Date / Time queries
    if any(k in cleaned_input for k in ["time", "current time"]):
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return f"The current system time is {current_time}."
    elif any(k in cleaned_input for k in ["date", "today's date", "current date"]):
        current_date = datetime.datetime.now().strftime("%B %d, %Y")
        return f"Today's date is {current_date}."
        
    # 3. Check for help documentation
    if cleaned_input == "help":
        return ("I can perform the following actions:\n"
                "  - Greet you back (say 'hello' or 'hey')\n"
                "  - Answer how I am doing ('how are you')\n"
                "  - Tell you my name ('what is your name')\n"
                "  - Show the system time/date (ask 'what time is it?' or 'what is the date?')\n"
                "  - Solve simple arithmetic expressions (e.g. 'calculate 15 * 6' or '45 + 5')\n"
                "  - Exit the conversation (say 'bye')")
                
    # 4. Check Standard Intents with keyword/regex matching and randomized responses
    
    # Greetings
    if any(re.search(rf"\b{g}\b", cleaned_input) for g in greetings):
        responses = [
            "Hi! How can I help you?",
            f"Hello {user_name}! What can I do for you today?",
            f"Hey there, {user_name}! Glad to chat with you."
        ]
        return random.choice(responses)
        
    # How are you?
    elif any(q in cleaned_input for q in how_are_you_queries):
        responses = [
            "I'm fine, thanks for asking!",
            f"I'm doing well, {user_name}! Hope you are too.",
            "I'm functioning perfectly, thank you!"
        ]
        return random.choice(responses)
        
    # Name queries
    elif any(q in cleaned_input for q in name_queries):
        responses = [
            "I'm a simple Python chatbot.",
            "My name is Chatbot. I'm a rule-based virtual assistant.",
            "I'm your friendly neighborhood Python chatbot!"
        ]
        return random.choice(responses)
        
    # Exit/Goodbye
    elif any(re.search(rf"\b{b}\b", cleaned_input) for b in bye_queries):
        responses = [
            "Goodbye! Have a great day!",
            f"Bye {user_name}! Talk to you later!",
            f"Farewell, {user_name}! Have a wonderful day."
        ]
        return random.choice(responses)
        
    # Default Fallback for unmatched inputs
    else:
        responses = [
            "Sorry, I don't understand that.",
            "I'm not sure how to respond to that. Type 'help' to see my capabilities.",
            f"Could you rephrase that, {user_name}? I didn't quite catch it."
        ]
        return random.choice(responses)


def main():
    """
    Main loop to run the console chatbot. Captures user input, generates and logs
    the chatbot's responses, and checks for the exit sequence.
    """
    user_name = greet_user()
    
    while True:
        try:
            # Prompt user for input
            user_input = input(COLOR_USER + f"{user_name}: " + COLOR_RESET)
            
            # If the user presses enter with no characters, skip to the next iteration
            if not user_input.strip():
                continue
                
            # Log the user's input
            log_chat(user_name, user_input)
            
            # Generate the response
            response = generate_response(user_input, user_name)
            
            # Print response to console
            print(COLOR_BOT + f"Chatbot: {response}" + COLOR_RESET)
            
            # Log the chatbot's response
            log_chat("Chatbot", response)
            
            # Check for termination condition
            cleaned_input = user_input.strip().lower()
            bye_queries = ["bye", "goodbye", "exit", "quit"]
            if any(re.search(rf"\b{b}\b", cleaned_input) for b in bye_queries):
                break
                
        except (KeyboardInterrupt, EOFError):
            # Gracefully handle Ctrl+C or terminal close event
            exit_msg = "Goodbye! Have a great day!"
            print(COLOR_BOT + f"\nChatbot: {exit_msg}" + COLOR_RESET)
            log_chat("Chatbot", exit_msg)
            break


if __name__ == "__main__":
    main()
