def find_min_max(arr, low, high):
    # If one element
    if low == high:
        return arr[low], arr[low]
    
    # If gtwo elements
    elif high == low + 1:
        if arr[low] < arr[high]:
            return arr[low], arr[high]
        else:
            return arr[high], arr[low]
    
    # Split in two parts
    mid = (low + high) // 2
    min1, max1 = find_min_max(arr, low, mid)
    min2, max2 = find_min_max(arr, mid + 1, high)
    
    # Merge results
    overall_min = min(min1, min2)
    overall_max = max(max1, max2)
    
    return overall_min, overall_max


# Testing
if __name__ == "__main__":
    arr = [5, 2, 9, 1, 7, 3, 8, 4]
    print("Масив:", arr)
    minimum, maximum = find_min_max(arr, 0, len(arr) - 1)
    print("Мінімум:", minimum)
    print("Максимум:", maximum)




from typing import List, Dict
from dataclasses import dataclass

@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int

@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    """
    Оптимізує чергу 3D-друку згідно з пріоритетами та обмеженнями принтера
    """

    # Convert data in dataclass
    jobs = [PrintJob(**job) for job in print_jobs]
    printer = PrinterConstraints(**constraints)

    # 1️⃣ Start to sort
    jobs.sort(key=lambda x: x.priority)

    print_order = []
    total_time = 0

    # 2️⃣ Групуємо завдання у партії для одночасного друку
    i = 0
    while i < len(jobs):
        group = []
        group_volume = 0
        group_times = []

        # 3️⃣ Жадібно додаємо завдання до групи, поки не перевищимо обмеження
        while i < len(jobs):
            job = jobs[i]
            if (group_volume + job.volume <= printer.max_volume) and (len(group) < printer.max_items):
                group.append(job)
                group_volume += job.volume
                group_times.append(job.print_time)
                i += 1
            else:
                break  # поточна група заповнена

        # 4️⃣ Час групи — це максимальний час серед усіх завдань
        if group:
            total_time += max(group_times)
            for j in group:
                print_order.append(j.id)

    return {
        "print_order": print_order,
        "total_time": total_time
    }


# 🔹 Testing
def test_printing_optimization():
    # Тест 1: Моделі однакового пріоритету
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    # Тест 2: Моделі різних пріоритетів
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}
    ]

    # Тест 3: Перевищення обмежень об'єму
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("Тест 1 (однаковий пріоритет):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Порядок друку: {result1['print_order']}")
    print(f"Загальний час: {result1['total_time']} хвилин")

    print("\nТест 2 (різні пріоритети):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Порядок друку: {result2['print_order']}")
    print(f"Загальний час: {result2['total_time']} хвилин")

    print("\nТест 3 (перевищення обмежень):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Порядок друку: {result3['print_order']}")
    print(f"Загальний час: {result3['total_time']} хвилин")


if __name__ == "__main__":
    test_printing_optimization()



