import os
import feedparser
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq client
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY")
)

# Define 5 RSS feeds for the Tech Industry
RSS_FEEDS = {
    "TechCrunch": "https://techcrunch.com/feed/",
    "The Verge": "https://www.theverge.com/rss/index.xml",
    "Wired": "https://www.wired.com/feed/rss",
    "Ars Technica": "https://feeds.arstechnica.com/arstechnica/index",
    "MIT Tech Review": "https://www.technologyreview.com/feed/"
}

def fetch_news():
    """Fetches the latest 1-2 articles from each RSS feed."""
    print("📡 Fetching latest industry news from 5 sources...")
    articles = []
    
    for source, url in RSS_FEEDS.items():
        try:
            feed = feedparser.parse(url)
            # Get the top 2 articles from each feed to keep context manageable
            for entry in feed.entries[:2]:
                article_text = f"Source: {source}\nTitle: {entry.title}\nLink: {entry.link}\nSummary: {entry.get('summary', 'No summary available.')[:300]}...\n"
                articles.append(article_text)
        except Exception as e:
            print(f"⚠️ Failed to fetch {source}: {e}")
            
    return "\n---\n".join(articles)

def generate_digest(news_data):
    """Uses the AI to summarize the news and generate post ideas."""
    print("🧠 AI is analyzing the news and writing your digest...\n")
    
    prompt = f"""
    You are an expert social media manager and industry analyst for a Tech brand. 
    I have fetched the latest news from several sources. 
    
    Here is the raw news data:
    {news_data}
    
    Your task is to create a Daily Trends Digest.
    
    REQUIREMENTS:
    1. Write exactly 5 bullet points summarizing the most important tech news.
    2. For EACH bullet point, provide the Source Name and the Link.
    3. For EACH bullet point, write one creative social media post idea for our brand to use.
    
    Format the output cleanly so it is easy to read in a command-line interface.
    """

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b", # or "openai/gpt-oss-20b", # Or whichever Groq model you prefer
            messages=[
                {"role": "system", "content": "You are a helpful and concise tech industry analyst."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        return f"❌ Error generating digest: {e}"

if __name__ == "__main__":
    print("========================================")
    print("🚀 DAILY TRENDS DIGEST AGENT")
    print("========================================\n")
    
    # 1. Fetch the data
    raw_news = fetch_news()
    
    if not raw_news:
        print("❌ No news fetched. Exiting.")
    else:
        # 2. Generate the digest
        final_digest = generate_digest(raw_news)
        
        # 3. Output the result
        print("========================================")
        print("📰 YOUR DAILY DIGEST & POST IDEAS")
        print("========================================\n")
        print(final_digest)
        print("\n========================================")