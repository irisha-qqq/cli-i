import argparse
import sys
import json
import logging
from pathlib import Path
from datetime import datetime

sys.path.insert(0, str(Path(__file__).parent / "src"))

from closure_2 import (
    create_priority_filter, 
    create_status_filter, 
    create_deadline_filter, 
    TaskBoard, 
    TaskPipeline
)

def write_log(message, level="INFO"):
    """Пишет сообщение в файл data/app.log"""
    log_dir = Path("data")
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "app.log"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] [{level}] {message}\n")

def parse_args():
    parser = argparse.ArgumentParser(description="Task Tracker CLI - Лабораторная работа 10")
    parser.add_argument("-i", "--input", required=True, help="Путь к JSON файлу с задачами")
    parser.add_argument("-o", "--output", default="data/output.json", help="Путь для сохранения результата")
    parser.add_argument("-m", "--mode", choices=["process", "analyze", "stats"], default="process", help="Режим работы")
    parser.add_argument("-v", "--verbose", action="store_true", help="Подробный вывод")
    
    parser.add_argument("--min-priority", type=int, help="Минимальный приоритет задачи")
    parser.add_argument("--status", type=str, help="Статус задачи (например, open или done)")
    parser.add_argument("--days-left", type=int, help="Максимум дней до дедлайна")
    
    return parser.parse_args()

def load_data(filepath: str):
    """Читает JSON файл и возвращает список задач и код ошибки (0 - если успешно)"""
    path = Path(filepath)
    
    if not path.exists():
        print(f"Ошибка: Файл '{filepath}' не найден.")
        write_log(f"Файл не найден: {filepath}", "ERROR")
        return None, 1
        
    if path.is_dir():
        print(f"Ошибка: Путь '{filepath}' указывает на папку, а не на файл.")
        write_log(f"Указан путь к папке вместо файла: {filepath}", "ERROR")
        return None, 1

    try:
        content = path.read_text(encoding="utf-8")
        if not content.strip():
            print("Предупреждение: Файл пустой. Возвращаю пустой список.")
            write_log(f"Загружен пустой файл: {filepath}", "WARNING")
            return [], 0
            
        data = json.loads(content)
        write_log(f"Загружен файл: {filepath} ({len(data)} задач)")
        return data, 0
        
    except PermissionError:
        print(f"Ошибка: Нет прав на чтение файла '{filepath}'.")
        write_log(f"Нет прав на чтение: {filepath}", "ERROR")
        return None, 1
    except json.JSONDecodeError:
        print(f"Ошибка: Файл '{filepath}' содержит некорректный JSON.")
        write_log(f"Битый JSON в файле: {filepath}", "ERROR")
        return None, 3
    except Exception as e:
        print(f"Неизвестная ошибка при чтении: {e}")
        write_log(f"Ошибка чтения: {e}", "ERROR")
        return None, 1

def save_data(filepath: str, data: list) -> int:
    """Сохраняет данные в JSON файл"""
    path = Path(filepath)
    try:
        # Создаем папку для выходного файла, если её нет
        path.parent.mkdir(parents=True, exist_ok=True)
        
        path.write_text(json.dumps(data, ensure_ascii=False, indent=4), encoding="utf-8")
        write_log(f"Сохранен результат в: {filepath} ({len(data)} задач)")
        return 0
    except PermissionError:
        print(f"Ошибка: Нет прав на запись в '{filepath}'.")
        write_log(f"Нет прав на запись: {filepath}", "ERROR")
        return 2
    except Exception as e:
        print(f"Ошибка при сохранении: {e}")
        write_log(f"Ошибка записи: {e}", "ERROR")
        return 2

def main():
    args = parse_args()
    write_log(f"Запуск утилиты. Аргументы: {args}")
    
    if args.verbose:
        print(f"[DEBUG] Режим: {args.mode}")
        print(f"[DEBUG] Входной файл: {args.input}")

    #Загрузка данных
    tasks, exit_code = load_data(args.input)
    if exit_code != 0:
        return exit_code 

    #Обработка в зависимости от режима
    if args.mode == "process":
        filters = []
        if args.min_priority is not None:
            filters.append(create_priority_filter(args.min_priority))
            if args.verbose: print(f"[DEBUG] Добавлен фильтр: приоритет >= {args.min_priority}")
        if args.status is not None:
            filters.append(create_status_filter(args.status))
            if args.verbose: print(f"[DEBUG] Добавлен фильтр: статус == {args.status}")
        if args.days_left is not None:
            filters.append(create_deadline_filter(args.days_left))
            if args.verbose: print(f"[DEBUG] Добавлен фильтр: дней осталось <= {args.days_left}")

        if not filters:
            print("Предупреждение: Фильтры не заданы. Данные не изменены.")
            write_log("Фильтры не заданы", "WARNING")
            result_tasks = tasks
        else:
            pipeline = TaskPipeline(filters)
            result_tasks = pipeline.process(tasks)
            write_log(f"Применен конвейер. Осталось задач: {len(result_tasks)}")

        save_code = save_data(args.output, result_tasks)
        if save_code != 0: return save_code
        
        print(f"Успех! Обработано задач: {len(result_tasks)}. Результат в {args.output}")

    elif args.mode == "analyze":
        board = TaskBoard(tasks)
        
        if args.min_priority is not None:
            board(create_priority_filter(args.min_priority))
        if args.status is not None:
            board(create_status_filter(args.status))
        if args.days_left is not None:
            board(create_deadline_filter(args.days_left))

        print("\n--- Результат анализа ---")
        print(board) 
        print(f"История фильтров: {board.history()}")
        write_log(f"Выполнен анализ. Осталось задач: {len(board)}")

    elif args.mode == "stats":
        print("\n--- Статистика ---")
        total = len(tasks)
        open_tasks = sum(1 for t in tasks if t.get("status") == "open")
        done_tasks = sum(1 for t in tasks if t.get("status") == "done")
        high_priority = sum(1 for t in tasks if t.get("priority", 0) >= 4)
        
        print(f"Всего задач: {total}")
        print(f"Открытых (open): {open_tasks}")
        print(f"Выполненных (done): {done_tasks}")
        print(f"Высокий приоритет (>=4): {high_priority}")
        write_log(f"Выведена статистика по {total} задачам")

    write_log("Работа завершена успешно", "INFO")
    return 0

if __name__ == "__main__":
    sys.exit(main())