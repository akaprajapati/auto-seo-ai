import requests
from bs4 import BeautifulSoup


def scrape_website(url: str):
    try:
        response = requests.get(url, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        return {
            "title": soup.title.string if soup.title else "",
            "meta_description": (
                soup.find("meta", attrs={"name": "description"})["content"]
                if soup.find("meta", attrs={"name": "description"})
                else ""
            ),
            "headings": [h.text for h in soup.find_all(["h1", "h2", "h3"])],
            "content": soup.get_text()[:2000]
        }

    except Exception as e:
        return {"error": str(e)}