# GyaanSetu 🌱

**Breathe Knowledge. Build Understanding.**

GyaanSetu is an AI-powered multilingual learning platform designed to make education simple, interactive, and accessible. It helps students understand difficult academic concepts through AI-generated explanations, voice interaction, visual learning, and interactive quizzes.

## ✨ Features

- **AI-Powered Learning:** Ask academic questions and get easy-to-understand explanations.
- **Multilingual Support:** Learn using Hindi and English.
- **Voice Interaction:** Ask questions using voice and listen to responses.
- **Visual Learning:** Understand complex concepts through visual diagrams and interactive explanations.
- **Interactive Quizzes:** Generate practice questions, check answers, and improve understanding.
- **Mathematical Support:** Understand mathematical expressions and scientific concepts.
- **Responsive Interface:** Access the learning platform through a user-friendly web interface.
- **Docker Support:** Run the application using Docker Compose.

## 🛠️ Tech Stack

**Frontend**
- HTML5
- CSS3
- JavaScript
- MathJax
- DOMPurify

**Backend**
- Python
- FastAPI

**Infrastructure**
- Docker
- Docker Compose
- Nginx

## 📁 Project Structure

```text
gyaansetu/
├── backend/
│   └── main.py
├── frontend/
│   └── index.html
├── nginx.conf
├── docker-compose.yml
├── README.md
├── ROADMAP.md
└── LICENSE
```

## 🚀 Getting Started

### Prerequisites

- Git
- Docker Desktop
- Docker Compose

### 1. Clone the repository

```bash
git clone https://github.com/BhanuDhakad88/gyaansetu.git
cd gyaansetu
```

### 2. Start the application

```bash
docker compose up --build
```

### 3. Open GyaanSetu

Open the application in your browser using the local address configured in the Docker Compose and Nginx setup.

## 🔌 API Endpoints

| Endpoint | Purpose |
|---|---|
| `/health` | Check backend health |
| `/ask` | Ask educational questions |
| `/quiz` | Generate learning quizzes |
| `/visualize` | Generate visual learning content |

## 🤝 Contributing

Contributions are welcome!

You can contribute by:
- Reporting bugs.
- Suggesting new features.
- Improving documentation.
- Fixing existing issues.
- Submitting pull requests.

Please check the project guidelines before contributing.

## 🗺️ Roadmap

See [ROADMAP.md](ROADMAP.md) for planned improvements and future development goals.

## ⚠️ Disclaimer

GyaanSetu uses AI-generated educational content. AI responses may occasionally contain inaccuracies. Always verify important academic information using reliable learning resources.

## 📄 License

This project is licensed under the terms described in the [LICENSE](LICENSE) file.

---

**Made with ❤️ to make learning accessible for everyone.**