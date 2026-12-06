import shutil
from pathlib import Path


class FileManager:
    def __init__(self):
        self.base_path = Path("files")
        self.base_path.mkdir(exist_ok=True)

    def create_file(self, filename: str)-> None:
        """Створює новий файл"""
        file_path = self.base_path / filename
        file_path.touch(exist_ok=True)

    def read_file(self, filename: str) -> str:
        """Читає вміст файлу"""
        file_path = self.base_path / filename
        if file_path.exists():
            with open(file_path, 'r') as f:
                return f.read()
        else:
            raise FileNotFoundError(f"{filename} does not exist.")

    def write_file(self, filename:str, content: str)-> None:
        """Записує вміст у файл"""
        file_path = self.base_path / filename
        with open(file_path, 'w') as f:
            f.write(content)

    def append_to_file(self, filename: str, content: str) -> None:
        """Додає вміст у кінець файлу"""
        file_path = self.base_path / filename
        with open(file_path, 'a') as f:
            f.write(content)

    def copy_file(self, filename: str, new_filename: str) -> None:
        """Копіює файл"""
        source_path = self.base_path / filename
        destination_path = self.base_path / new_filename
        if source_path.exists():
            shutil.copy(source_path, destination_path)
        else:
            raise FileNotFoundError(f"{filename} does not exist.")

    def move_file(self, filename: str, new_filename: str) -> None:
        """Переміщує файл"""
        source_path = self.base_path / filename
        destination_path = self.base_path / new_filename
        if source_path.exists():
            shutil.move(source_path, destination_path)
        else:
            raise FileNotFoundError(f"{filename} does not exist.")

    def delete_file(self, filename: str) -> None:
        """Видаляє файл"""
        file_path = self.base_path / filename
        if file_path.exists():
            file_path.unlink()
        else:
            raise FileNotFoundError(f"{filename} does not exist.")

    