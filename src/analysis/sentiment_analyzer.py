
"""
Анализатор тональности новостей
Использует TextBlob и NLTK для определения эмоциональной окраски текста
"""

import logging
from typing import Dict, List
try:
    from textblob import TextBlob
except ImportError:
    TextBlob = None


class SentimentAnalyzer:
    """Анализатор тональности текста"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
    def analyze_text(self, text: str) -> Dict:
        """
        Анализ тональности текста
        
        Args:
            text: Текст для анализа
            
        Returns:
            Dict с результатами анализа
        """
        if not TextBlob:
            return {
                'polarity': 0.0,
                'subjectivity': 0.0,
                'label': 'neutral',
                'error': 'TextBlob не установлен'
            }
            
        try:
            blob = TextBlob(text)
            polarity = blob.sentiment.polarity
            subjectivity = blob.sentiment.subjectivity
            
            # Определение лейбла
            if polarity > 0.1:
                label = 'positive'
            elif polarity < -0.1:
                label = 'negative'
            else:
                label = 'neutral'
                
            return {
                'polarity': round(polarity, 3),
                'subjectivity': round(subjectivity, 3),
                'label': label,
                'confidence': abs(polarity)
            }
            
        except Exception as e:
            self.logger.error(f"Ошибка анализа тональности: {e}")
            return {
                'polarity': 0.0,
                'subjectivity': 0.0,
                'label': 'neutral',
                'error': str(e)
            }
            
    def analyze_batch(self, texts: List[str]) -> List[Dict]:
        """Пакетный анализ текстов"""
        results = []
        for text in texts:
            result = self.analyze_text(text)
            results.append(result)
        return results
