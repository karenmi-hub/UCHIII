"""Сборка публичной версии сайта для GitHub Pages.

Копирует в соседнюю папку ../uchi-ii-site только то, что видит посетитель:
страницы, стили, скрипты, картинки, каталог курсов. НЕ копирует: код бота
и сервера, платные материалы (course/), бизнес-план (plan.html), документацию,
.env и базу. Запуск: python build_site.py  (или publish-site.bat — он же и выкладывает).
"""
import os, shutil, glob

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "uchi-ii-site")
SKIP_HTML = {"plan.html"}                       # внутренний документ — не для сайта
FILES = ["data.js", "courses.json", "LICENSES.md", "sitemap.xml", "site.webmanifest"]
DIRS = ["assets"]

README = """# Учи ИИ — сайт

Публичная версия сайта платформы «Учи ИИ»: **https://karenmi-hub.github.io/uchi-ii-site/**

Это витрина на GitHub Pages: страницы, курсы, тренажёр и подбор профессии.
Функции, которым нужен сервер, — вход в кабинет, оплата, чат с ИИ, туры по кнопкам — здесь
показывают сообщение «сервер ещё не подключён» и заработают на боевом домене.

Файлы в этом репозитории собираются автоматически (`build_site.py` в основном проекте). Правки
делайте в основном проекте, а не здесь.
"""

def main():
    os.makedirs(OUT, exist_ok=True)
    # чистим всё, кроме служебной папки git
    for name in os.listdir(OUT):
        if name == ".git":
            continue
        p = os.path.join(OUT, name)
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    n = 0
    for f in glob.glob(os.path.join(HERE, "*.html")):
        if os.path.basename(f) not in SKIP_HTML:
            shutil.copy2(f, OUT); n += 1
    for f in FILES:
        shutil.copy2(os.path.join(HERE, f), OUT); n += 1
    for d in DIRS:
        shutil.copytree(os.path.join(HERE, d), os.path.join(OUT, d))
        n += sum(len(fs) for _, _, fs in os.walk(os.path.join(OUT, d)))
    # витрину не индексируем: у сайта будет свой домен, дубли в поиске не нужны
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write("User-agent: *\nDisallow: /\n")
    with open(os.path.join(OUT, "README.md"), "w", encoding="utf-8") as fh:
        fh.write(README)
    open(os.path.join(OUT, ".nojekyll"), "w").close()   # GitHub Pages отдаёт файлы как есть
    print("Собрано файлов: %d - %s" % (n + 3, OUT))

if __name__ == "__main__":
    main()
