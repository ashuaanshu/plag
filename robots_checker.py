from urllib.robotparser import RobotFileParser
from urllib.parse import urlparse

def is_allowed(url, user_agent="*"):
    parsed = urlparse(url)
    base = f"{parsed.scheme}://{parsed.netloc}"

    rp = RobotFileParser()
    rp.set_url(base + "/robots.txt")
    try:
        rp.read()
        return rp.can_fetch(user_agent, url)
    except:
        return False
