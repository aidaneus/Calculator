def simple_calculator():
    """Простой калькулятор с основными арифметическими операциями"""
    
    print("\n" + "="*40)
    print("=== ПРОСТОЙ КАЛЬКУЛЯТОР ===")
    print("="*40)
    print("Доступные операции:")
    print("  +  - сложение")
    print("  -  - вычитание")
    print("  *  - умножение")
    print("  /  - деление")
    print("  ** - возведение в степень")
    print("  %  - остаток от деления")
    print("="*40)
    print("Введите 'q' для выхода")
    print("="*40)
    
    while True:
        try:
            # Ввод данных
            print("\nВведите выражение (например: 5 + 3)")
            user_input = input(">>> ").strip()
            
            # Проверка на выход
            if user_input.lower() == 'q':
                print("\nСпасибо за использование калькулятора!")
                break
            
            # Парсинг ввода
            parts = user_input.split()
            
            if len(parts) != 3:
                print("Ошибка: используйте формат 'число операция число'")
                print("Пример: 10 + 5 или 8 * 2")
                continue
            
            num1_str, operator, num2_str = parts
            
            # Преобразование в числа
            try:
                num1 = float(num1_str)
                num2 = float(num2_str)
            except ValueError:
                print("Ошибка: введите корректные числа")
                continue
            
            # Выполнение операции
            result = None
            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                if num2 == 0:
                    print("Ошибка: деление на ноль невозможно!")
                    continue
                result = num1 / num2
            elif operator == '**':
                result = num1 ** num2
            elif operator == '%':
                if num2 == 0:
                    print("Ошибка: деление на ноль невозможно!")
                    continue
                result = num1 % num2
            else:
                print(f"Ошибка: неизвестная операция '{operator}'")
                continue
            
            # Вывод результата
            print(f"Результат: {num1} {operator} {num2} = {result}")
            
        except KeyboardInterrupt:
            print("\n\nПрограмма прервана пользователем.")
            break
        except Exception as e:
            print(f"Неизвестная ошибка: {e}")

def calculator_with_history():
    """Калькулятор с сохранением истории вычислений"""
    
    history = []
    
    print("\n" + "="*40)
    print("=== КАЛЬКУЛЯТОР С ИСТОРИЕЙ ===")
    print("="*40)
    print("Доступные операции: + - * / ** %")
    print("Специальные команды:")
    print("  history - показать историю")
    print("  clear   - очистить историю")
    print("  q       - выход")
    print("="*40)
    
    while True:
        try:
            user_input = input("\n>>> ").strip()
            
            # Специальные команды
            if user_input.lower() == 'q':
                print("\nВыход из калькулятора. До свидания!")
                break
            elif user_input.lower() == 'history':
                if not history:
                    print("История вычислений пуста")
                else:
                    print("\nИстория вычислений:")
                    for i, record in enumerate(history, 1):
                        print(f"{i:2}. {record}")
                continue
            elif user_input.lower() == 'clear':
                history.clear()
                print("История очищена")
                continue
            
            # Парсинг математического выражения
            parts = user_input.split()
            
            if len(parts) == 3:
                num1_str, operator, num2_str = parts
                
                # Преобразование в числа
                try:
                    num1 = float(num1_str)
                    num2 = float(num2_str)
                except ValueError:
                    print("Ошибка: введите корректные числа")
                    continue
                
                # Выполнение операции
                result = None
                error = None
                
                if operator == '+':
                    result = num1 + num2
                elif operator == '-':
                    result = num1 - num2
                elif operator == '*':
                    result = num1 * num2
                elif operator == '/':
                    if num2 == 0:
                        error = "Ошибка: деление на ноль!"
                    else:
                        result = num1 / num2
                elif operator == '**':
                    result = num1 ** num2
                elif operator == '%':
                    if num2 == 0:
                        error = "Ошибка: деление на ноль!"
                    else:
                        result = num1 % num2
                else:
                    error = f"Неизвестная операция: {operator}"
                
                if error:
                    print(error)
                else:
                    record = f"{num1} {operator} {num2} = {result}"
                    print(f"Результат: {result}")
                    history.append(record)
            else:
                print("Ошибка: используйте формат 'число операция число'")
                print("Пример: 7 * 8 или 15 / 3")
                
        except KeyboardInterrupt:
            print("\nПрограмма завершена.")
            break
        except Exception as e:
            print(f"Ошибка: {e}")

def main():
    """Главное меню программы"""
    
    print("╔══════════════════════════════════════╗")
    print("║      КАЛЬКУЛЯТОР НА PYTHON           ║")
    print("╚══════════════════════════════════════╝")
    print("\nВыберите режим работы:")
    print("1. Простой калькулятор")
    print("2. Калькулятор с историей вычислений")
    print("3. Выход")
    
    while True:
        choice = input("\nВаш выбор (1-3): ").strip()
        
        if choice == '1':
            simple_calculator()
            break
        elif choice == '2':
            calculator_with_history()
            break
        elif choice == '3':
            print("До свидания!")
            break
        else:
            print("Пожалуйста, введите 1, 2 или 3")

# Запуск программы
if __name__ == "__main__":
    main()