from typing import Callable, List, Dict, Any

Task = Dict[str, Any]
FilterType = Callable[[Task], bool]

def create_priority_filter(min_priority: int) -> FilterType:
    """Возвращает фильтр, оставляющий задачи с приоритетом не ниже min_priority."""
    return lambda task: task["priority"] >= min_priority

def create_status_filter(status: str) -> FilterType:
    """Возвращает фильтр, оставляющий задачи с указанным статусом."""
    return lambda task: task["status"] == status

def create_deadline_filter(days_left: int) -> FilterType:
    """Возвращает фильтр, оставляющий задачи с оставшимися днями <= days_left."""
    return lambda task: task["days_left"] <= days_left

def create_pipeline(filters: List[FilterType]) -> Callable[[List[Task]], List[Task]]:
    """Создает функцию-конвейер, применяющую список фильтров последовательно."""
    def pipeline(tasks: List[Task]) -> List[Task]:
        for f in filters:
            tasks = list(filter(f, tasks))
        return tasks
    return pipeline