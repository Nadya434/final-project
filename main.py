def main():
    print("=" * 40)
    print("МОЙ ФИНАЛЬНЫЙ ПРОЕКТ")
    print("=" * 40)
    print("1. Приветствие")
    print("2. Калькулятор")
    print("3. Выход")
    
    choice = input("Выберите опцию: ")
    
    if choice == "1":
        name = input("Как вас зовут? ")
        print(f"Привет, {name}!")
    elif choice == "2":
        print("Здесь будет калькулятор...")
    else:
        print("До свидания!")

if __name__ == "__main__":
    main()
