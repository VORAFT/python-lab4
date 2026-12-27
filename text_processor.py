# text_processor.py
# Автор: Куценко Каріна

import re
from file_manager import read_text, write_lines

OUTPUT_FILE = "TF1_2.txt"


def extract_words(text: str) -> list[str]:
    """
    Виділяє зі стрічки всі слова,
    повністю відкидаючи пробіли та будь-які розділові знаки.
    """
    return re.findall(r"[^\W_]+", text, flags=re.UNICODE)


def save_words_to_file(source_file: str, target_file: str = OUTPUT_FILE) -> bool:
    """
    Частина б): читає вміст TF1_1.txt, виділяє слова без розділових знаків
    і записує кожне слово в окремий рядок TF1_2.txt.
    """
    raw_text = read_text(source_file)
    if raw_text is None:
        return False

    words = extract_words(raw_text)
    success = write_lines(target_file, words)
    if success:
        print(f"[OK] Виокремлено та збережено слів: {len(words)}.")
    return success


def display_file_by_lines(filename: str = OUTPUT_FILE) -> None:
    """Частина в): читає вміст TF1_2.txt та виводить його по рядках у консоль."""
    try:
        with open(filename, mode="r", encoding="utf-8") as file:
            print(f"\n--- Вміст файлу '{filename}' (по рядках) ---")
            for line_num, line in enumerate(file, start=1):
                print(f"{line_num:2d}. {line.rstrip()}")
            print("--- Кінець файлу ---")
    except FileNotFoundError:
        print(f"[Помилка] Не вдалося вивести файл '{filename}': файл не існує.")
    except OSError as error:
        print(f"[Помилка] Помилка під час читання '{filename}': {error}")


if __name__ == "__main__":
    if save_words_to_file("TF1_1.txt", OUTPUT_FILE):
        display_file_by_lines(OUTPUT_FILE)
