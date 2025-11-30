import requests
from bs4 import BeautifulSoup

def scrape_republicworld_headlines():
    url = "https://www.republicworld.com/"
    response = requests.get(url, timeout=10)
    response.raise_for_status()  

    soup = BeautifulSoup(response.text, "html.parser")

    
    results = []

    
    for item in soup.find_all("a"):
        headline = item.get_text(strip=True)
        link = item.get("href", "")

        
        if headline and link and link.startswith("https://www.republicworld.com"):
            
            summary = ""
            parent = item.find_parent()
            # Example: Sometimes summaries are inside a sibling <p> or <span>
            if parent:
                summary_tag = parent.find("p") or parent.find("span")
                if summary_tag:
                    summary = summary_tag.get_text(strip=True)
            results.append({
                "headline": headline,
                "url": link,
                "summary": summary
            })

    
    seen = set()
    unique_results = []
    for r in results:
        if r["headline"] not in seen:
            unique_results.append(r)
            seen.add(r["headline"])

    return unique_results


if __name__ == "__main__":
    news_items = scrape_republicworld_headlines()
    for item in news_items[:10]:  # First 10 headlines
        print("Headline:", item["headline"])
        print("URL:", item["url"])
        print("Summary:", item["summary"])
        print("-" * 50)
