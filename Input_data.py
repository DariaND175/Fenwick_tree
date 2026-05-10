import random
from Fenwick_tree import FenwickTree
import time

class TestAlg:
    def __init__(self):
        """Инициализатор."""

        self.array = []

        self.add_times = []
        self.add_counter = []
        self.add_values = []

        self.find_times = []
        self.find_counter = []
        self.find_values = []

        self.remove_times = []
        self.remove_counter = []
        self.remove_values = []

        self.fenwick = FenwickTree(20000)

    def make_data(self):
        """Создание массива из чисел.

        Returns:
            self.array: массив
        """

        for _ in range(10_000):
            i = random.randint(1,20_000)
            self.array.append(i)

        return self.array

    def add_elements(self):
        """Добавление элемента."""

        for i,value in enumerate(self.array):
            self.fenwick.counter = 0

            start_time = time.perf_counter()
            self.fenwick.add(value,1)
            finish_time = time.perf_counter()
            all_time = finish_time - start_time

            self.add_values.append(value)
            self.add_counter.append(self.fenwick.counter)
            self.add_times.append(all_time)

    def find_elements(self):
        """Поиск элемента."""

        data = random.sample(self.array, 100)

        for i,value in enumerate(data):
            self.fenwick.counter = 0

            start_time = time.perf_counter()

            rank_before = self.fenwick.prefix_sum(value - 1)
            position = self.fenwick.find_index_by_sum(rank_before + 1)

            finish_time = time.perf_counter()
            all_time = finish_time - start_time

            self.find_values.append(value)
            self.find_times.append(all_time)
            self.find_counter.append(self.fenwick.counter)

    def remove_elements(self):
        """Удаление элемента."""

        existing = [x for x in set(self.array) if self.fenwick.get_value(x) > 0]
        data = random.sample(existing, 1000)

        for i, value in enumerate(data):
            self.fenwick.counter = 0

            start_time = time.perf_counter()
            self.fenwick.remove(value)
            finish_time = time.perf_counter()
            all_time = finish_time - start_time

            self.remove_values.append(value)
            self.remove_times.append(all_time)
            self.remove_counter.append(self.fenwick.counter)

    def result_output(self):
        """Вывод элемента."""

        print(f"\nРезультат добавления 10000 элементов:")

        for i in range(len(self.add_times)):
            print(f"{self.add_values[i]}|{self.add_times[i]:.8f}|{self.add_counter[i]}")

        print("="*50)
        print(f"\nРезультат поиска 100 элементов:")

        for i in range(len(self.find_times)):
            print(f"{self.find_values[i]}|{self.find_times[i]:.8f}|{self.find_counter[i]}")

        print("="*50)
        print(f"\nРезультат удаления 1000 элементов:")

        for i in range(len(self.remove_times)):
            print(f"{self.remove_values[i]}|{self.remove_times[i]:.8f}|{self.remove_counter[i]}")

        print("=" * 50)
        print("Сводная информация")
        print("\n1. ДОБАВЛЕНИЕ 10000 элементов:")
        print(f"   Общее время: {sum(self.add_times):.6f} сек")
        print(f"   Среднее время: {sum(self.add_times) / len(self.add_times):.8f} сек")
        print(f"   Среднее операций: {sum(self.add_counter) / len(self.add_counter):.1f}")
        print(f"   Мин операций: {min(self.add_counter)}")
        print(f"   Макс операций: {max(self.add_counter)}")
        print(f"   Всего операций: {sum(self.add_counter)}")

        print("\n2. ПОИСК 100 элементов:")
        print(f"   Общее время: {sum(self.find_times):.4f} сек")
        print(f"   Среднее время: {sum(self.find_times) / len(self.find_times):.8f} сек")
        print(f"   Среднее операций: {sum(self.find_counter) / len(self.find_counter):.1f}")
        print(f"   Мин операций: {min(self.find_counter)}")
        print(f"   Макс операций: {max(self.find_counter)}")

        print("\n3. УДАЛЕНИЕ 1000 элементов:")
        print(f"   Общее время: {sum(self.remove_times):.4f} сек")
        print(f"   Среднее время: {sum(self.remove_times) / len(self.remove_times):.8f} сек")
        print(f"   Среднее операций: {sum(self.remove_counter) / len(self.remove_counter):.1f}")
        print(f"   Мин операций: {min(self.remove_counter)}")
        print(f"   Макс операций: {max(self.remove_counter)}")

if __name__ == "__main__":
    tester = TestAlg()

    tester.make_data()
    tester.add_elements()
    tester.find_elements()
    tester.remove_elements()
    tester.result_output()

