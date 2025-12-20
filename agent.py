# ==============================================================================
# IMPORTS: Required libraries for the AI Agent
# ==============================================================================

# transformers: Hugging Face library that provides pre-trained NLP models
# pipeline: High-level API to easily use pre-trained models for various tasks
from transformers import pipeline

# re: Regular expressions library for pattern matching and text parsing
import re

# datetime: Library for working with dates and times
import datetime

# ==============================================================================
# MODEL INITIALIZATION: Setting up the language model
# ==============================================================================

# Create a text-to-text generation pipeline using Google's FLAN-T5-Large model
# This model is designed to understand instructions and generate appropriate responses
llm = pipeline(
    "text2text-generation",  # Task type: converting input text to output text
    model="google/flan-t5-large",  # Pre-trained model from Google
    max_length=128  # Maximum number of tokens (words/subwords) in the output
)
# Note: The model is downloaded on first run and cached for future use

# ==============================================================================
# MAIN PROGRAM START
# ==============================================================================

# Display welcome message to the user
print("AI Agent (type 'exit' to quit)")

# ==============================================================================
# TOOL FUNCTIONS: Specialized functions for different tasks
# ==============================================================================

def calculator_tool(text):
    """
    Performs mathematical calculations from user input.
    
    Args:
        text (str): User input containing a math expression
        
    Returns:
        str: Result of the calculation or error message
        
    Example:
        Input: "What is 5 + 3?"
        Output: "8"
    """
    try:
        # Use regex to extract numbers and operators (+, -, *, /) from the text
        # r"[0-9]+|[\+\-\*\/]" matches sequences of digits OR math operators
        exp = re.findall(r"[0-9]+|[\+\-\*\/]", text)
        
        # Join the extracted parts and evaluate the mathematical expression
        # eval() executes the string as Python code (safe here with filtered input)
        return str(eval("".join(exp)))
    
    except:
        # If anything goes wrong (invalid expression, division by zero, etc.)
        return "I couldn't calculate."

def chat_tool():
    """
    Handles general conversational queries using the language model.
    
    Returns:
        str: Generated response from the AI model
        
    Example:
        Input: "What is the capital of France?"
        Output: "Paris"
    """
    # Create a prompt asking the model to answer the user's question
    prompt = f"Answer the following question: {user_input}"
    
    # Send the prompt to the language model and extract the generated text
    # llm() returns a list of dictionaries; [0]['generated_text'] gets the first result
    # strip() removes any leading/trailing whitespace
    return llm(prompt)[0]['generated_text'].strip()

def date_time_tool():
    """
    Returns the current time in HH:MM:SS format.
    
    Returns:
        str: Current time as a string
        
    Example:
        Output: "14:30:45"
    """
    # Get current datetime and format it to show only hours:minutes:seconds
    return datetime.datetime.now().strftime("%H:%M:%S")

# ==============================================================================
# DECISION AGENT: Routes user input to the appropriate tool
# ==============================================================================

def decide_and_act(user_input):
    """
    Analyzes user input and routes it to the appropriate tool function.
    
    This is the "brain" of the agent that decides which tool should handle
    the user's request based on the content and intent of the input.
    
    Args:
        user_input (str): The user's message or question
        
    Returns:
        str: Response from the selected tool
        
    Flow:
        1. Send the user input to the LLM with specific instructions
        2. LLM decides which tool to use based on the input
        3. Execute the chosen tool and return its result
    """
    # Create a detailed prompt for the decision-making LLM
    # This prompt teaches the model to act as a router/classifier
    prompt = f"""You are a decision agent. Your ONLY job is to select the correct tool.

OUTPUT RULES:
- You must respond with EXACTLY one of these three options:
  calculator_tool()
  date_time_tool()
  chat_tool()
- Do NOT answer the question
- Do NOT add explanations
- Do NOT add punctuation except ()
- Output ONLY the tool name

TOOL SELECTION CRITERIA:
1. calculator_tool() - ONLY when user asks for mathematical calculations with numbers and operators (+, -, *, /)
2. date_time_tool() - ONLY when user asks for current time, date, or time-related information
3. chat_tool() - Use for ALL other inputs: greetings, questions, facts, conversations, anything not math or time

Now decide:
User: "{user_input}"
Tool:"""
    
    # Send the prompt to the language model to get a decision
    decision = llm(prompt)
    
    # Extract the tool name from the model's response
    response_text = decision[0]['generated_text'].strip()
    
    # Debug output to show what the LLM decided (helpful for troubleshooting)
    print(f"DEBUG - LLM Response: '{response_text}'")
    
    # Match the response to the appropriate tool and execute it
    # Using Python's match-case statement (similar to switch-case in other languages)
    match response_text:
        case "calculator_tool()":
            # User wants to perform a calculation
            return calculator_tool(user_input)
        
        case "date_time_tool()":
            # User wants to know the current time
            return date_time_tool()
        
        case _:
            # Default case: if it's neither calculator nor time, use chat
            # This handles typos, unexpected responses, or general questions
            return chat_tool()

# ==============================================================================
# MAIN INTERACTION LOOP: Handles user conversation
# ==============================================================================

# Infinite loop to continuously interact with the user
while True:
    # Get input from the user
    user_input = input("You: ")
    
    # Check if user wants to exit the program
    if user_input.lower() == "exit":
        print("Agent: Bye!")
        break  # Exit the loop and end the program
    
    # Process the user's input through the decision agent
    # This will route to the appropriate tool and get a response
    response = decide_and_act(user_input)
    
    # Display the agent's response to the user
    print(f"Agent: {response}")
