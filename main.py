from file_operations import FileManager
from directory_operations import DirectoryOperations
from data_processing import DataProcessing
from context_managers import (
    FileContextManager,
    ExecutionTimer,
    DirectoryContextManager,
)
from json import JSONDecodeError
                        

def main():
    files = FileManager()
    directories = DirectoryOperations()
    data = DataProcessing()
    users = []

    while True:
        print("\n===== FILE MANAGER =====")

        print("\n--- File Operations ---")
        print("1. Create file")
        print("2. Read file")
        print("3. Write file")
        print("4. Append file")
        print("5. Copy file")
        print("6. Move file")
        print("7. Delete file")

        print("\n--- Directory Operations ---")
        print("8. Create directory")
        print("9. Delete directory")
        print("10. List files")
        print("11. Search files")
        print("12. File size")
        print("13. File extension")

        print("\n--- Data Processing ---")
        print("14. Import JSON")
        print("15. Export CSV")
        print("16. Read CSV")
        print("17. Filter users")

        print("\n--- Context Managers ---")
        print("18. FileContextManager")
        print("19. DirectoryContextManager")

        print("\n0. Exit")

        choice = input("Choose operation: ")

        if choice == "0":
            print("Goodbye!")
            break

        try:
            with ExecutionTimer():
                # File Operations
                if choice == "1":
                    path = input("File path: ")
                    files.create_file(path)

                elif choice == "2":
                    path = input("File path: ")
                    files.read_file(path)

                elif choice == "3":
                    path = input("File path: ")
                    content = input("Enter text: ")
                    files.write_file(path, content)

                elif choice == "4":
                    path = input("File path: ")
                    content = input("Enter text: ")
                    files.append_file(path, content)

                elif choice == "5":
                    source = input("Source file: ")
                    destination = input("Destination: ")
                    files.copy_file(source, destination)

                elif choice == "6":
                    source = input("Source file: ")
                    destination = input("Destination: ")
                    files.move_file(source, destination)

                elif choice == "7":
                    path = input("File path: ")
                    files.delete_file(path)

                # Directory Operations
                elif choice == "8":
                    path = input("Directory path: ")
                    directories.create_directory(path)

                elif choice == "9":
                    path = input("Directory path: ")
                    directories.delete_directory(path)

                elif choice == "10":
                    path = input("Directory path: ")
                    directories.list_files(path)

                elif choice == "11":
                    path = input("Directory path: ")
                    pattern = input("Pattern: ")
                    directories.search_files(path, pattern)

                elif choice == "12":
                    path = input("File path: ")
                    directories.get_file_size(path)

                elif choice == "13":
                    path = input("File path: ")
                    directories.get_extension(path)

                # Data Processing
                elif choice == "14":
                    path = input("JSON file path: ")
                    users = data.import_json(path)
                    print(users)

                elif choice == "15":
                    path = input("CSV file path: ")
                    data.export_csv(path, users)
                    print("CSV exported successfully")

                elif choice == "16":
                    path = input("CSV file path: ")
                    data.read_csv(path)

                elif choice == "17":
                    key = input("Filter parameter: ")
                    value = input("Filter value: ")
                    if key == "age":
                        value = int(value)
                    result = data.filter_users(users, key, value)
                    for user in result:
                        print(user)

                # Context Managers
                elif choice == "18":
                    path = input("File path: ")
                    with FileContextManager(path, "r") as file:
                        for line in file:
                            print(line, end="")

                elif choice == "19":
                    path = input("Directory path: ")
                    with DirectoryContextManager(path) as folder:
                        print("Current directory:", folder)

                else:
                    print("Invalid operation")

        except FileNotFoundError:
            print("File or directory not found")
        except PermissionError:
            print("Permission denied")
        except FileExistsError:
            print("File or directory already exists")
        except IsADirectoryError:
            print("Expected a file, not a directory")
        except NotADirectoryError:
            print("Expected a directory")
        except JSONDecodeError:
            print("Invalid JSON format")
        except ValueError:
            print("Invalid value")
        except OSError as error:
            print(f"OS error: {error}")


if __name__ == "__main__":
    main()