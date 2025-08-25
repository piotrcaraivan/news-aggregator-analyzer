# src/scraping/news_scraper.py
from urllib.parse import quote_plus

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager


def _accept_google_consent(driver):
    """Закрыть окно согласия Google, если всплывает (iframe + разные языки)."""
    try:
        WebDriverWait(driver, 3).until(
            EC.frame_to_be_available_and_switch_to_it((By.CSS_SELECTOR, "iframe[src*='consent']"))
        )
    except TimeoutException:
        pass

    for xp in [
        "//button[contains(., 'Accept all')]",
        "//button[contains(., 'Agree to all')]",
        "//button[contains(., 'Согласиться')]",
        "//button[contains(., 'Принять все')]",
    ]:
        try:
            WebDriverWait(driver, 3).until(
                EC.element_to_be_clickable((By.XPATH, xp))
            ).click()
            break
        except TimeoutException:
            continue

    try:
        driver.switch_to.default_content()
    except Exception:
        pass


class NewsScraper:
    def __init__(self, headless: bool = True):
        opts = webdriver.ChromeOptions()
        if headless:
            opts.add_argument("--headless=new")
        opts.add_argument("--no-sandbox")
        opts.add_argument("--disable-dev-shm-usage")
        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=opts
        )

    def search_google_webnews(self, query: str, limit: int = 10) -> list[dict]:
        """Поиск новостей через Google (tbm=nws). Возвращает [{'title','url'}, ...]."""
        url = f"https://www.google.com/search?q={quote_plus(query)}&tbm=nws&hl=en"
        self.driver.get(url)
        _accept_google_consent(self.driver)

        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div#search"))
        )

        items: list[dict] = []
        for h3 in self.driver.find_elements(By.CSS_SELECTOR, "div#search a h3")[:limit]:
            a = h3.find_element(By.XPATH, "./ancestor::a[1]")
            title = h3.text.strip()
            href = a.get_attribute("href")
            if title and href:
                items.append({"title": title, "url": href})
        return items

    def close(self):
        self.driver.quit()

