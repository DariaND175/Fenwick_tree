class FenwickTree:
    def __init__(self, size):
        """Инициализация дерева Фенвика размером size"""

        self.size = size
        self.tree = [0] * (size + 1)
        self.counter = 0

    def _lsb(self, i):
        """Получает младший установленный бит (LSB)

        Returns:
             i & (-i): LSB
        """

        self.counter += 1

        return i & (-i)

    def add(self, index, value):
        """Добавление элемента или увеличение значения по индексу

        Args:
            index: позиция в массиве (1-based)
            value: значение для добавления
        """

        while index <= self.size:
            self.tree[index] += value
            index += self._lsb(index)

    def remove(self, index):
        """Удаление элемента — установка значения в 0. Находит текущее значение и вычитает его

        Args:
            index: индекс
        """

        current_value = self.prefix_sum(index) - self.prefix_sum(index - 1)
        self.add(index, -current_value)

    def remove_with_value(self, index, current_value):
        """Удаление элемента, если известно текущее значение

        Args:
            index: индекс
            current_value: текущее значение
        """

        self.add(index, -current_value)

    def prefix_sum(self, index):
        """Поиск суммы на префиксе [1..index].

        Args:
            index: индекс

        Returns:
             sum_val: сумма элементов от начала до index (включительно).
        """

        sum_val = 0
        while index > 0:
            sum_val += self.tree[index]
            index -= self._lsb(index)

        return sum_val

    def range_sum(self, l, r):
        """Поиск суммы на отрезке [l..r]

        Args:
            l: левая граница (1-based)
            r: правая граница (1-based)

        Returns:
            сумма на отрезке [l..r]
        """

        if l > r:
            return 0
        
        return self.prefix_sum(r) - self.prefix_sum(l - 1)

    def find_index_by_sum(self, target):
        """
        Поиск индекса по префиксной сумме (O(log n)).
        Находит минимальный индекс i, где prefix_sum(i) >= target.
        Возвращает -1, если такого индекса нет.

        Args:
            target: искомая сумма.

        Returns:
            idx + 1: позицию в массиве
        """
        if target <= 0:
            return 1
        if target > self.prefix_sum(self.size):
            return -1

        idx = 0
        bit_mask = 1 << (self.size.bit_length())

        while bit_mask != 0:
            t_idx = idx + bit_mask
            if t_idx <= self.size and self.tree[t_idx] < target:
                idx = t_idx
                target -= self.tree[t_idx]
            bit_mask >>= 1

        return idx + 1


    def get_value(self, index):
        """Получение текущего значения элемента по индексу

        Args:
            index: индекс

        Returns:
            idx + 1: текущее значение
        """

        return self.prefix_sum(index) - self.prefix_sum(index - 1)
