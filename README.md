# 🌱 GyaanSetu – Learn in Your Language

**A Voice-First AI Learning Platform for Rural Students**

GyaanSetu is an AI-powered educational assistant designed to make science learning easier and more accessible for students in Classes 6–10, especially those from rural communities.

Students can ask questions using their voice or text and receive simple Hindi explanations, real-life examples, audio support, interactive quizzes, and visual learning experiences.

## 🎯 Problem

Many rural students face difficulties understanding scientific concepts because of language barriers, limited access to personalized learning support, and a lack of interactive educational resources.

## 💡 Our Solution

GyaanSetu provides a voice-first AI learning experience that helps students understand science in simple, familiar language.

## ✨ Key Features

- 🎤 **Voice Input:** Ask science questions using your voice.
- 🤖 **AI-Powered Explanations:** Get step-by-step explanations in simple Hindi.
- 📚 **Text-Based Learning:** Type questions and explore scientific concepts.
- 🔊 **Listen and Learn:** Listen to explanations using text-to-speech.
- 🧠 **Interactive Quizzes:** Test your understanding with multiple-choice questions.
- 📊 **Visual Learning:** Generate educational diagrams for supported science topics.
- 🌾 **Everyday Examples:** Understand concepts through relatable real-life examples.

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| AI Model | Groq API – GPT-OSS-120B |
| Voice Input | Web Speech API |
| Text-to-Speech | Web Speech Synthesis API |
| Visualizations | AI-generated structured JSON |
| Containerization | Docker, Docker Compose |

## 🚀 Run Locally Using Docker

### Prerequisites

- Docker Desktop
- Git
- Groq API Key

### 1. Clone the Repository

```bash
git clone https://github.com/BhanuDhakad88/gyansetu.git
cd gyansetu
```

### 2. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Replace `your_groq_api_key_here` with your actual API key.

**Important:** Never upload your `.env` file or API key to GitHub.

### 3. Start the Application

Run:

```bash
docker compose up --build -d
```

### 4. Open GyaanSetu

Frontend:

http://localhost:3000

Backend API:

http://localhost:8000

API Documentation:

http://localhost:8000/docs

### 5. Stop the Application

```bash
docker compose down
```

## 📁 Project Structure

```text
gyansetu/
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   └── index.html
│
├── docker-compose.yml
├── .env
├── .gitignore
└── README.md
```

## 🌍 Target Users

- Rural students studying in Classes 6–10.
- Students who prefer learning science in Hindi.
- Students who benefit from voice-based and visual learning.

## 🔮 Future Scope

- Support for additional Indian regional languages.
- Improved voice recognition for regional accents.
- More science topics and interactive visualizations.
- Personalized learning journeys and progress tracking.
- Offline and low-connectivity learning support.

## 🔗 Project Links

- **GitHub Repository:** https://github.com/BhanuDhakad88/gyansetu

## 👨‍💻 Built For

**Scaler × Wispr Flow – India Runs on Voice Hackathon 2026**

*Making quality learning more accessible, one voice at a time.*
