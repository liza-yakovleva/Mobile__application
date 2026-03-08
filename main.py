"""
Survey Mobile Pro - Точка входу у застосунок (Entry Point).
"""
# 1. Завантажуємо налаштування ДО імпорту Kivy (це обов'язкове правило архітектури)
from config import setup_mobile_simulation
setup_mobile_simulation()

# 2. Імпортуємо головний клас застосунку
from survey_app import SurveyMobileApp

def main():
    """Запуск життєвого циклу застосунку."""
    app = SurveyMobileApp()
    app.run()

if __name__ == "__main__":
    main()