## Проверки после исправлений

Воспроизведение — запустить `bash run-checks.sh` с Python 3.12 и Java 21.

Получено: шесть проверок вернули 0, pytest прошёл 71 тест. Ниже полный вывод команд.

### 1. Black

Команда: `black` `--check` `--diff` `src` `tests`

Код возврата: **0**

``` text
All done! ✨ 🍰 ✨
16 files would be left unchanged.

```

### 2. Flake8

Команда: `flake8` `src` `--extend-ignore=CCR001`

Код возврата: **0**

``` text

```

### 3. Когнитивная сложность

Команда: `flake8` `src` `--select=CCR001` `--max-cognitive-complexity=7`

Код возврата: **0**

``` text

```

### 4. Pyrefly

Команда: `pyrefly` `check` `--config` `pyrefly.toml`

Код возврата: **0**

```` text
 INFO Checking project configured at `/Users/floppa/VScode Projects/OKT_HW/HW6_Chekovinskii/pyrefly.toml`
 INFO 0 errors

````

### 5. Vulture

Команда: `vulture` `src` `vulture_whitelist.py`

Код возврата: **0**

``` text

```

### 6. Bandit

Команда: `bandit` `-r` `src`

Код возврата: **0**

``` text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.3
Run started:2026-12-10 18:20:52.590676+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 613
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):

```

### 7. Pytest

Команда: `python` `-m` `pytest`

Код возврата: **0**

``` text
============================= test session starts ==============================
platform darwin -- Python 3.12.3, pytest-8.1.1, pluggy-1.7.0
rootdir: /Users/floppa/VScode Projects/OKT_HW/HW6_Chekovinskii
configfile: pytest.ini
testpaths: tests
plugins: platformdirs-4.14.10
collected 71 items

tests/ru/hse/client/TestServerClientSystem.py ..                         [  2%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py ..............   [ 22%]
tests/ru/hse/client/TestServerlessAccountModuleData.py ................. [ 46%]
                                                                         [ 46%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py ............  [ 63%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py ............. [ 81%]
.............                                                            [100%]

============================== 71 passed in 7.77s ==============================

```
