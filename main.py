# main.py
# Командний проєкт: Куценко Володимир (тімлід) та Куценко Каріна

from file_manager import INPUT_FILE, create_initial_file
from text_processor import OUTPUT_FILE, save_words_to_file, display_file_by_lines


def main() -> None:
    print("=== Практична робота №4. Варіант 1 ===\n")

    # Етап а): створення TF1_1.txt
    if not create_initial_file(INPUT_FILE):
        return

    # Етап б): читання TF1_1.txt -> очищення від пунктуації -> запис у TF1_2.txt
    if not save_words_to_file(INPUT_FILE, OUTPUT_FILE):
        return

    # Етап в): читання TF1_2.txt і друк по рядках
    display_file_by_lines(OUTPUT_FILE)


if __name__ == "__main__":
    main()
