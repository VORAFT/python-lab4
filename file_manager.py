# file_manager.py
# Автор: Куценко Володимир (тімлід)

INPUT_FILE = "TF1_1.txt"

SAMPLE_LINES = [
    "Осінь прийшла швидко: вітер, дощ, жовте листя...",
    "Програмування на Python — це зручно, логічно і цікаво!",
    "Чи все готово? Так; ми перевіримо кожне слово (і цифру 2026) без винятку."
]


def write_lines(filename: str, lines: list[str]) -> bool:
    """Записує список рядків у текстовий файл."""
    try:
        with open(filename, mode="w", encoding="utf-8") as file:
            for line in lines:
                file.write(line + "\n")
    except (OSError, PermissionError) as error:
        print(f"[Помилка запису] Не вдалося відкрити або записати файл '{filename}': {error}")
        return False
    print(f"[OK] Файл '{filename}' успішно створено ({len(lines)} рядків).")
    return True


def read_text(filename: str) -> str | None:
    """Зчитує весь вміст текстового файлу."""
    try:
        with open(filename, mode="r", encoding="utf-8") as file:
            content = file.read()
    except FileNotFoundError:
        print(f"[Помилка] Файл '{filename}' не знайдено.")
        return None
    except OSError as error:
        print(f"[Помилка читання] Не вдалося відкрити файл '{filename}': {error}")
        return None
    return content


def create_initial_file(filename: str = INPUT_FILE) -> bool:
    """Частина а): створює файл TF1_1.txt із рядками різної довжини."""
    return write_lines(filename, SAMPLE_LINES)


if __name__ == "__main__":
    create_initial_file()
    # Перевірка роботи обробки помилки try-except на неіснуючому файлі:
    read_text("nonexistent_file.txt")
