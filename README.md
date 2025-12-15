# Вариант 11 — Кафедра в университете (Django 1.11)

Небольшая ИС для секретаря кафедры: учёт преподавателей, рабочих мест, дисциплин и дополнительной нагрузки. Проект собран на Django 1.11 (требует Python 3.8).

## Стек
- Python 3.8
- Django 1.11.29
- SQLite по умолчанию

## Быстрый старт
```powershell
py -3.8 -m venv .venv38
.\.venv38\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser   # создать админа
python manage.py runserver         # http://127.0.0.1:8000/
```

## Основные URL
- `/` — сводка по кафедре.
- `/teachers/` — список преподавателей.
- `/teachers/<id>/` — карточка преподавателя.
- `/admin/` — админка (используй суперпользователя).

## Модели
- `Room` — аудитория.
- `Workplace` — рабочее место (привязано к аудитории).
- `Teacher` — ФИО, должность, ставка, закреплённое рабочее место.
- `Discipline` и `TeacherDiscipline` — перечень дисциплин и кто их ведёт.
- `DutyType` и `DutyAssignment` — виды и назначения дополнительной работы (кураторство, практики, публикации и т.п.).

## Полезно знать
- Данные хранятся в `db.sqlite3`. Если нужно сбросить — удалите файл и выполните `migrate` заново.
- Язык/таймзона по умолчанию: `ru-ru`, `Europe/Moscow`.
- Статику можно собрать в `static/` через `python manage.py collectstatic` при необходимости.


