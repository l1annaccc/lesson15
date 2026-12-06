import json
import csv
from pathlib import Path


class DataProcessing:
    def import_json(self, json_file: str) -> list:
        """Імпортує дані з JSON файлу"""
        with Path(json_file).open("r", encoding="utf-8") as file:
            users = json.load(file)
        return users

    def export_csv(self, path, users):
        """Експортує дані у CSV файл"""
        with Path(path).open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=users[0].keys())
            writer.writeheader()
            writer.writerows(users)

    def read_csv(self, csv_file: str) -> list:
        """Читає дані з CSV файлу"""
        with Path(csv_file).open("r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            users = [row for row in reader]
        return users

    def filter_users(self, users, key, value):
        """Фільтрує користувачів за заданим ключем та значенням"""
        result = []
        for user in users:
            if user.get(key) == value:
                result.append(user)
        return result

