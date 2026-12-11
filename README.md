# FastAPI CI Practice

REST API на базе FastAPI с автоматической проверкой форматирования через `black`, тестами на `pytest` и CI-пайплайнами в GitHub Actions.

## Локальный запуск

Установка зависимостей через Poetry:

```bash
poetry install
```

Запуск сервера разработки:

```bash
poetry run uvicorn app.main:app --reload --host localhost --port 9090
```

После запуска документация OpenAPI доступна по адресу: `http://localhost:9090/docs`.

## Запуск тестов

```bash
poetry run pytest
```

## Форматирование кода (`black`)

Проверка форматирования с выводом списка изменений и ошибкой при их наличии (режим для CI):

```bash
poetry run black --check --diff .
```

Автоматическое форматирование файлов:

```bash
poetry run black .
```