1. Распаковать архив
2. Перейти в папку с проектом
```bash
cd ravelin
```
3. Создать окружение
```bash
py -3.12 -m venv .venv
```
4. Активировать окружение  Windows: .venv\Scripts\activate
                           Linux / macOS: source .venv/bin/activate
5. Обновление python -m pip install --upgrade pip
6. Установка зависимостей python -m pip install -r requirements.txt
7. Запуск сервера python manage.py runserver


Примечание: база данных уже включена в проект, выполнять migrate не требуется