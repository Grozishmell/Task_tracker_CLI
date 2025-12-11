import json
import os
import time



FILENAME = 'data.json'
STATUSES = {
    'planned': 'Запланирована',
    'in_progress': 'Выполняется',
    'completed': 'Выполнено'
}


def menu():
    print('Меню Task-tracker:')
    print('[1] Вывод списка задач')
    print('[2] Создать задачу:')
    print('[3] Изменить задачу:')
    print('[4] Удалить задачу')
    print("[5] Изменить статус на 'Выполняется'")
    print("[6] Изменить статус на 'Выполнено'")
    print("[7] Вывод списка задач по фильтру")
    print('[0] Выход')


def menu2():
    print('Выберите фильтр:')
    print('[1] Выполненные')
    print('[2] Запланированные')
    print('[3] Выполняются')
    print('[0] Назад')


def load_data():
    if not os.path.exists(FILENAME):
        return {}
    with open(FILENAME, 'r', encoding='utf-8') as f:
        return json.load(f)
    

def save_data(data):
    with open(FILENAME, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def add_info(description):
    data = load_data()
    new_id = str(get_next_id(data))
    timestamp = get_time()
    data[new_id] = {
        "description": description,
        "status": STATUSES['planned'],
        "createdAt": timestamp,
        "updatedAt": timestamp
    }
    save_data(data)
    print(f"Добавлена задача с id={new_id}")


def edit_info(task_id: str, value_info: dict):
    data = load_data()

    if task_id not in data:
        print(f"Задача с id={task_id} не найдена")
        return
    
    data[task_id].update(value_info)
    data[task_id]["updatedAt"] = get_time()
    save_data(data)
    print(f"Задача с id={task_id} успешно обновлена")


def delete_info(task_id: str):
    data = load_data()
    if task_id not in data:
        print(f"Задача с id={task_id} не найдена")
        return

    del data[task_id]
    save_data(data)
    print(f"Задача с id={task_id} успешно удалена")


def get_next_id(data):
    return max(map(int, data.keys()), default=0) + 1


def get_time():
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())


def change_status(task_id: str, new_status: str):
    data = load_data()
    if task_id not in data:
        print(f"Задача с id={task_id} не найдена")
        return
    
    data[task_id]["status"] = new_status
    data[task_id]["updatedAt"] = get_time()
    save_data(data)
    print(f"Статус задачи с id={task_id} успешно изменен на {new_status}")


def task_list(filter_status=None):
    data = load_data()
    headers = ["ID", "Description", "Status", "Created At", "Updated At"]
    rows = []

    for task_id, item in data.items():
        if filter_status is None or item["status"] == filter_status:
            rows.append([
                task_id,
                item["description"],
                item["status"],
                item["createdAt"],
                item["updatedAt"]
            ])

    if not rows:
        print("Нет записей")
        return
    
    all_rows = [headers] + rows
    col_widths = []
    for i in range(len(headers)):
        max_width = max(len(str(row[i])) for row in all_rows)
        col_widths.append(max_width)

    header_str = " | ".join(headers[i].ljust(col_widths[i]) for i in range(len(headers)))
    print(header_str)
    print("-" * (sum(col_widths) + 3 * (len(headers) - 1)))

    for row in rows:
        row_str = " | ".join(str(row[i]).ljust(col_widths[i]) for i in range(len(headers)))
        print(row_str)
    print()


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def main():
    while True:
        menu()
        try:
            choice = int(input('\nВыберите пункт меню: '))
        except ValueError:
            print("Ошибка: введите число.")
            continue
        
        clear_screen()
        
        if choice == 0:
            print("Выход из программы.")
            break

        elif choice == 1:
            print('Список задач:')
            task_list()

        elif choice == 2:
            description = input("Введите описание задачи: \n")
            add_info(description)

        elif choice == 3:
            task_list()
            task_id = input("Введите id задачи, которую нужно изменить: \n")
            new_description = input("Введите новое описание задачи: \n")
            edit_info(task_id, {"description": new_description})

        elif choice == 4:
            task_list()
            task_id = input("Введите id задачи, которую хотите удалить: \n")
            delete_info(task_id)

        elif choice == 5:
            task_list()
            task_id = input("Введите id задачи, статус которого вы хотите поменять на 'Выполняется': \n")
            change_status(task_id, STATUSES['in_progress'])

        elif choice == 6:
            task_list()
            task_id = input("Введите id задачи, статус которой вы хотите поменять на 'Выполнено': \n")
            change_status(task_id, STATUSES['completed'])

        elif choice == 7:
            while True:
                menu2()
                try:
                    filter_choice = int(input('\nВыберите фильтр: '))
                except ValueError:
                    print("Ошибка: введите число.")
                    continue

                clear_screen()
                if filter_choice == 0:
                    break
                elif filter_choice == 1:
                    task_list(STATUSES['completed'])
                elif filter_choice == 2:
                    task_list(STATUSES['planned'])
                elif filter_choice == 3:
                    task_list(STATUSES['in_progress'])
                else:
                    print("Некорректный выбор")
                break
        else:
            print('Подумай головой')


if __name__ == '__main__':
    main()
