"""
Главное окно приложения News Aggregator
Современный интерфейс на PyQt6 с поддержкой тем
"""

import sys
import logging
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QSplitter, QTabWidget, QStatusBar, QMenuBar,
    QToolBar, QLabel, QPushButton, QLineEdit,
    QComboBox, QProgressBar, QTextEdit
)
from PyQt6.QtCore import Qt, QTimer, pyqtSignal, QThread
from PyQt6.QtGui import QAction, QIcon, QKeySequence

from .news_list_widget import NewsListWidget
from .analytics_panel import AnalyticsPanel
from .settings_dialog import SettingsDialog
from ..scraping.scraper_manager import ScraperManager
from ..database.database_manager import DatabaseManager
from ..utils.config_manager import ConfigManager


class MainWindow(QMainWindow):
    """Главное окно приложения"""
    
    # Сигналы
    news_updated = pyqtSignal(list)
    scraping_started = pyqtSignal()
    scraping_finished = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.logger = logging.getLogger(__name__)
        
        # Инициализация компонентов
        self.config = ConfigManager()
        self.db_manager = DatabaseManager()
        self.scraper_manager = ScraperManager()
        
        # UI элементы
        self.news_list_widget = None
        self.analytics_panel = None
        self.search_line = None
        self.category_combo = None
        self.progress_bar = None
        self.status_label = None
        
        self.init_ui()
        self.setup_connections()
        self.load_initial_data()
        
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle("News Aggregator - Анализатор новостей")
        self.setGeometry(100, 100, 1400, 900)
        
        # Создание центрального виджета
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Создание главного лейаута
        main_layout = QVBoxLayout(central_widget)
        
        # Создание панели инструментов
        self.create_toolbar()
        
        # Создание панели поиска
        search_panel = self.create_search_panel()
        main_layout.addWidget(search_panel)
        
        # Создание сплиттера для основного содержимого
        splitter = QSplitter(Qt.Orientation.Horizontal)
        
        # Левая панель - список новостей
        self.news_list_widget = NewsListWidget()
        splitter.addWidget(self.news_list_widget)
        
        # Правая панель - аналитика (в табах)
        self.create_right_panel(splitter)
        
        # Настройка пропорций сплиттера
        splitter.setSizes([800, 600])
        main_layout.addWidget(splitter)
        
        # Создание строки состояния
        self.create_status_bar()
        
        # Создание меню
        self.create_menu_bar()
        
        # Применение стилей
        self.apply_styles()
        
    def create_toolbar(self):
        """Создание панели инструментов"""
        toolbar = QToolBar("Главная панель")
        self.addToolBar(toolbar)
        
        # Кнопка обновления новостей
        refresh_action = QAction("🔄 Обновить", self)
        refresh_action.setShortcut(QKeySequence.StandardKey.Refresh)
        refresh_action.triggered.connect(self.start_scraping)
        toolbar.addAction(refresh_action)
        
        toolbar.addSeparator()
        
        # Кнопка настроек
        settings_action = QAction("⚙️ Настройки", self)
        settings_action.triggered.connect(self.open_settings)
        toolbar.addAction(settings_action)
        
        toolbar.addSeparator()
        
        # Кнопка экспорта
        export_action = QAction("📊 Экспорт", self)
        export_action.triggered.connect(self.export_data)
        toolbar.addAction(export_action)
        
    def create_search_panel(self):
        """Создание панели поиска и фильтров"""
        search_widget = QWidget()
        search_layout = QHBoxLayout(search_widget)
        
        # Поиск
        search_label = QLabel("🔍 Поиск:")
        self.search_line = QLineEdit()
        self.search_line.setPlaceholderText("Введите ключевые слова...")
        self.search_line.textChanged.connect(self.filter_news)
        
        # Категории
        category_label = QLabel("📂 Категория:")
        self.category_combo = QComboBox()
        self.category_combo.addItems([
            "Все", "Политика", "Экономика", "Технологии", 
            "Спорт", "Культура", "Наука", "Здоровье"
        ])
        self.category_combo.currentTextChanged.connect(self.filter_news)
        
        # Тональность
        sentiment_label = QLabel("😊 Тональность:")
        sentiment_combo = QComboBox()
        sentiment_combo.addItems(["Все", "Позитивные", "Нейтральные", "Негативные"])
        
        # Добавление в лейаут
        search_layout.addWidget(search_label)
        search_layout.addWidget(self.search_line, 2)
        search_layout.addWidget(category_label)
        search_layout.addWidget(self.category_combo, 1)
        search_layout.addWidget(sentiment_label)
        search_layout.addWidget(sentiment_combo, 1)
        search_layout.addStretch()
        
        return search_widget
        
    def create_right_panel(self, splitter):
        """Создание правой панели с табами"""
        tab_widget = QTabWidget()
        
        # Вкладка аналитики
        self.analytics_panel = AnalyticsPanel()
        tab_widget.addTab(self.analytics_panel, "📈 Аналитика")
        
        # Вкладка подробностей новости
        news_detail_widget = QTextEdit()
        news_detail_widget.setReadOnly(True)
        news_detail_widget.setPlaceholderText("Выберите новость для просмотра подробностей...")
        tab_widget.addTab(news_detail_widget, "📄 Подробности")
        
        # Вкладка трендов
        trends_widget = QWidget()
        trends_layout = QVBoxLayout(trends_widget)
        trends_layout.addWidget(QLabel("🔥 Популярные темы"))
        tab_widget.addTab(trends_widget, "🔥 Тренды")
        
        splitter.addWidget(tab_widget)
        
    def create_status_bar(self):
        """Создание строки состояния"""
        status_bar = QStatusBar()
        self.setStatusBar(status_bar)
        
        # Лейбл статуса
        self.status_label = QLabel("Готов к работе")
        status_bar.addWidget(self.status_label)
        
        # Прогресс-бар
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        status_bar.addPermanentWidget(self.progress_bar)
        
        # Счетчик новостей
        news_count_label = QLabel("Новостей: 0")
        status_bar.addPermanentWidget(news_count_label)
        
    def create_menu_bar(self):
        """Создание меню"""
        menubar = self.menuBar()
        
        # Меню "Файл"
        file_menu = menubar.addMenu("Файл")
        
        export_action = QAction("Экспорт данных...", self)
        export_action.setShortcut(QKeySequence.StandardKey.Save)
        file_menu.addAction(export_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("Выход", self)
        exit_action.setShortcut(QKeySequence.StandardKey.Quit)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Меню "Данные"
        data_menu = menubar.addMenu("Данные")
        
        refresh_action = QAction("Обновить новости", self)
        refresh_action.setShortcut(QKeySequence.StandardKey.Refresh)
        refresh_action.triggered.connect(self.start_scraping)
        data_menu.addAction(refresh_action)
        
        clear_action = QAction("Очистить базу", self)
        data_menu.addAction(clear_action)
        
        # Меню "Вид"
        view_menu = menubar.addMenu("Вид")
        
        dark_theme_action = QAction("Темная тема", self)
        dark_theme_action.setCheckable(True)
        dark_theme_action.triggered.connect(self.toggle_theme)
        view_menu.addAction(dark_theme_action)
        
        # Меню "Помощь"
        help_menu = menubar.addMenu("Помощь")
        
        about_action = QAction("О программе", self)
        help_menu.addAction(about_action)
        
    def apply_styles(self):
        """Применение стилей"""
        style = """
        QMainWindow {
            background-color: #f5f5f5;
        }
        
        QToolBar {
            background-color: #ffffff;
            border-bottom: 1px solid #e0e0e0;
            padding: 4px;
        }
        
        QLineEdit {
            padding: 8px;
            border: 2px solid #e0e0e0;
            border-radius: 4px;
            font-size: 14px;
        }
        
        QLineEdit:focus {
            border-color: #4CAF50;
        }
        
        QComboBox {
            padding: 8px;
            border: 2px solid #e0e0e0;
            border-radius: 4px;
            font-size: 14px;
        }
        
        QPushButton {
            padding: 8px 16px;
            background-color: #4CAF50;
            color: white;
            border: none;
            border-radius: 4px;
            font-size: 14px;
            font-weight: bold;
        }
        
        QPushButton:hover {
            background-color: #45a049;
        }
        
        QPushButton:pressed {
            background-color: #3d8b40;
        }
        
        QTabWidget::pane {
            border: 1px solid #e0e0e0;
            background-color: white;
        }
        
        QTabBar::tab {
            padding: 8px 16px;
            margin-right: 2px;
        }
        
        QTabBar::tab:selected {
            background-color: #4CAF50;
            color: white;
        }
        """
        
        self.setStyleSheet(style)
        
    def setup_connections(self):
        """Настройка соединений сигналов и слотов"""
        # Соединение сигналов скрапера
        self.scraping_started.connect(self.on_scraping_started)
        self.scraping_finished.connect(self.on_scraping_finished)
        
        # Таймер для автоматического обновления
        self.auto_update_timer = QTimer()
        self.auto_update_timer.timeout.connect(self.start_scraping)
        
        # Запуск автоматического обновления каждые 30 минут
        auto_update_interval = self.config.get('auto_update_interval', 30) * 60 * 1000
        self.auto_update_timer.start(auto_update_interval)
        
    def load_initial_data(self):
        """Загрузка начальных данных"""
        try:
            # Загрузка последних новостей из базы данных
            news_data = self.db_manager.get_recent_news(limit=100)
            self.news_list_widget.update_news_list(news_data)
            
            # Обновление аналитики
            self.analytics_panel.update_analytics(news_data)
            
            self.status_label.setText(f"Загружено {len(news_data)} новостей")
            
        except Exception as e:
            self.logger.error(f"Ошибка при загрузке данных: {e}")
            self.status_label.setText("Ошибка при загрузке данных")
            
    def start_scraping(self):
        """Запуск процесса скрапинга новостей"""
        self.logger.info("Начало скрапинга новостей")
        self.scraping_started.emit()
        
        # Запуск скрапинга в отдельном потоке
        self.scraper_thread = ScrapingThread(self.scraper_manager)
        self.scraper_thread.news_scraped.connect(self.on_news_scraped)
        self.scraper_thread.finished.connect(self.scraping_finished.emit)
        self.scraper_thread.start()
        
    def on_scraping_started(self):
        """Обработка начала скрапинга"""
        self.progress_bar.setVisible(True)
        self.progress_bar.setRange(0, 0)  # Неопределенный прогресс
        self.status_label.setText("Собираем новости...")
        
    def on_news_scraped(self, news_data):
        """Обработка полученных новостей"""
        try:
            # Сохранение в базу данных
            self.db_manager.save_news_batch(news_data)
            
            # Обновление интерфейса
            self.news_list_widget.update_news_list(news_data)
            self.analytics_panel.update_analytics(news_data)
            
            self.logger.info(f"Обработано {len(news_data)} новостей")
            
        except Exception as e:
            self.logger.error(f"Ошибка при обработке новостей: {e}")
            
    def on_scraping_finished(self):
        """Обработка завершения скрапинга"""
        self.progress_bar.setVisible(False)
        self.status_label.setText("Скрапинг завершен")
        
        # Обновление данных
        self.load_initial_data()
        
    def filter_news(self):
        """Фильтрация новостей по поисковому запросу и категории"""
        search_text = self.search_line.text().lower()
        category = self.category_combo.currentText()
        
        # Применение фильтров
        self.news_list_widget.apply_filters(search_text, category)
        
    def open_settings(self):
        """Открытие окна настроек"""
        dialog = SettingsDialog(self.config, self)
        if dialog.exec():
            # Применение новых настроек
            self.apply_settings()
            
    def apply_settings(self):
        """Применение настроек"""
        # Обновление интервала автоматического обновления
        auto_update_interval = self.config.get('auto_update_interval', 30) * 60 * 1000
        self.auto_update_timer.stop()
        self.auto_update_timer.start(auto_update_interval)
        
    def export_data(self):
        """Экспорт данных"""
        # TODO: Реализовать экспорт данных
        self.status_label.setText("Функция экспорта в разработке")
        
    def toggle_theme(self):
        """Переключение темы"""
        # TODO: Реализовать переключение тем
        pass
        
    def closeEvent(self, event):
        """Обработка закрытия приложения"""
        self.logger.info("Закрытие приложения")
        
        # Остановка всех потоков
        if hasattr(self, 'scraper_thread') and self.scraper_thread.isRunning():
            self.scraper_thread.terminate()
            self.scraper_thread.wait()
            
        # Сохранение настроек
        self.config.save_settings()
        
        event.accept()


class ScrapingThread(QThread):
    """Поток для скрапинга новостей"""
    
    news_scraped = pyqtSignal(list)
    
    def __init__(self, scraper_manager):
        super().__init__()
        self.scraper_manager = scraper_manager
        
    def run(self):
        """Выполнение скрапинга в отдельном потоке"""
        try:
            news_data = self.scraper_manager.scrape_all_sources()
            self.news_scraped.emit(news_data)
        except Exception as e:
            logging.error(f"Ошибка при скрапинге: {e}")