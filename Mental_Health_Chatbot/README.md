# 🧠 MindCare – Mental Health Chatbot

## 📌 Overview

MindCare is an AI-powered Mental Health Chatbot developed using **Python** and **Streamlit**. It provides users with supportive conversations, mental wellness guidance, stress management tips, and emotional support in a safe and user-friendly interface.

The chatbot first searches for responses from a local JSON knowledge base. If no suitable response is found, it uses the **Groq API (LLM)** to generate an intelligent and helpful response.

> **Note:** This chatbot is designed for educational purposes only and is **not a replacement for professional mental health care.**

---

## ✨ Features

- User-friendly Streamlit interface
- AI-powered mental health conversations
- Local JSON response system
- Groq LLM integration for advanced responses
- Fuzzy matching using RapidFuzz
- Chat history
- Fast response generation
- Easy to customize knowledge base
- Professional and clean UI

---

## 🛠️ Technologies Used

- Python 3.10+
- Streamlit
- Groq API
- RapidFuzz
- JSON
- dotenv
- Requests

---

## 📂 Project Structure

```
Mental_Health_Chatbot/
│
├── app.py
├── main.py
├── llm.py
├── config.py
├── data.json
├── requirements.txt
├── .env
├── assets/
│   └── images
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Mental_Health_Chatbot.git
```

### 2. Navigate to the Project

```bash
cd Mental_Health_Chatbot
```

### 3. Create Virtual Environment (Optional)

```bash
python -m venv venv
```

### Activate

**Windows**

```bash
venv\Scripts\activate
```

**Linux/Mac**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a file named `.env`

```env
GROQ_API_KEY=your_groq_api_key
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🧠 How It Works

1. User enters a message.
2. The chatbot checks the local JSON dataset.
3. RapidFuzz searches for the closest matching intent.
4. If a match is found, the stored response is returned.
5. Otherwise, the message is sent to the Groq Large Language Model.
6. The AI generates a supportive response.
7. The response is displayed in the Streamlit interface.

---

## 📸 Screenshots

Add screenshots of your application here.

Example:

```
assets/images/home.png
assets/images/chat.png
```

---

## 📦 Requirements

```
streamlit
groq
python-dotenv
rapidfuzz
requests
```

Install using

```bash
pip install -r requirements.txt
```

---

## 🚀 Future Improvements

- Voice input and output
- Multi-language support
- User authentication
- Mood tracking
- Daily mental wellness tips
- Emotion detection
- Crisis resource integration
- Conversation history database
- Mobile-friendly interface

---

## ⚠️ Disclaimer

MindCare is developed for educational and learning purposes.

It does not diagnose, treat, or replace professional medical advice. If you are experiencing a mental health crisis, please contact a qualified healthcare professional or your local emergency services.

---

## 👨‍💻 Team

**Project Name:** MindCare – Mental Health Chatbot

**Department:** Artificial Intelligence & Data Science (AI&DS)

**College:** KIET Engineering College

**Academic Year:** 2025–2029

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Push to your branch
5. Open a Pull Request

---

## ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub.

---

## 📄 License

This project is licensed under the MIT License.

---

**Made with ❤️ using Python, Streamlit, and Groq AI**