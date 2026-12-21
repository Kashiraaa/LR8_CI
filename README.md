# Лабораторная работа № 8 — CI

## Назначение
Автоматическая проверка приложения линтером Ruff, тестами pytest и аудитом
зависимостей pip-audit.

## Запуск в Windows PowerShell (Python 3.12)
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
ruff check .
pytest
pip-audit -r requirements.txt
```

## Логика final_price
- amount <= 0: ValueError;
- 1 <= amount < 5000: цена без скидки;
- amount >= 5000: скидка 5%;
- округление вниз: amount * 95 // 100.

## GitHub
Workflow запускается на push в main и pull_request в main. Задачи lint, tests
и audit независимы.

### Защита main
1. Создать публичный репозиторий и отправить проект в main.
2. Settings → Rules → Rulesets → New ruleset → New branch ruleset.
3. Выбрать целевую ветку main.
4. Включить требование pull request.
5. В Required status checks добавить lint, tests, audit.
6. Сохранить правило.

### Демонстрация ошибок
1. Создать ветку, добавить неиспользуемый импорт в app/discount.py, открыть PR.
   Убедиться, что lint падает. Удалить импорт в той же ветке, отправить исправление.
2. Создать другую ветку, изменить порог скидки на 6000, открыть PR и убедиться,
   что тест на 5000 падает. Закрыть PR без слияния.

Реальные скриншоты Actions, pull request и Rulesets нужно добавить после настройки
удалённого репозитория. В комплекте не используются фиктивные скриншоты.
