from pathlib import Path
import os
import time


class FileContextManager:
    """Контекстний менеджер для роботи з файлами"""
    def __init__(self, path, mode):
        self.path = Path(path)
        self.mode = mode
        self.file = None

    def __enter__(self):
        self.file = self.path.open(self.mode, encoding="utf-8")
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.close()


class ExecutionTimer:
    """Контекстний менеджер для вимірювання часу виконання"""
    def __enter__(self):
        self.time = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback, description="Execution Time"):
        self.description = description
        self.end = time.perf_counter()
        self.elapsed_time = self.end - self.time
        print(f"{self.description}: {self.elapsed_time:.4f} seconds")


class DirectoryContextManager:
    """Контекстний менеджер для роботи з директоріями"""
    def __init__(self, path):
        self.path = Path(path)

    def __enter__(self):
        self.previous_path = Path.cwd()
        os.chdir(self.path)
        return Path.cwd()
    
    def __exit__(self, exc_type, exc_value, traceback):
        os.chdir(self.previous_path)
        