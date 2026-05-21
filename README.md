# LLM-Powered Voice-Enabled Chatbot

An AI-powered full-stack chatbot application that enables users to interact with a Large Language Model (LLM) through a modern conversational interface with voice output support. The system provides intelligent responses, markdown-formatted replies, image upload support, multi-chat management, and persistent chat history.

---

# 🚀 Features

- 💬 Real-time AI chat interaction
- 🧠 LLM-powered response generation using Groq API (LLaMA 3)
- 🔊 Voice output using gTTS (Text-to-Speech)
- 🖼️ Image upload support inside chat
- 📝 Markdown-formatted AI responses
- 📂 Multi-chat session management
- 🔍 Live chat search functionality
- 📌 Pin, rename, delete, and share chats
- 🎨 Modern responsive UI with glassmorphism design
- 🔐 User authentication system (Login/Register)
- 💾 Persistent chat history using SQLite database

---

# 🛠️ Technologies Used

## Frontend
- HTML5
- CSS3
- JavaScript
- Marked.js (Markdown Rendering)

## Backend
- Python
- Flask
- Flask-Login
- Flask-SQLAlchemy

## AI & Voice
- Groq API (LLaMA 3 Model)
- gTTS (Google Text-to-Speech)

## Database
- SQLite

---

# 📁 Project Structure

```bash
voice-assistant/
│
├── static/
│   ├── style.css
│   ├── script.js
│   ├── uploads/
│   └── voice.mp3
│
├── templates/
│   ├── index.html
│   ├── login.html
│   └── register.html
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

# ⚙️ Installation & Setup

## 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/LLM-Powered-Voice-Enabled-Chatbot.git

cd LLM-Powered-Voice-Enabled-Chatbot
```

---

## 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Create `.env` File

Create a `.env` file in the project root directory and add:

```env
GROQ_API_KEY=your_api_key_here
```

---

## 5️⃣ Run Application

```bash
python app.py
```

---

# 🌐 Open in Browser

```bash
http://127.0.0.1:5000
```

---

# 🧠 System Workflow

```text
User Input
     ↓
Frontend UI
     ↓
Flask Backend
     ↓
Groq LLM API
     ↓
AI Response Generation
     ↓
Voice Generation (gTTS)
     ↓
Formatted Response Display
```

---

# 📸 Key Functionalities

## 🔹 Chat Management
- Create new chats
- Rename chats
- Delete chats
- Pin chats
- Search chats instantly

## 🔹 AI Interaction
- Intelligent conversational responses
- Structured markdown formatting
- Context-aware conversation handling

## 🔹 Voice Assistance
- AI-generated speech output
- Automatic audio playback

## 🔹 Media Support
- Upload and preview images inside chat

---

# 🔐 Security

- API keys secured using `.env`
- Sensitive files excluded using `.gitignore`
- User authentication implemented

---

# 📈 Future Enhancements

- 🎤 Voice input support
- ⚡ Streaming AI responses
- 🌍 Multi-language support
- 📱 Mobile responsive optimization
- ☁️ Cloud deployment
- 🧾 Chat export functionality

---

# 🎯 Learning Outcomes

Through this project, the following concepts were explored:

- Full-stack web development
- REST API integration
- Prompt engineering
- LLM-based application development
- Voice synthesis integration
- Database management
- Frontend UI/UX design

---

# 👨‍💻 Author

**Ruba Devi**  
B.Tech Information Technology

GitHub: https://github.com/Ruba2911

---

# ⭐ Acknowledgements

- Groq API
- Flask Framework
- gTTS
- Open-source community

---

# 📄 License

This project is developed for educational and learning purposes.
