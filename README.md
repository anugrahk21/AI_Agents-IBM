# AI Agent with Tool Selection

A simple yet powerful AI agent that intelligently routes user queries to specialized tools using Google's FLAN-T5-Large language model. The agent can handle mathematical calculations, provide time information, and answer general questions through natural conversation.

## 🌟 Features

- **Intelligent Tool Routing**: Automatically selects the appropriate tool based on user input
- **Calculator Tool**: Performs mathematical calculations with support for basic operators (+, -, *, /)
- **Date/Time Tool**: Provides current time information
- **Chat Tool**: Handles general conversational queries using a pre-trained language model
- **Natural Language Understanding**: Uses Google's FLAN-T5-Large model for decision-making and responses

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- pip package manager

### Installation

1. Clone the repository:
```bash
git clone https://github.com/anugrahk21/AI_Agents-IBM.git
cd AI_Agents-IBM
```

2. Install required dependencies:
```bash
pip install transformers torch
```

3. Run the agent:
```bash
python agent.py
```

## 💻 Usage

Simply run the agent and start typing your queries. The agent will automatically determine which tool to use based on your input.

### Sample Output

```
AI Agent (type 'exit' to quit)
You: what is 7*6?
DEBUG - LLM Response: 'calculator_tool()'
Agent: 42
You: what is the time?
DEBUG - LLM Response: 'date_time_tool()'
Agent: 08:23:42
You: who is considered to be the Father of the Nation of India?
DEBUG - LLM Response: 'chat_tool()'
Agent: Mohandas Karamchand Gandhi
You: exit
Agent: Bye!
```

## 🛠️ How It Works

The agent uses a **decision-making architecture** where:

1. **User Input**: You type a question or command
2. **Decision Agent**: The FLAN-T5-Large model analyzes your input and decides which tool to use
3. **Tool Execution**: The selected tool processes your request
4. **Response**: You receive the answer

### Architecture Flow

```
User Input → Decision Agent (LLM) → Tool Selection → Tool Execution → Response
```

## 📦 Available Tools

### 1. Calculator Tool
- **Purpose**: Performs mathematical calculations
- **Triggers**: Math expressions with numbers and operators
- **Examples**: 
  - "What is 5 + 3?"
  - "Calculate 42 * 7"
  - "10 - 4"

### 2. Date/Time Tool
- **Purpose**: Provides current time
- **Triggers**: Questions about time or date
- **Examples**:
  - "What is the time?"
  - "Tell me the current time"
  - "What time is it?"

### 3. Chat Tool
- **Purpose**: Answers general questions and handles conversations
- **Triggers**: All other inputs (greetings, facts, general questions)
- **Examples**:
  - "Who invented the telephone?"
  - "What is the capital of France?"
  - "Hello, how are you?"

## 🔧 Technical Details

- **Language Model**: Google FLAN-T5-Large
- **Task Type**: Text-to-text generation
- **Max Output Length**: 128 tokens
- **Pattern Matching**: Regular expressions for calculator input parsing
- **Decision Logic**: Match-case statements for tool routing

## 📋 Requirements

```
transformers
torch
```

## 🎯 Key Code Components

### Decision Agent
The core decision-making function that routes queries to appropriate tools:
- Analyzes user input using the LLM
- Returns the name of the tool to execute
- Handles edge cases with a default fallback to chat

### Tool Functions
- `calculator_tool(text)`: Extracts and evaluates mathematical expressions
- `date_time_tool()`: Returns current time in HH:MM:SS format
- `chat_tool()`: Generates responses using the language model

## 🐛 Debug Mode

The agent includes debug output showing which tool was selected:
```
DEBUG - LLM Response: 'calculator_tool()'
```

This helps understand the decision-making process and can be useful for troubleshooting.

## 🤝 Contributing

Contributions are welcome! Feel free to submit issues or pull requests.

## 📝 License

This project is open source and available under the MIT License.

## 👤 Author

**Anugrah K**
- GitHub: [@anugrahk21](https://github.com/anugrahk21)

## 🙏 Acknowledgments

- Built with [Hugging Face Transformers](https://huggingface.co/transformers/)
- Powered by [Google's FLAN-T5 Model](https://huggingface.co/google/flan-t5-large)

---

**Note**: On first run, the model will be downloaded and cached locally (~1-2 GB). Subsequent runs will use the cached model.
