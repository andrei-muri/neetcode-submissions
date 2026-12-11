class DynamicArray:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.arr = [0] * capacity
        self.last = 0

    def get(self, i: int) -> int:
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        self.arr[i] = n

    def pushback(self, n: int) -> None:
        if self.last == self.capacity:
            self.resize()
        self.arr[self.last] = n
        self.last += 1

    def popback(self) -> int:
        self.last -= 1
        return self.arr[self.last]

    def resize(self) -> None:
        self.arr.extend([0] * self.capacity)
        self.capacity *= 2

    def getSize(self) -> int:
        return self.last

    def getCapacity(self) -> int:
        return self.capacity