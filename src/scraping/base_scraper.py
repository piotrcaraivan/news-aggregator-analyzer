
"""
Базовый класс для веб-скрапинга новостей с Selenium
"""

from abc import ABC, abstractmethod
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time
import logging



class BaseScraper(ABC):
    """Базовый класс для скраперов новостных сайтов"""
    
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.driver = None
        self.logger = logging.getLogger(__name__)
        
    def setup_driver(self):
        """Настройка Selenium WebDriver"""
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # Фоновый режим
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
        
        try:
            self.driver = webdriver.Chrome(options=chrome_options)
            self.logger.info(f"WebDriver успешно настроен для {self.base_url}")
        except Exception as e:
            self.logger.error(f"Ошибка настройки WebDriver: {e}")
            
    def close_driver(self):
        """Закрытие WebDriver"""
        if self.driver:
            self.driver.quit()
            
    @abstractmethod
    def scrape_news(self) -> list:
        """Абстрактный метод для скрапинга новостей"""
        pass
        
    def get_page(self, url: str):
        """Загрузка страницы"""
        if not self.driver:
            self.setup_driver()
            
        try:
            self.driver.get(url)
            time.sleep(2)  # Ждем загрузки
            return True
        except Exception as e:
            self.logger.error(f"Ошибка загрузки страницы {url}: {e}")
            return False
