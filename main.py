#!/usr/bin/env python3
"""
News Aggregator with Sentiment Analysis
Главный файл запуска приложения

Демонстрирует интеграцию:
- Selenium для веб-скрапинга
- PyQt6 для современного GUI
- Анализ тональности новостей
- SQLite для хранения данных
"""

import sys
import os
import logging
from pathlib import Path

# Добавляем путь к модулям
sys.path.append(str(Path(__file__).parent / 'src'))

from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon

from src.gui.main_window import MainWindow
from src.utils.logger import setup_logger
from src.utils.config_manager import ConfigManager
from src.database.database_manager import DatabaseManager


def main():
    """Главная функция запуска приложения"""
    
    # Настройка логирования
    setup_logger()
    logger = logging.getLogger(__name__)
    logger.info("Запуск News Aggregator")
    
    # Создание приложения PyQt
    app = QApplication(sys.argv)
    app.setApplicationName("News Aggregator")
    app.setApplicationVersion("1.0.0")
    app.setOrganizationName("NewsAggregator")
    
    # Применяем высокое DPI разрешение
    if hasattr(Qt.ApplicationAttribute, 'AA_EnableHighDpiScaling'):
        app.setAttribute(Qt.ApplicationAttribute.AA_EnableHighDpiScaling, True)
    
    if hasattr(Qt.ApplicationAttribute, 'AA_UseHighDpiPixmaps'):
        app.setAttribute(Qt.ApplicationAttribute.AA_UseHighDpiPixmaps, True)
    
    try:
        # Инициализация конфигурации
        config = ConfigManager()
        
        # Инициализация базы данных
        db_manager = DatabaseManager()
        db_manager.initialize_database()
        
        # Создание и отображение главного окна
        window = MainWindow()
        window.show()
        
        logger.info("Приложение успешно запущено")
        
        # Запуск главного цикла приложения
        sys.exit(app.exec())
        
    except Exception as e:
        logger.error(f"Ошибка при запуске приложения: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()