
from urllib.parse import unquote
import pyperclip

url = input("Введіть посилання: ").strip()

if not url.startswith(("http://", "https://")):
    print("Помилка: посилання має починатися з http:// або https://")
else:
    try:
        decoded_url = unquote(url, encoding="utf-8", errors="strict")

        print("Перетворене посилання:", decoded_url)

        pyperclip.copy(decoded_url)
        print("Посилання скопійовано до буфера обміну.")

    except UnicodeDecodeError:
        print("Помилка: некоректне кодування посилання.")
    except pyperclip.PyperclipException:
        print("Помилка: немає доступу до буфера обміну.")
