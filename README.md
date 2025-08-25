# 🗞️ News Aggregator with Sentiment Analysis

> **Демонстрационный проект:** Современный агрегатор новостей с анализом тональности, созданный с использованием **Selenium**, **PyQt6** и методов машинного обучения.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![PyQt6](https://img.shields.io/badge/PyQt6-6.4+-green.svg)
![Selenium](https://img.shields.io/badge/Selenium-4.15+-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📋 Описание

**News Aggregator** — это полнофункциональное настольное приложение для автоматического сбора, анализа и визуализации новостей из различных источников. Проект демонстрирует современные подходы к веб-скрапингу, созданию GUI приложений и анализу текстовых данных.

### 🎯 Ключевые возможности

- **🤖 Автоматический сбор новостей** с популярных сайтов через Selenium WebDriver
- **💻 Современный GUI** на PyQt6 с поддержкой тем и адаптивным дизайном  
- **📊 Анализ тональности** новостей с использованием NLP методов
- **📈 Визуализация данных** - графики, диаграммы, облака слов
- **🔍 Интеллектуальный поиск** и категоризация контента
- **💾 База данных** SQLite для быстрого доступа к данным
- **⏰ Планировщик** автоматических обновлений
- **📤 Экспорт** данных в различные форматы

## 🛠 Технологический стек

### Backend & Скрапинг
- **Python 3.8+** - основной язык разработки
- **Selenium WebDriver** - автоматизация браузера и веб-скрапинг
- **BeautifulSoup4** - парсинг HTML контента
- **Requests** - HTTP запросы и работа с API

### GUI & Интерфейс  
- **PyQt6** - создание современного настольного интерфейса
- **Qt Designer** - дизайн UI компонентов
- **Custom Styling** - темная/светлая темы

### Анализ данных
- **TextBlob/NLTK** - анализ тональности текста
- **Pandas** - обработка и анализ данных
- **NumPy** - численные вычисления
- **Scikit-learn** - машинное обучение для категоризации

### Визуализация
- **Matplotlib** - создание графиков и диаграмм
- **Seaborn** - статистическая визуализация
- **WordCloud** - облака слов
- **PyQtGraph** - интерактивные графики в GUI

### Хранение данных
- **SQLite** - локальная база данных
- **SQLAlchemy** - ORM для работы с БД
- **Alembic** - миграции схемы данных

## 🚀 Быстрый старт

### 1. Клонирование репозитория

```bash
git clone https://github.com/piotrcaraivan/news-aggregator-analyzer.git
cd news-aggregator-analyzer
```

### 2. Создание виртуального окружения

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate     # Windows
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Настройка WebDriver

Скачайте ChromeDriver или GeckoDriver и добавьте в PATH, или:

```bash
# Автоматическая установка через webdriver-manager
pip install webdriver-manager
```

### 5. Запуск приложения

```bash
python main.py
```

## 📁 Структура проекта

```
news-aggregator-analyzer/
├── main.py                 # Точка входа в приложение
├── requirements.txt        # Python зависимости
├── README.md              # Документация проекта
├── LICENSE                # Лицензия MIT
│
├── src/                   # Исходный код
│   ├── __init__.py
│   │
│   ├── scraping/          # Модули веб-скрапинга
│   │   ├── __init__.py
│   │   ├── base_scraper.py           # Базовый класс скрапера
│   │   ├── scraper_manager.py       # Менеджер скраперов
│   │   └── news_sources/            # Скраперы источников
│   │       ├── __init__.py
│   │       ├── bbc_scraper.py       # BBC News
│   │       ├── cnn_scraper.py       # CNN
│   │       ├── rbc_scraper.py       # РБК
│   │       └── lenta_scraper.py     # Lenta.ru
│   │
│   ├── gui/               # GUI интерфейс
│   │   ├── __init__.py
│   │   ├── main_window.py           # Главное окно
│   │   ├── news_list_widget.py      # Виджет списка новостей
│   │   ├── analytics_panel.py       # Панель аналитики
│   │   ├── settings_dialog.py       # Диалог настроек
│   │   └── styles/                  # Стили и темы
│   │       ├── dark_theme.qss
│   │       └── light_theme.qss
│   │
│   ├── analysis/          # Анализ данных
│   │   ├── __init__.py
│   │   ├── sentiment_analyzer.py    # Анализ тональности
│   │   ├── categorizer.py           # Категоризация новостей
│   │   ├── keyword_extractor.py     # Извлечение ключевых слов
│   │   └── trend_analyzer.py        # Анализ трендов
│   │
│   ├── database/          # Работа с базой данных
│   │   ├── __init__.py
│   │   ├── models.py                # SQLAlchemy модели
│   │   ├── database_manager.py      # Менеджер БД
│   │   └── migrations/              # Миграции
│   │
│   └── utils/             # Утилиты
│       ├── __init__.py
│       ├── logger.py                # Настройка логирования
│       ├── config_manager.py        # Менеджер конфигурации
│       ├── scheduler.py             # Планировщик задач
│       └── exceptions.py            # Кастомные исключения
│
├── config/                # Конфигурационные файлы
│   ├── settings.json              # Основные настройки
│   ├── sources.json               # Конфигурация источников
│   └── database.conf              # Настройки БД
│
├── tests/                 # Автоматические тесты
│   ├── __init__.py
│   ├── test_scrapers.py           # Тесты скраперов
│   ├── test_analysis.py           # Тесты анализа
│   ├── test_database.py           # Тесты БД
│   └── test_gui.py                # Тесты интерфейса
│
├── resources/             # Ресурсы приложения
│   ├── icons/                     # Иконки
│   ├── images/                    # Изображения
│   └── fonts/                     # Шрифты
│
├── data/                  # Данные приложения
│   ├── database/                  # База данных
│   ├── logs/                      # Логи
│   ├── cache/                     # Кэш
│   └── exports/                   # Экспортированные данные
│
└── docs/                  # Документация
    ├── user_guide.md              # Руководство пользователя
    ├── developer_guide.md         # Руководство разработчика
    └── api_reference.md           # API справочник
```

## 🎨 Возможности интерфейса

### Главное окно
- **Список новостей** с превью, изображениями и метаданными
- **Поисковая панель** с фильтрами по категориям и тональности  
- **Панель аналитики** с графиками и статистикой
- **Настраиваемые темы** (светлая/темная)

### Аналитическая панель
- **Графики тональности** по времени и источникам
- **Облако ключевых слов** популярных тем
- **Статистика источников** и категорий
- **Трендовые темы** и их динамика

## 📊 Источники новостей

По умолчанию поддерживаются:

- **🌍 BBC News** - международные новости
- **📺 CNN** - американские новости  
- **🇷🇺 РБК** - российские бизнес-новости
- **📰 Lenta.ru** - российские общие новости

### Добавление новых источников

```python
# src/scraping/news_sources/new_source_scraper.py
from ..base_scraper import BaseScraper

class NewSourceScraper(BaseScraper):
    def __init__(self):
        super().__init__("https://example-news-site.com")
    
    def scrape_news(self) -> List[Dict]:
        # Реализация скрапинга
        pass
```

## 🤖 Анализ тональности

Поддерживаемые методы:
- **TextBlob** - быстрый анализ на основе правил
- **VADER** - специализирован для социальных сетей  
- **Custom ML Models** - обученные на новостных данных

```python
# Пример использования
from src.analysis.sentiment_analyzer import SentimentAnalyzer

analyzer = SentimentAnalyzer()
sentiment = analyzer.analyze_text("Отличная новость!")
# {'polarity': 0.8, 'label': 'positive', 'confidence': 0.9}
```

## 🔧 Настройки и конфигурация

### config/settings.json
```json
{
    "scraping": {
        "update_interval": 30,
        "max_articles_per_source": 50,
        "timeout": 30
    },
    "analysis": {
        "sentiment_model": "textblob",
        "language": "ru",
        "min_confidence": 0.7
    },
    "gui": {
        "theme": "light",
        "auto_refresh": true,
        "notifications": true
    }
}
```

## 📈 Производительность

- **Скорость скрапинга**: ~100-200 статей/минуту
- **Анализ тональности**: ~1000 статей/секунду  
- **Использование памяти**: ~50-100 MB
- **Размер БД**: ~1MB на 1000 статей

## 🧪 Тестирование

Запуск всех тестов:
```bash
pytest tests/ -v
```

Тесты с покрытием:
```bash
pytest tests/ --cov=src --cov-report=html
```

Тестирование GUI:
```bash
pytest tests/test_gui.py -v
```

## 📦 Сборка и распространение

### Создание executable файла
```bash
pip install pyinstaller
pyinstaller --onefile --windowed main.py
```

### Docker контейнер
```bash
docker build -t news-aggregator .
docker run -p 8000:8000 news-aggregator
```

## 🚀 Развертывание

### Как веб-сервис
```bash
# Добавить Flask/FastAPI API
pip install flask flask-cors
python app.py
```

### Как службу Windows/Linux
```bash
# Создание службы Windows
python setup_service.py install
```

## 🤝 Участие в разработке

1. **Fork** репозитория
2. Создайте **feature branch** (`git checkout -b feature/amazing-feature`)
3. **Commit** изменения (`git commit -m 'Add amazing feature'`)
4. **Push** в branch (`git push origin feature/amazing-feature`)  
5. Откройте **Pull Request**

### Стиль кода
```bash
# Форматирование кода
black src/ tests/

# Проверка стиля
flake8 src/ tests/

# Сортировка импортов  
isort src/ tests/
```

## 📄 Лицензия

Этот проект лицензирован под **MIT License** - см. файл [LICENSE](LICENSE).

## 👤 Автор

**Piotr Caraivan**
- GitHub: [@piotrcaraivan](https://github.com/piotrcaraivan)
- Email: piotrcaraivan@example.com

## 🙏 Благодарности

- **PyQt Team** за отличную GUI библиотеку
- **Selenium Contributors** за мощный инструмент автоматизации
- **NLTK/TextBlob** за NLP возможности
- **Сообщество Python** за поддержку и вдохновение

## 📊 Статистика проекта

- **Строк кода**: ~3,000+
- **Файлов**: 25+
- **Тестов**: 50+ 
- **Покрытие тестами**: 85%+
- **Поддерживаемые источники**: 4+
- **Языки**: Русский, Английский

---

⭐ **Понравился проект?** Поставьте звезду и поделитесь с друзьями!

🐛 **Нашли баг?** Создайте [Issue](https://github.com/piotrcaraivan/news-aggregator-analyzer/issues)

💡 **Есть идея?** Отправьте [Pull Request](https://github.com/piotrcaraivan/news-aggregator-analyzer/pulls)