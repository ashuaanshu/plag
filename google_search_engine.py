import time
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import urllib.parse

def search_google(query, max_results=3):
    """
    Search Google using Selenium and BeautifulSoup.
    Returns a list of URLs.
    """
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    # Add fake user agent to avoid quick blocking
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    urls = []
    try:
        # Encode query
        encoded_query = urllib.parse.quote_plus(query)
        search_url = f"https://www.google.com/search?q={encoded_query}"
        
        driver.get(search_url)
        # Wait a bit for results to load
        time.sleep(2)  

        soup = BeautifulSoup(driver.page_source, "html.parser")
        
        # Google search results usually are in div.g -> a[href]
        # This selector might change as Google updates its DOM
        search_results = soup.select('div.g')
        
        count = 0
        for result in search_results:
            link = result.find('a')
            if link and link.get('href'):
                url = link['href']
                if url.startswith('http') and not "google" in url:
                    urls.append(url)
                    count += 1
                    if count >= max_results:
                        break
                        
    except Exception as e:
        print(f"Error during Google search: {e}")
    finally:
        driver.quit()
        
    return urls

if __name__ == "__main__":
    # Test
    print(search_google("python programming"))
