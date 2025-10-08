class BubbleSorter:
    def __init__(self, num):
        self.num = num

    def display(self):
        print("Current num:", self.num)

    def sort(self):
        n = len(self.num)
        for i in range(n - 1):
            for j in range(n - i - 1):
                if self.num[j] > self.num[j + 1]:
                    self.num[j], self.num[j + 1] = self.num[j + 1], self.num[j]
            print(f"After round {i + 1}: {self.num}")

if __name__ == "__main__":
    nums = [64, 34, 25, 12, 22, 11, 90]
    sorter = BubbleSorter(nums)

    print("Before sorting:")
    sorter.display()

    sorter.sort()

    print("After sorting:")
    sorter.display()
