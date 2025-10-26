import logging
import logging.config
from pathlib import Path
import json

import requests
import dotenv
from langchain_openai import ChatOpenAI

from somebot.logger import logger

SEARXNG_HOST = dotenv.get_key(dotenv.find_dotenv(), "SEARXNG_HOST")

def main():
    logger.info("Starting somebot...")

    llm = ChatOpenAI(
        model="gpt-oss", 
        base_url=dotenv.get_key(dotenv.find_dotenv(), "LAMBDA_API_HOST"),
        temperature=0.7,
        reasoning="low",
    )
    prompt = "Explain what SearXNG is in simple terms."
    for token in llm.stream(prompt):
        print(token, end="", flush=True)
    
    # query = "What is Minecraft?"
    # response = requests.get(f"{SEARXNG_HOST}/search", params={"q": query, "format": "json"})
    # if response.status_code == 200:
    #     results = response.json()
    #     logger.info(f"Fetched {len(results.get('results', []))} results from SearXNG")
    #     select_elements = ["title", "url", "content", "publishDate", "score"]
    #     top_10s = results.get("results", [])[:10]
    #     top_10s = {
    #         "query": query,
    #         "results": [{key: item.get(key) for key in select_elements} for item in top_10s]
    #     }
    #     with open(Path(__file__).parent / "search_results.json", "w") as f:
    #         json.dump(top_10s, f, indent=4)
    #     logger.info(f"Result saved to search_results.json")
    # else:
    #     logger.error(f"Failed to fetch search results: {response.status_code}")
