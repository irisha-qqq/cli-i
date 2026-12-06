# Task Tracker CLI (Лабораторная работа №10)
Утилита командной строки для фильтрации и анализа задач. Вариант Closure_2.

## Установка и запуск
Требуется Python 3.10+.

```bash
# Вывод справки
python main.py --help

# Запуск фильтрации
python main.py -i data/input.json -m process --min-priority 3

# Вывод статистики
python main.py -i data/input.json -m stats
