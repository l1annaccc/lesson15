import os
from pathlib import Path


class DirectoryOperations:
    def create_directory(self, path):
        """Створює директорію"""
        file = Path(path)
        file.mkdir(parents=True, exist_ok=True)
        print(f"Directory '{path}' created successfully.")

    def delete_directory(self, path):
        """Видаляє директорію"""
        file = Path(path)
        file.rmdir()
        print(f"Directory '{path}' deleted successfully.")

    def list_files(self, path):
        """Перелічує файли в директорії"""
        file = Path(path)
        for file in file.iterdir():
            if file.is_file():
                print(file.name)

    def search_file(self, path, filename):
        """Шукає файл в директорії"""
        file = Path(path)
        if not file.exists():
            raise FileNotFoundError
        if not file.is_dir():
            raise NotADirectoryError
        for file in file.rglob(filename):
            if file.is_file():
                print(file.name)

    def get_file_size(self, path, filename):
        """Повертає розмір файлу"""
        file = Path(path) / filename
        if file.is_dir():
            raise IsADirectoryError
        print(f"Size of '{filename}': {file.stat().st_size} bytes")

    def get_extension(self, path, filename):
        """Повертає розширення файлу"""
        file = Path(path) / filename
        if file.is_dir():
            raise IsADirectoryError
        print(f"Extension of '{filename}': {file.suffix}")
        print(file.suffix)
