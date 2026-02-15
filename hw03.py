import sys
from pathlib import Path
from colorama import Fore, Style, init


init(autoreset=True)


def main():
    if len(sys.argv) < 2:
        print(f"{Fore.RED} Вкажіть шлях до директорії")
        return
    
    root_path = Path(sys.argv[1])

    if root_path.exists() and root_path.is_dir():
        print(f"{Fore.BLUE} {root_path.name}")
        visualize_directory(root_path, indent="    ")
    else:
        print(f"{Fore.RED} Вказаний шлях не існує або не є папкою")


def visualize_directory(path, indent=""):
    # Перевіряємо вміст папки
    for item in path.iterdir():
        if item.is_dir():
            # Друкуємо назву папки синім
            print(f"{indent}{Fore.BLUE} {item.name}")
            # Йдемо глибше, додаючи відступ
            visualize_directory(item, indent + "    ")
        else:
            # Друкуємо назву файлу зеленим
            print(f"{indent}{Fore.GREEN} {item.name}")


if __name__ == "__main__":
    main()
    