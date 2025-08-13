class Animal:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def say(self):
        print(123)



class Cat(Animal):
    def __init__(self, name: str, age: int, breed: str):
        super().__init__(name, age)
        self.breed = breed

    def sleep(self):
        print('sleep cat')



class Dog(Animal):
    def __init__(self, name: str, age: int, breed: str):
        super().__init__(name, age)
        self.breed = breed

    def sleep(self):
        print('sleep dog')

    def say(self):
        print('Gav')

    def qqq(self):
        print(12453)


animal1 = Animal('rrrrr', 19)
animal1.say()

cat1 = Cat('Mysya', 3, 'caaat')
cat1.say()
cat1.sleep()


dog1 = Dog('Koksik', 1, 'kkkkkk')
dog1.say()