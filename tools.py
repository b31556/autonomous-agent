import os
import requests
from bs4 import BeautifulSoup
from googlesearch import search as google_search
from crewai.tools import tool


def _fetch_text(url: str) -> str:
    try:
        resp = requests.get(url, timeout=8, verify=False)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        return " ".join(
            tag.get_text(strip=True)
            for tag in soup.find_all(["p", "h1", "h2", "h3", "h4", "li"])
        )[:3000]
    except Exception as e:
        return f"[error fetching {url}: {e}]"


@tool("web_search")
def web_search(query: str) -> dict:
    """Search the web for a query. Returns a dict of {page_title: url} pairs.
    Use concise queries. Always follow up by scraping the most relevant results."""
    results = {}
    try:
        for url in list(google_search(query, num_results=5)):
            try:
                resp = requests.get(url, timeout=5)
                soup = BeautifulSoup(resp.text, "html.parser")
                title = soup.title.string.strip() if soup.title else url
                results[title] = url
            except Exception:
                results[url] = url
    except Exception as e:
        return {"error": str(e)}
    return results


@tool("scrape_page")
def scrape_page(url: str) -> str:
    """Scrape and return readable text content from a URL.
    Strip boilerplate; return up to 3000 characters of meaningful content."""
    return _fetch_text(url)


@tool("get_page_structure")
def get_page_structure(url: str) -> dict:
    """Analyse the technical structure of a webpage.
    Returns metadata: CMS hints, SSL status, forms, contact info, social links."""
    result: dict = {"url": url, "ssl": url.startswith("https"), "cms": None,
                    "has_contact_form": False, "social_links": [], "emails": []}
    try:
        resp = requests.get(url, timeout=8)
        soup = BeautifulSoup(resp.text, "html.parser")

        generator = soup.find("meta", attrs={"name": "generator"})
        if generator:
            result["cms"] = generator.get("content", "")

        result["has_contact_form"] = bool(soup.find("form"))

        for a in soup.find_all("a", href=True):
            href = a["href"]
            if any(s in href for s in ["facebook", "instagram", "linkedin", "twitter", "tiktok"]):
                result["social_links"].append(href)
            if "mailto:" in href:
                result["emails"].append(href.replace("mailto:", ""))

    except Exception as e:
        result["error"] = str(e)

    return result
