CLI AI Assistant 🤖

A lightweight command-line interface written in Python to interact with Google's Gemini API, built as part of my personal studies on Python, API integration, modular architecture, and conversational memory management.

✨ Features

• Terminal Chat Interface: Interactive while True conversation loop directly in the CLI.
• Google Gemini Integration: Uses the official google-genai SDK (gemini-3.5-flash-lite) with error handling (try/except/else).
• Secure Configuration: Manages API keys safely via environment variables using python-dotenv.
• Planned Architecture: Designed to evolve into a modular structure with persistent JSON history and automatic context summarization.

📂 Project Structure

Mostrar código
Baixar SVG do diagrama

🚀 Getting Started


Prerequisites

• Python 3.10+
• A valid Google Gemini API Key

Installation

1. Clone the repository and navigate to the project folder:bash
git clone https://github.com/your-username/PersonalStudies.git
cd PersonalStudies/cli-ai-assistant
Use o código com cuidado.
2. Install the required dependencies:bash
python -m pip install google-genai python-dotenv
Use o código com cuidado.
3. Set up your environment variables:
Create a .env file in the root directory of the project and add your API key:env
GEMINI_API_KEY=your_api_key_here
Use o código com cuidado.
4. Run the assistant:bash
python main.py
Use o código com cuidado.
(Type exit, quit, or sair to end the conversation).

🗺️ Learning Roadmap

• [x] Python Environment: Virtual environments, interpreter setup, pip, and .env configuration.
• [x] API Integration: Creating the GenAI client, sending requests, and handling exceptions (APITimeoutError, 404, 503).
• [x] CLI Chat Loop: Building an interactive terminal loop with input() and exit conditions.
• [ ] Modularization: Splitting logic across main.py, gemini.py, and conversation.py.
• [ ] JSON Persistence: Saving and loading conversation history locally (json.load / json.dump).
• [ ] Context Memory & Summarization: Sending message history and automatically summarizing older messages to manage token limits.
