# web_search.py

from duckduckgo_search import DDGS
from bs4 import BeautifulSoup
import requests
from transformers import pipeline

# โหลดโมเดลสรุปบทความ
summarizer = pipeline("summarization", model="facebook/bart-large-cnn", device="cpu")

def fetch_text_from_url(url):
    try:
        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.text, "html.parser")
        # เอาเฉพาะข้อความใน tag <p>
        paragraphs = soup.find_all("p")
        text = " ".join(p.get_text() for p in paragraphs)
        return text[:3000]  # จำกัดความยาวเพื่อป้อนเข้า summarizer
    except:
        return None

def web_search_and_summarize(query, max_results=3):
    try:
        with DDGS() as ddgs:
            results = ddgs.text(query, max_results=max_results)
            for result in results:
                url = result.get("href") or result.get("url")
                print(f"🔗 กำลังดึงข้อมูลจาก: {url}")
                full_text = fetch_text_from_url(url)
                if full_text and len(full_text) > 300:
                    summary = summarizer(full_text, max_length=180, min_length=50, do_sample=False)
                    return summary[0]['summary_text']
    except Exception as e:
        print(f"❌ เกิดข้อผิดพลาดระหว่างค้นหา: {e}")
    return None

