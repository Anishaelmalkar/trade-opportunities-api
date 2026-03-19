import requests

def fetch_news(sector):
    query = f"{sector} India market trends opportunities"
    url = f"https://api.duckduckgo.com/?q={query}&format=json"

    try:
        response = requests.get(url)
        data = response.json()

        text_data = ""

        # Abstract
        if data.get("AbstractText"):
            text_data += data["AbstractText"] + "\n"

        # Related topics
        for topic in data.get("RelatedTopics", []):
            if isinstance(topic, dict) and topic.get("Text"):
                text_data += topic["Text"] + "\n"

        # Fallback
        if not text_data.strip():
            text_data = f"{sector} sector in India is growing with new opportunities."

        return text_data[:1000]

    except:
        return f"{sector} sector data not available"