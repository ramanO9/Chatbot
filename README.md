# 🤖 Streamlit Gemini AI Chatbot

A clean, modern, and beautiful Gemini AI Chatbot built using **Python**, **Streamlit**, and the official unified **Google GenAI SDK**. 

The app features a custom dark glassmorphism theme, real-time message streams, custom thinking indicators, history memory, and adjustable model configuration.

---

## ✨ Features

- **Google GenAI SDK Integration**: Built using the modern, unified Google GenAI Python SDK (`google-genai`).
- **Interactive Chat Interface**: User and AI message bubbles with custom styled icons, borders, and animations.
- **Visual Design**: Premium glassmorphism dark mode UI utilizing custom CSS styled fonts (`Outfit`), custom scrollbars, and sleek buttons.
- **Dynamic Model Selection**: Swap between models (`gemini-2.5-flash`, `gemini-2.0-flash`, `gemini-1.5-flash`, `gemini-1.5-pro`) directly in the sidebar.
- **Contextual Memory**: Remembers your conversation history context throughout the chat session.
- **Sleek "Thinking..." Loading State**: Clean custom pulsing dot animation when fetching responses.
- **Clear Chat button**: Quickly reset chat state with one click.
- **Flexible API Configuration**: Securely load your API Key from `.env` or insert it directly via the sidebar text box.

---

## 🛠️ Tech Stack

- **Python** (version 3.9+)
- **Streamlit** (UI dashboard framework)
- **Google GenAI SDK** (gemini api connector)
- **Python Dotenv** (local configuration management)

---

## 🚀 Getting Started

### 1. Prerequisites
Ensure you have Python 3.9 or higher installed on your system.

### 2. Clone the Repository
```bash
git clone https://github.com/yourusername/gemini-streamlit-chatbot.git
cd gemini-streamlit-chatbot
```

### 3. Create a Virtual Environment
It is highly recommended to use a virtual environment to manage dependencies.

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Setup Environment Variables
Create a file named `.env` in the root directory and add your Google Gemini API key:
```env
GEMINI_API_KEY=your_actual_gemini_api_key_here
```
*(Note: `.env` is ignored by git to keep your secrets private).*

### 6. Run the Chatbot
Start the Streamlit application:
```bash
streamlit run app.py
```
This will launch a browser window at `http://localhost:8501` containing your chatbot.

---

## 📂 Project Structure

```
├── .env                  # API Key configuration (hidden)
├── .gitignore            # Excluded directories and files
├── app.py                # Main Streamlit Chatbot Application
├── README.md             # Setup and developer documentation
└── requirements.txt      # Python package dependencies
```

---

## 🛡️ License

This project is open-source and licensed under the MIT License.
