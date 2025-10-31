# используется для сортировки
from operator import itemgetter

class HardDisk:
    """Жесткий диск"""
    def __init__(self, id, model, capacity, computer_id):
        self.id = id
        self.model = model
        self.capacity = capacity  # в GB
        self.computer_id = computer_id

class Computer:
    """Компьютер"""
    def __init__(self, id, name):
        self.id = id
        self.name = name

class HardDiskComputer:
    """'Жесткие диски компьютера' для реализации связи многие-ко-многим"""
    def __init__(self, computer_id, hard_disk_id):
        self.computer_id = computer_id
        self.hard_disk_id = hard_disk_id

# Компьютеры
computers = [
    Computer(1, 'Игровой компьютер'),
    Computer(2, 'Офисный компьютер'),
    Computer(3, 'Серверный компьютер'),
    Computer(11, 'Домашний компьютер'),
    Computer(22, 'Рабочий компьютер'),
    Computer(33, 'Резервный компьютер'),
]

# Жесткие диски
hard_disks = [
    HardDisk(1, 'Seagate Barracuda', 1000, 1),
    HardDisk(2, 'WD Blue', 2000, 2),
    HardDisk(3, 'Samsung SSD', 500, 3),
    HardDisk(4, 'Toshiba P300', 3000, 3),
    HardDisk(5, 'Crucial MX500', 1000, 3),
]

# Связи многие-ко-многим
hard_disks_computers = [
    HardDiskComputer(1, 1),
    HardDiskComputer(2, 2),
    HardDiskComputer(3, 3),
    HardDiskComputer(3, 4),
    HardDiskComputer(3, 5),
    HardDiskComputer(11, 1),
    HardDiskComputer(22, 2),
    HardDiskComputer(33, 3),
    HardDiskComputer(33, 4),
    HardDiskComputer(33, 5),
]

def main():
    """Основная функция"""

    # Соединение данных один-ко-многим
    one_to_many = [(hd.model, hd.capacity, c.name)
                   for c in computers
                   for hd in hard_disks
                   if hd.computer_id == c.id]

    # Соединение данных многие-ко-многим
    many_to_many_temp = [(c.name, hdc.computer_id, hdc.hard_disk_id)
                         for c in computers
                         for hdc in hard_disks_computers
                         if c.id == hdc.computer_id]

    many_to_many = [(hd.model, hd.capacity, comp_name)
                    for comp_name, comp_id, hd_id in many_to_many_temp
                    for hd in hard_disks if hd.id == hd_id]

    print('Задание A1')
    res_11 = sorted(one_to_many, key=itemgetter(2))
    print(res_11)

    print('\nЗадание A2')
    res_12_unsorted = []
    # Перебираем все компьютеры
    for c in computers:
        # Список жестких дисков компьютера
        c_hds = list(filter(lambda i: i[2] == c.name, one_to_many))
        # Если компьютер не пустой
        if len(c_hds) > 0:
            # Емкости жестких дисков компьютера
            c_capacities = [capacity for _, capacity, _ in c_hds]
            # Суммарная емкость жестких дисков компьютера
            c_capacities_sum = sum(c_capacities)
            res_12_unsorted.append((c.name, c_capacities_sum))

    # Сортировка по суммарной емкости
    res_12 = sorted(res_12_unsorted, key=itemgetter(1), reverse=True)
    print(res_12)

    print('\nЗадание A3')
    res_13 = {}
    # Перебираем все компьютеры
    for c in computers:
        if 'компьютер' in c.name:
            # Список жестких дисков компьютера
            c_hds = list(filter(lambda i: i[2] == c.name, many_to_many))
            # Только модели жестких дисков
            c_hds_models = [x for x, _, _ in c_hds]
            # Добавляем результат в словарь
            # ключ - компьютер, значение - список моделей
            res_13[c.name] = c_hds_models

    print(res_13)

if __name__ == '__main__':
    main()
