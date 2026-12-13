# Справочник по дисциплине «Дифференциальные уравнения»

Python 3.12.8, Django 5.2.20, SQLite, pytest, pytest-django

## Запуск

python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python -m pytest
python manage.py runserver

manage.py в корне репозитория

## Адреса

- /terms/ — каталог терминов (GET)
- /topics/add/ — создание темы (GET, POST)
- /terms/add/ — создание термина (GET, POST)
- /stats/ — статистика (GET)

## Контрольные данные

Темы: «Обыкновенные дифференциальные уравнения», «Уравнения в частных производных»
Термины: «Задача Коши» 

## makemigrations и migrate

makemigrations создаёт Python-файл миграции по изменениям в models.py. migrate применяет миграции к SQLite, создавая таблицы

## ForeignKey

ForeignKey в Term ссылается на Topic

## Дефект теста

Тест test_empty_fields_rejected ловит пропуск пустых значений или строк из пробелов 
