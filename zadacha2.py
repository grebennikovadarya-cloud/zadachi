def prepare_words(text):
    text = text.lower()
    symbols = '.,!?:;'

    for char in symbols:
        text = text.replace(char, ' ')

    words = text.split()
    return words

def show_statistics(words, unique_words, freq):
    if not words:
        print("Слова не найдены.")
        return

    print(f"\nСтатистика")
    print(f"Всего слов: {len(words)}")
    print(f"Различных слов: {len(unique_words)}")
    print("Частота слов (по алфавиту):")

    for word in sorted(unique_words):
        print(f"  {word}: {freq[word]}")

def find_word(freq):
    search_word = input("Введите слово для поиска: ").strip().lower()
    count = freq.get(search_word, 0)
    print(f"Слово '{search_word}' встречается {count} раз(а).")

def find_long_words(unique_words):
    while True:
        try:
            min_len = int(input("Введите минимальную длину слова: "))
            if min_len <= 0:
                print("Ошибка: длина должна быть больше нуля. Повторите ввод.")
                continue
            break
        except ValueError:
            print("Ошибка: введите целое число. Повторите ввод.")

    long_words = [word for word in unique_words if len(word) >= min_len]

    if not long_words:
        print("Подходящих слов не найдено.")
        return

    sorted = sorted(long_words, key=lambda w: (-len(w), w))

    print(f"Слова длиной от {min_len} символов:")
    print(", ".join(sorted))

text = input("Введите текст для анализа: ")
words = prepare_words(text)

unique_words = set(words)
freq = {}
for word in words:
    freq[word] = freq.get(word, 0) + 1

while True:
    print("\nМЕНЮ")
    print("1. Показать статистику")
    print("2. Поиск слова")
    print("3. Вывод длинных слов")
    print("4. Ввести новый текст")
    print("5. Выход")

    choice = input("Выберите действие (1-5): ")

    if choice == '1':
        show_statistics(words, unique_words, freq)

    elif choice == '2':
        find_word(freq)

    elif choice == '3':
        find_long_words(unique_words)

    elif choice == '4':
        text = input("Введите новый текст: ")
        words = prepare_words(text)
        unique_words = set(words)
        freq = {}
        for word in words:
            freq[word] = freq.get(word, 0) + 1
        print("Текст обновлен")

    elif choice == '5':
        print("Выход из программы. До свидания!")
        break

    else:
        print("Ошибка: неизвестная команда. Выберите от 1 до 5.")