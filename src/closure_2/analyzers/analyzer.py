from typing import List, Dict, Callable, Any

Task = Dict[str, Any]

class TaskBoard:
    """Класс-анализатор для работы с задачами и историей операций."""
    
    def __init__(self, tasks: List[Task]):
        self._tasks = list(tasks)
        self._history = []

    def __call__(self, filter_func: Callable) -> 'TaskBoard':
        """Применяет фильтр к задачам и сохраняет его в историю."""
        self._tasks = list(filter(filter_func, self._tasks))
        self._history.append(filter_func.__name__)
        return self

    def __len__(self) -> int:
        return len(self._tasks)

    def __str__(self) -> str:
        shown = "\n".join(str(t) for t in self._tasks[:3])
        return f"TaskBoard[{len(self)}]:\n{shown}"

    def history(self) -> List[str]:
        """Возвращает историю примененных фильтров."""
        return list(self._history)
        
    def get_tasks(self) -> List[Task]:
        """Возвращает текущий список задач."""
        return self._tasks