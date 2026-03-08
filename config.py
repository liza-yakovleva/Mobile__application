"""
Модуль конфігурації застосунку.
Містить глобальні константи та налаштування середовища.
"""
from kivy.config import Config

def setup_mobile_simulation():
    """Симуляція розмірів екрана Android-пристрою на ПК."""
    Config.set('graphics', 'resizable', True)
    Config.set('graphics', 'width', '400')
    Config.set('graphics', 'height', '750')

# Шлях до файлу бази даних
RESULTS_FILE = "mobile_results.txt"

# Налаштування теми Material Design
THEME_SETTINGS = {
    "primary_palette": "Green",
    "theme_style": "Light"
}