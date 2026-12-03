# 1. Приватный атрибут 
class Safe:
    def __init__(self, code):
        self.__code = code

    def check(self, code):
        return code == self.__code


s = Safe("777")
print(s.check("123"))
print(s.check("777"))



# 2. Полуприватный (защищённый) атрибут 
class Car:
    def __init__(self, brand):
        self._fuel = 50
        self.brand = brand

    def drive(self):
        if self._fuel >= 10:
            self._fuel -= 10
            print("Поехали")
        else:
            print("Мало топлива")

    def get_fuel(self):
        return self._fuel


car = Car("BMW")
car.drive()
print(car.get_fuel())
print(car._fuel)   
car._fuel = 5 
car.drive()


# 3. Публичный (не приватный) атрибут
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def say(self):
        print(self.name, "говорит: Гав!")


d = Dog("сосиска", 3)
print(d.name)
d.age = 4          
print(d.age)
d.say()