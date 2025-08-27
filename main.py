import os
import uuid
import requests
import trafilatura
from typing import List
from dotenv import load_dotenv
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.sqlite import SqliteSaver
from langchain_core.tools import tool

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")
memory = SqliteSaver.from_conn_string("chat.sqlite")

search = TavilySearchResults(
    max_results=5,
    search_depth="advanced",
    include_answer=False
)

MAX_CHARS = 6000  # ~3-4K token civarı

def _trim(text: str, max_chars: int = MAX_CHARS) -> str:
    t = text.strip()
    return (t[:max_chars] + "…") if len(t) > max_chars else t

def _fmt_rows(items: List[dict], limit: int) -> str:
    """Tavily sonuçlarını '1. Title | URL' satırlarına çevirir."""
    lines = []
    for i, it in enumerate(items[:limit], 1):
        title = (it.get("title") or "").strip() or "(no title)"
        url   = (it.get("url")   or "").strip()
        lines.append(f"{i}. {title} | {url}")
    return "\n".join(lines) if lines else "Sonuç bulunamadı."

@tool
def news_search(query: str, k: int = 5) -> str:
    """
    Tavily ile güncel haber araması yapar ve en alakalı k sonuç döner.
    Dönüş formatı: satır satır 'title | url' olacak şekilde metin.
    """
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise Exception("TAVILY_API_KEY environment variable not set")

    try:
        search.max_results = max(1, min(int(k), 5))
        results = search.invoke(query)
        return _fmt_rows(results, search.max_results)
    except Exception as e:
        return f"Arama hatası: {e}"

@tool
def fetch_and_clean(url: str) -> str:
    """
    URL’den metni indirir, trafilatura ile ana içeriği çıkarır.
    Çok uzun ise kısaltır (MAX_CHARS).
    """
    try:
        resp = requests.get(url, timeout=12, headers={"User-Agent": "NewsAgent/1.0"})
        resp.raise_for_status()
        txt = trafilatura.extract(resp.text)
        if not txt or len(txt.strip()) < 200:
            return "EXTRACTION_EMPTY"
        return _trim(txt)
    except Exception as e:
        return f"EXTRACTION_ERROR: {e}"

tools = [news_search, fetch_and_clean]

agent = create_react_agent(llm, tools, checkpointer=memory)

config = {"configurable": {"thread_id": str(uuid.uuid4())}}

SYSTEM_PROMPT = """You are a neutral Turkish news summarizer.
Workflow:
1) Call news_search (k=3) to get recent links.
2) For each link, call fetch_and_clean to extract text (it may be truncated).
3) Output EXACTLY 3 concise bullet points (<=25 words each), factual, include dates if present.
4) Add 'Kaynaklar:' and list the used URLs (1–3 lines).
If extraction fails for a link, skip it."""

if __name__ == "__main__":
    print("News Summarizer Agent'e hoş geldiniz! Çıkmak için 'exit' yazın.\n")
    while True:
        user_input = input("> ")
        if user_input.lower() in ["exit", "quit", "q"]:
            print("👋 Görüşmek üzere!")
            break
        result = agent.invoke(
            {"messages": [
                SystemMessage(content=SYSTEM_PROMPT),
                HumanMessage(content=user_input)
            ]}, config=config)
        print(result["messages"][-1].content)