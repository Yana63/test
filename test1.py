def show_welcome():
    print("=== Помощник для подготовки к зачёту ===")
    print("Вводи темы по одной. Когда закончишь, оставь строку пустой.")
    print("Потом отметь, какие темы уже выучены.\n")

def get_topics():
    topics = []
    while True:
        topic = input("Назови тему (или просто Enter, чтобы закончить): ").strip()
        if not topic:
            break
        if topic not in topics:
            topics.append(topic)
        else:
            print("Такая тема уже есть в списке.")
    return topics

def mark_learned(topics):
    learned = []
    print("\nВот все темы:")
    for i, t in enumerate(topics, 1):
        print(f"{i}. {t}")
    print("\nВводи номера выученных тем по одному (Enter — закончить):")
    while True:
        num_str = input("> ").strip()
        if not num_str:
            break
        try:
            num = int(num_str)
            if 1 <= num <= len(topics):
                topic = topics[num - 1]
                if topic not in learned:
                    learned.append(topic)
                else:
                    print("Эта тема уже отмечена как выученная.")
            else:
                print("Такого номера нет в списке.")
        except ValueError:
            print("Введи число, пожалуйста.")
    return learned

def show_summary(topics, learned):
    remaining = [t for t in topics if t not in learned]
    print("\n--- Итоги ---")
    print(f"Всего тем: {len(topics)}")
    print(f"Выучено: {len(learned)}")
    print(f"Осталось выучить: {len(remaining)}")
    if remaining:
        print("\nТемы, которые ещё нужно выучить:")
        for t in remaining:
            print("-", t)
    else:
        print("\n🎉 Отлично! Все темы выучены!")

def main():
    show_welcome()
    topics = get_topics()
    if not topics:
        print("Ты не добавила ни одной темы. Запусти программу ещё раз и введи темы.")
        return
    learned = mark_learned(topics)
    show_summary(topics, learned)

if __name__ == "__main__":
    main()