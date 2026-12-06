from typing import List, Dict, Callable, Any

Task = Dict[str, Any]

class TaskPipeline:
    """Класс-конвейер для последовательной обработки задач."""
    
    def __init__(self, filters: List[Callable]):
        self._filters = list(filters)

    def process(self, tasks: List[Task]) -> List[Task]:
        """Применяет все фильтры конвейера к списку задач."""
        result = list(tasks)
        for f in self._filters:
            result = list(filter(f, result))
            # Принт убран, как требует задание
        return result

    def __len__(self) -> int:
        return len(self._filters)

    def __iter__(self):
        return iter(self._filters)