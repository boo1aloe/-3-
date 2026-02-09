"""
Модуль с функциями и глобальными переменными для игры "Виселица на поле чудес"
"""

# Глобальные переменные
WORDS_FILE = "words.txt"
GALLOWS_DIR = "gallows"
MAX_MISTAKES = 6
HIDDEN_SYMBOL = "_"

# Глобальные структуры данных
words_data = {}
current_word = ""
current_description = ""
hidden_word = []
used_letters = []
mistakes_count = 0

def initialize_game():
    """Инициализация игры - загрузка слов из файла"""
    global words_data
    
    try:
        with open(WORDS_FILE, 'r', encoding='utf-8') as file:
            for line in file:
                if '|' in line:
                    word, description = line.strip().split('|')
                    words_data[word.upper()] = description
    except FileNotFoundError:
        # Запасные слова, если файл не найден
        words_data = {
            "ПИТОН": "Язык программирования",
            "МОДУЛЬ": "Часть программы",
            "ФУНКЦИЯ": "Блок кода с определенной задачей"
        }

def select_random_word():
    """Выбор случайного слова из загруженных"""
    import random
    global current_word, current_description, hidden_word, used_letters, mistakes_count
    
    if words_data:
        current_word = random.choice(list(words_data.keys()))
        current_description = words_data[current_word]
        hidden_word = [HIDDEN_SYMBOL] * len(current_word)
        used_letters = []
        mistakes_count = 0
        return True
    return False

def display_gallows():
    """Отображение текущего состояния виселицы"""
    global mistakes_count
    
    filename = f"{GALLOWS_DIR}/gallow_{mistakes_count}.txt"
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            print(file.read())
    except FileNotFoundError:
        # Простой вывод, если файл не найден
        print(f"\nОшибок: {mistakes_count}/{MAX_MISTAKES}")

def display_game_state():
    """Отображение текущего состояния игры"""
    print("\n" + "="*50)
    display_gallows()
    print(f"\nОписание: {current_description}")
    print(f"\nСлово: {' '.join(hidden_word)}")
    print(f"\nИспользованные буквы: {', '.join(sorted(used_letters)) if used_letters else 'пока нет'}")
    print(f"Осталось ошибок: {MAX_MISTAKES - mistakes_count}")

def process_letter(letter):
    """Обработка введенной буквы"""
    global hidden_word, mistakes_count, used_letters
    
    letter = letter.upper()
    
    if letter in used_letters:
        print("Эта буква уже использовалась!")
        return False
    
    used_letters.append(letter)
    
    if letter in current_word:
        # Открываем угаданные буквы
        for i, char in enumerate(current_word):
            if char == letter:
                hidden_word[i] = letter
        print(f"Правильно! Буква '{letter}' есть в слове.")
        return True
    else:
        mistakes_count += 1
        print(f"Неправильно! Буквы '{letter}' нет в слове.")
        return False

def check_win():
    """Проверка, выиграл ли игрок"""
    return HIDDEN_SYMBOL not in hidden_word

def check_loss():
    """Проверка, проиграл ли игрок"""
    return mistakes_count >= MAX_MISTAKES

def reveal_word():
    """Показать загаданное слово"""
    return current_word

def get_player_input():
    """Получение ввода от игрока"""
    while True:
        try:
            letter = input("\nВведите букву: ").strip().upper()
            if len(letter) != 1 or not letter.isalpha():
                print("Пожалуйста, введите одну букву!")
                continue
            return letter
        except KeyboardInterrupt:
            print("\n\nИгра прервана!")
            exit()
        except:
            print("Ошибка ввода. Попробуйте еще раз.")

def play_again():
    """Спросить, хочет ли игрок сыграть еще раз"""
    while True:
        try:
            response = input("\nХотите сыграть еще раз? (да/нет): ").strip().lower()
            if response in ['да', 'д', 'yes', 'y']:
                return True
            elif response in ['нет', 'н', 'no', 'n']:
                return False
            else:
                print("Пожалуйста, ответьте 'да' или 'нет'.")
        except KeyboardInterrupt:
            return False
        except:
            print("Ошибка ввода. Попробуйте еще раз.")

def show_welcome_message():
    """Показать приветственное сообщение"""
    print("="*60)
    print("        ДОБРО ПОЖАЛОВАТЬ В ИГРУ 'ВИСЕЛИЦА НА ПОЛЕ ЧУДЕС'!")
    print("="*60)
    print("\nПравила:")
    print("1. Вам будет дано описание слова")
    print("2. Угадывайте буквы по одной")
    print("3. У вас есть 6 попыток на ошибки")
    print("4. Если виселица будет достроена - вы проиграли")
    print("\nУдачи!")