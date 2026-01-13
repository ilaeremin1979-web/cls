import random
import time

# Список героев Clash Royale
clash_royale_characters = [
    "Гигант", "Всадник на кабане", "П.Е.К.К.А", "Маленький дракон", 
    "Принц", "Колдун", "Ледяной колдун", "Громовержец", "Бандитка", 
    "Мегарыцарь", "Спарки", "Пламенный дракон", "Принцесса", 
    "Ледяной дух", "Скелеты", "Армия скелетов", "Ведьма", "Ночная ведьма", 
    "Шахтер", "Элитные варвары", "Голем", "Шар", "Экзекутор", "Мушкетер",
    "Три мушкетера", "Валькирия", "Миньоны", "Орда миньонов", "Адская гончая"
]

def start_game():
    print("--- Добро пожаловать в Clash Royale Alias! ---")
    print("Правила: Объясните слово, не называя его и однокоренные слова.")
    
    # Настройка игры
    try:
        duration = int(input("Введите время раунда в секундах (например, 60): "))
    except ValueError:
        duration = 60
        print("Ошибка ввода. Установлено стандартное время: 60 сек.")

    words_pool = clash_royale_characters.copy()
    random.shuffle(words_pool)
    
    score = 0
    start_time = time.time()
    
    print("\nИгра начинается! Нажмите Enter, чтобы увидеть слово. Введите 'skip', чтобы пропустить.")
    
    while time.time() - start_time < duration:
        if not words_pool:
            print("Слова закончились!")
            break
            
        current_word = words_pool.pop()
        remaining_time = int(duration - (time.time() - start_time))
        
        print(f"\nСЛОВО: *** {current_word.upper()} ***")
        print(f"(Осталось времени: {remaining_time} сек.)")
        
        user_input = input("Угадано? (Enter - Да, 's' - пропустить): ").lower()
        
        if user_input == 's':
            print("Пропущено.")
            continue
        else:
            score += 1
            print(f"Отлично! Очки: {score}")

    print("\n--- ВРЕМЯ ВЫШЛО! ---")
    print(f"Ваш итоговый счет: {score}")

if name == "__main__":
    start_game()