import functools
from typing import Callable, Any

def log_calls(func: Callable) -> Callable:
    """Декоратор, логирующий вызов функции и её результат."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        result = func(*args, **kwargs)
        print(f"{func.__name__}{args}{kwargs} -> {result}")
        return result
    return wrapper

def count_calls(func: Callable) -> Callable:
    """Декоратор, считающий количество вызовов функции."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper

def retry(times: int = 3) -> Callable:
    """Декоратор, повторяющий вызов функции при ошибке заданное число раз."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_error = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_error = e
            raise last_error
        return wrapper
    return decorator