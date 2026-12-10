## ДЗ 6. Статический анализ и CI

Для запуска нужны Python 3.12, Bash и Java 21. Команды выполнять из корня проекта.

### Как запустить

1) Создать виртуальное окружение и установить зависимости.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -r requirements-analysis.txt
```

2) Запустить анализаторы и тесты.

```sh
bash run-checks.sh
```

Ожидалось: шесть проверок завершаются с кодом 0, pytest проходит 71 тест. Вывод и коды возврата записываются в `STATIC_ANALYSIS.md`. Если одна из проверок завершилась с ошибкой, скрипт возвращает 1.

Только тесты можно запустить через `python -m pytest`. Два системных теста запускают Java-сервер из папки `server`. Для уже запущенного сервера можно передать адрес через `SERVER_URL`.

### Где смотреть результаты

Разбор исправлений в [ANALYSIS.md](ANALYSIS.md). Вывод команд [до исправлений](logs/before.md) и [после исправлений](logs/after.md) приложен отдельно.

GitHub Actions запускает те же команды при push и pull request. После успешного запуска отчёт доступен в Summary и в артефакте `static-analysis`. [Файл workflow](.github/workflows/static-analysis.yml).
