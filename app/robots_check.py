import requests 
from urllib.parse import urlparse, urljoin

def can_scrape(url: str, user_agent: str = "*") -> bool:
    #check if scrapping is allowed
    parsed_url = urlparse(url)
    base_url = f"{parsed_url.scheme}://{parsed_url.netloc}"
    robots_url = urljoin(base_url, "robots.txt")

    try:
        response = requests.get(robots_url, timeout=5)
        if response.status_code != 200:
            return True #if no robots.txt, assume allowed
        
        lines = response.text.splitlines()
        allowed = True
        current_agent = None

        for line in lines:
            line = line.strip()
            if line.startswith("User-agent:"):
                current_agent = line.split(":")[1].strip()
            if line.startswith("Disallow:") and current_agent in (user_agent, "*"):
                path = line.split(":")[1].strip()
                if path == "/":
                    allowed = False
        return allowed
    except requests.RequestException:
        return True #if the request fails, assume allowed