"""
Основной код игры "Виселица на поле чудес"
"""

# Импорт модуля с функциями
import game_module as game

def main_game_loop():
    """Основной игровой цикл"""
    # Инициализация игры
    game.initialize_game()
    
    # Показать приветствие
    game.show_welcome_message()
    
    # Основной цикл игры
    while True:
        # Выбрать случайное слово
        if not game.select_random_word():
            print("Не удалось загрузить слова для игры!")
            break
        
        # Игровой раунд
        game_round_active = True
        
        while game_round_active:
            # Показать текущее состояние
            game.display_game_state()
            
            # Получить ввод игрока
            player_letter = game.get_player_input()
            
            # Обработать букву
            game.process_letter(player_letter)
            
            # Проверить условия окончания игры
            if game.check_win():
                game.display_game_state()
                print("\n🎉 ПОЗДРАВЛЯЮ! Вы выиграли!")
                print(f"Загаданное слово: {game.reveal_word()}")
                game_round_active = False
            elif game.check_loss():
                game.display_game_state()
                print(f"\n💀 ИГРА ОКОНЧЕНА! Вы проиграли!")
                print(f"Загаданное слово было: {game.reveal_word()}")
                game_round_active = False
        
        # Предложить сыграть еще раз
        if not game.play_again():
            print("\nСпасибо за игру! До свидания!")
            break
        else:
            print("\n" + "="*60)
            print("         НОВАЯ ИГРА!")
            print("="*60)

# Запуск игры
if __name__ == "__main__":
    main_game_loop()