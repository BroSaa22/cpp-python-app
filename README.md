# cpp-python-app

Учебный калькулятор. Модуль C++ выполняет сложение, вычитание, умножение и деление. Интерфейс Tkinter передаёт два числа и операцию модулю и показывает результат.

## Сборка и запуск

Нужны компилятор с поддержкой C++20 и Python 3 с Tkinter.

Windows, в Developer PowerShell for Visual Studio с инструментами C++:

```powershell
New-Item -ItemType Directory -Force build
cl /nologo /std:c++20 /EHsc /W4 /O2 /Fobuild\calculator.obj /Febuild\calculator.exe calculator.cpp
python app.py
```

Linux и macOS, с установленными компилятором и Tkinter:

```sh
mkdir -p build
c++ -std=c++20 -Wall -Wextra -O2 calculator.cpp -o build/calculator
python3 app.py
```

Запускайте команды из корня репозитория. Например, введите `7,5` и `2`, выберите `*` и нажмите «Вычислить». Ожидаемый результат — `15`. При делении на `0` интерфейс выводит сообщение об ошибке.

## Задачи

| Задача | Результат |
| --- | --- |
| [#1](https://github.com/BroSaa22/cpp-python-app/issues/1) | Модуль C++ и пример запуска |
| [#3](https://github.com/BroSaa22/cpp-python-app/issues/3) | Интерфейс Python и вызов модуля C++ |
| [#2](https://github.com/BroSaa22/cpp-python-app/issues/2) | Сценарии и результаты тестирования |
| [#4](https://github.com/BroSaa22/cpp-python-app/issues/4) | Ревью изменений и проверка готовности |

## Работа с изменениями

1. Создать ветку от main для конкретной задачи.
2. Открыть pull request в main и указать номер issue, описание изменений и способ проверки.
3. Проверить сценарий с корректным вводом, ошибкой ввода и ошибкой вызова модуля. Записать ожидаемый и фактический результат.
4. Ревьюер проверяет соответствие задаче, воспроизводимость запуска и результаты тестов. Замечания и проверка исправлений фиксируются в PR.
5. После проверки закрыть выполненную задачу и сохранить подтверждение для отчёта.

