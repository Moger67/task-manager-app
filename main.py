"""
Менеджер задач — консольное приложение для управления списком дел.
Авторы: Ярулин Л.А., Капустенный А.Д.
"""

import json
import os
from datetime import datetime

DATA_FILE = "tasks.json"


def load_tasks():
    """Загрузить задачи из файла."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    """Сохранить задачи в файл."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def add_task(tasks):
    """Добавить новую задачу."""
    title = input("Введите название задачи: ").strip()
    if not title:
        print("❌ Название не может быть пустым!")
        return
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "done": False,
        "created": datetime.now().strftime("%d.%m.%Y %H:%M"),
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"✅ Задача «{title}» добавлена!")


def show_tasks(tasks):
    """Показать все задачи."""
    if not tasks:
        print("📋 Список задач пуст.")
        return
    print("\n" + "=" * 50)
    print("📋 СПИСОК ЗАДАЧ")
    print("=" * 50)
    for task in tasks:
        status = "✅" if task["done"] else "⬜"
        print(f"  {task['id']}. {status} {task['title']}  ({task['created']})")
    print("=" * 50)
    done_count = sum(1 for t in tasks if t["done"])
    print(f"  Выполнено: {done_count}/{len(tasks)}")
    print()


def complete_task(tasks):
    """Отметить задачу как выполненную."""
    show_tasks(tasks)
    if not tasks:
        return
    try:
        task_id = int(input("Введите номер задачи: "))
        for task in tasks:
            if task["id"] == task_id:
                task["done"] = True
                save_tasks(tasks)
                print(f"✅ Задача «{task['title']}» выполнена!")
                return
        print("❌ Задача с таким номером не найдена.")
    except ValueError:
        print("❌ Введите число!")


def delete_task(tasks):
    """Удалить задачу."""
    show_tasks(tasks)
    if not tasks:
        return
    try:
        task_id = int(input("Введите номер задачи для удаления: "))
        for i, task in enumerate(tasks):
            if task["id"] == task_id:
                removed = tasks.pop(i)
                save_tasks(tasks)
                print(f"🗑️ Задача «{removed['title']}» удалена!")
                return
        print("❌ Задача с таким номером не найдена.")
    except ValueError:
        print("❌ Введите число!")


def main():
    """Главная функция — меню приложения."""
    print("=" * 50)
    print("  📝 МЕНЕДЖЕР ЗАДАЧ v1.0")
    print("  Авторы: Ярулин Л.А., Капустенный А.Д.")
    print("=" * 50)

    tasks = load_tasks()

    while True:
        print("\nМеню:")
        print("  1. 📋 Показать задачи")
        print("  2. ➕ Добавить задачу")
        print("  3. ✅ Отметить выполненной")
        print("  4. 🗑️  Удалить задачу")
        print("  5. 🚪 Выход")

        choice = input("\nВыберите действие (1-5): ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("👋 До свидания!")
            break
        else:
            print("❌ Неверный выбор, попробуйте снова.")


if __name__ == "__main__":
    main()
