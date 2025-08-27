# 📰 News Summarizer Agent

A conversational AI agent built with **LangChain** that searches the latest news using **Tavily Search** and summarizes articles into **3 concise bullet points** with source links.

---

## ✨ Features
- 🔍 Searches for the latest news with [Tavily API](https://tavily.com/).
- 📄 Fetches and cleans article text using `trafilatura`.
- 📝 Summarizes each query into **exactly 3 bullet points**.
- 🌐 Provides clickable source links at the end.
- 💾 Optional memory support with SQLite checkpointing.

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/news-summarizer-agent.git
cd news-summarizer-agent
```

### 2. Create Virtual Environment
```bash
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
.venv\Scripts\activate      # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables
Create a `.env` file in the project root:
```
OPENAI_API_KEY=your_openai_key_here
TAVILY_API_KEY=your_tavily_key_here
```

### 5. Run the Agent
```bash
python main.py
```

Example:
```
> Türkiye’deki en son haberler
- Hükümet yeni ekonomik paketi açıkladı...
- Merkez Bankası faiz kararını duyurdu...
- İstanbul’da uluslararası zirve başladı...
Kaynaklar:
1. https://example.com/news1
2. https://example.com/news2
3. https://example.com/news3
```

Type `exit` to quit.

---

## 📂 Project Structure
```
.
├── main.py          # Main agent script
├── tools/           # Tool definitions (news_search, fetch_and_clean)
├── requirements.txt # Python dependencies
├── .env.example     # Example environment variables
├── .gitignore
└── README.md
```

---

## 📦 Requirements
- Python 3.9+
- [LangChain](https://www.langchain.com/)
- [Tavily Search](https://tavily.com/)
- [OpenAI API](https://platform.openai.com/)
- Requests, Trafilatura, Dotenv

---

## 🤝 Contributing
Pull requests are welcome!  
For major changes, please open an issue first to discuss what you would like to change.

---

## 📜 License
This project is licensed under the MIT License.
