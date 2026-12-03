class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name}가 소리를 내요")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def speak(self):
        print(f"{self.name}가 멍멍 짖어요")

d = Dog("초코", "푸들")
d.speak()
print(isinstance(d, Animal))
