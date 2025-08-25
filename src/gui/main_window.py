from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QLineEdit, QTextBrowser, QStatusBar
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from PyQt6.QtGui import QFont

# Поток для скрапинга (как раньше)
class ScrapeThread(QThread):
    results_ready = pyqtSignal(list)
    error = pyqtSignal(str)

    def __init__(self, query: str, limit: int = 10):
        super().__init__()
        self.query = query
        self.limit = limit

    def run(self):
        try:
            from src.scraping.news_scraper import NewsScraper
            s = NewsScraper(headless=True)
            data = s.search_google_webnews(self.query, limit=self.limit)
            s.close()
            self.results_ready.emit(data)
        except Exception as e:
            self.error.emit(str(e))


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("🗞️ News Aggregator - Анализатор новостей")
        self.setGeometry(100, 100, 1200, 800)

        central = QWidget(self)
        self.setCentralWidget(central)

        # ВАЖНО: используем self.layout
        self.layout = QVBoxLayout(central)

        title = QLabel("News Aggregator with Sentiment Analysis")
        title.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.layout.addWidget(title)

        # Полоса с вводом запроса и кнопками
        row = QHBoxLayout()
        row.addWidget(QLabel("Поиск:"))
        self.query_edit = QLineEdit("tg gifts")
        row.addWidget(self.query_edit)

        self.scrape_btn = QPushButton("🔍 Собрать новости")
        self.scrape_btn.clicked.connect(self.start_scraping)
        row.addWidget(self.scrape_btn)

        self.analyze_btn = QPushButton("📊 Анализ тональности")
        self.analyze_btn.clicked.connect(self.analyze_sentiment)
        row.addWidget(self.analyze_btn)

        self.export_btn = QPushButton("📤 Экспорт")
        row.addWidget(self.export_btn)

        self.layout.addLayout(row)

        # Кликабельные ссылки
        self.news_display = QTextBrowser()
        self.news_display.setOpenExternalLinks(True)
        self.news_display.setPlaceholderText("Новости будут отображаться здесь…")
        self.layout.addWidget(self.news_display)

        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Готов к работе")

    def start_scraping(self):
        query = self.query_edit.text().strip()
        if not query:
            self.status_bar.showMessage("Введите поисковый запрос")
            return

        self.scrape_btn.setEnabled(False)
        self.news_display.append("🚀 Запуск Selenium WebDriver…")
        self.status_bar.showMessage(f"🔄 Ищем новости: “{query}”")

        self.thread = ScrapeThread(query, limit=10)
        self.thread.results_ready.connect(self.show_results)
        self.thread.error.connect(self.show_error)
        self.thread.finished.connect(lambda: self.scrape_btn.setEnabled(True))
        self.thread.start()

    def show_results(self, items: list[dict]):
        if not items:
            self.news_display.append("⚠️ Ничего не найдено.")
            self.status_bar.showMessage("Готово: результатов нет")
            return
        self.news_display.append("✅ Результаты:\n")
        for row in items:
            title = row.get("title", "(без названия)")
            url = row.get("url", "#")
            self.news_display.append(f'• <a href="{url}">{title}</a><br>')
        self.status_bar.showMessage(f"Готово: найдено {len(items)}")

    def show_error(self, msg: str):
        self.news_display.append(f"❌ Ошибка скрапинга: {msg}")
        self.status_bar.showMessage("Ошибка при сборе новостей")

    def analyze_sentiment(self):
        self.status_bar.showMessage("🧠 Анализируем тональность…")
        self.news_display.append("🤖 Запуск NLP модели…\n⚠️ Функция в разработке…")

