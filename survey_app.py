"""
Головний модуль бізнес-логіки застосунку.
"""
import datetime
from kivy.lang import Builder
from kivymd.app import MDApp
from kivymd.uix.button import MDFlatButton
from kivymd.uix.dialog import MDDialog
from config import RESULTS_FILE, THEME_SETTINGS

class SurveyMobileApp(MDApp):
    dialog = None

    def build(self):
        """Ініціалізація теми та завантаження зовнішнього файлу розмітки."""
        self.theme_cls.primary_palette = THEME_SETTINGS["primary_palette"]
        self.theme_cls.theme_style = THEME_SETTINGS["theme_style"]
        # Відокремлене завантаження UI
        return Builder.load_file("survey.kv")

    def show_alert(self, title, text):
        if not self.dialog:
            self.dialog = MDDialog(
                title=title,
                text=text,
                buttons=[
                    MDFlatButton(
                        text="OK",
                        theme_text_color="Custom",
                        text_color=self.theme_cls.primary_color,
                        on_release=lambda x: self.dialog.dismiss()
                    ),
                ],
            )
        else:
            self.dialog.title = title
            self.dialog.text = text
        self.dialog.open()

    def process_and_save(self):
        user_name = self.root.ids.user_name.text.strip()
        user_age = self.root.ids.user_age.text.strip()
        
        if not user_name or not user_age:
            self.show_alert("Помилка", "Будь ласка, заповніть Ім'я та Вік!")
            return

        techs = []
        if self.root.ids.chk_py.active: techs.append("Python/KivyMD")
        if self.root.ids.chk_git.active: techs.append("Git/Docker")
        
        rating = "3"
        for r_id in ['r1', 'r2', 'r3', 'r4', 'r5']:
            if self.root.ids[r_id].active:
                rating = r_id[1]

        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        report = (f"--- Mobile Report {timestamp} ---\n"
                  f"Користувач: {user_name}, Вік: {user_age}\n"
                  f"Оцінка: {rating}\n"
                  f"Технології: {', '.join(techs) if techs else 'Не вказано'}\n"
                  f"Коментар: {self.root.ids.comments.text}\n"
                  f"{'='*30}\n")

        try:
            # Збереження з використанням змінної з config.py
            with open(RESULTS_FILE, "a", encoding="utf-8") as f:
                f.write(report)
            self.show_alert("Успіх", f"Дані збережено у файл {RESULTS_FILE}!")
            self.clear_fields()
        except Exception as e:
            self.show_alert("Помилка", f"Помилка запису: {str(e)}")

    def clear_fields(self):
        self.root.ids.user_name.text = ""
        self.root.ids.user_age.text = ""
        self.root.ids.comments.text = ""
        self.root.ids.chk_git.active = False
        self.root.ids.r3.active = True
        self.root.ids.chk_py.active = True