import os

FILE = "todo.txt"

def load():
    tasks = []
    if os.path.exists(FILE):
        with open(FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.rstrip("\n")
                if "|" in line:
                    done, text = line.split("|", 1)
                    tasks.append({"done": done == "1", "text": text})
    return tasks

def save(tasks):
    with open(FILE, "w", encoding="utf-8") as f:
        for t in tasks:
            f.write(("1" if t["done"] else "0") + "|" + t["text"] + "\n")

def show(tasks):
    if not tasks:
        print("Список пуст.")
        return
    print("\n--- Мои дела ---")
    for i, t in enumerate(tasks, 1):
        mark = "[x]" if t["done"] else "[ ]"
        print(f"{i}. {mark} {t['text']}")

def main():
    tasks = load()
    while True:
        print("\n1. Показать  2. Добавить  3. Готово  4. Удалить  5. Выход")
        choice = input("Выбор: ").strip()

        if choice == "1":
            show(tasks)

        elif choice == "2":
            text = input("Что сделать? ").strip()
            if text:
                tasks.append({"done": False, "text": text})
                save(tasks)
                print("Добавлено!")
            else:
                print("Пусто — не добавлено.")

        elif choice == "3":
            show(tasks)
            try:
                n = int(input("Номер готового: ")) - 1
                tasks[n]["done"] = True
                save(tasks)
                print("Отмечено!")
            except (ValueError, IndexError):
                print("Нет такого номера.")

        elif choice == "4":
            show(tasks)
            try:
                n = int(input("Номер для удаления: ")) - 1
                tasks.pop(n)
                save(tasks)
                print("Удалено!")
            except (ValueError, IndexError):
                print("Нет такого номера.")

        elif choice == "5":
            print("Пока!")
            break
        else:
            print("Введи 1–5.")

if __name__ == "__main__":
    main()