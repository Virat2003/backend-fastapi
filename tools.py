from dotenv import load_dotenv
import os
from tavily import TavilyClient
from langchain.tools import tool
from bs4 import BeautifulSoup
import requests



load_dotenv()

tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query:str) -> str :
    """
    Search the web for up-to-date information using Tavily. Returns Titles, URs, and snippets
    """ 

    results = tavily_client.search(
        query=query,
        search_depth="basic",
        max_results=5
    )

    data = []

    for i in results["results"]:
        data.append(
            f"Title:{i['title']}\n"
            f"URL:{i['url']}\n"
            f"Snippet:{i['content']}\n"
        )

    return "\n\n".join(data)

# result = web_search.invoke("what are the recent news of war ?")
# print(result)

@tool
def web_scapping(url:str) -> str:
    """
    Scrape a webpage and return its text content.
    """
    try:
        response = requests.get(url,timeout=10)
        soup = BeautifulSoup(response.text,"html.parser")
        for tag in soup(["script","p","nav","footer"]):
            tag.decompose()
        return soup.get_text(separator=" ",strip=True)[:3000]
    
    except Exception as e:
        return f"could not scrape URL : {str(e)}"

# result2 = web_scapping.invoke("https://www.cbsnews.com/us-iran-tensions")
# print(result2)
