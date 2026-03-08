[app]

# Назва твого застосунку (буде під іконкою на телефоні)
title = Survey Pro Mobile

# Унікальний ідентифікатор
package.name = surveypro
package.domain = org.yakovleva

# Де лежить початковий код (у цій же папці)
source.dir = .

# КРИТИЧНО ВАЖЛИВО: Додаємо розширення "kv", щоб пакувальник взяв файл survey.kv
source.include_exts = py,png,jpg,kv,atlas

# Версія програми
version = 1.0

# Залежності, які Buildozer має завантажити для збірки
requirements = python3,kivy==2.3.0,kivymd==1.2.0,pillow

# Фіксуємо орієнтацію екрана (щоб анкета не переверталась)
orientation = portrait

# Підтримка Android
osx.kivy_version = 2.3.0
fullscreen = 0
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True