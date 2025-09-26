class AutoStr(type):
    def __new__(cls, name, bases, dct):

        new_cls = super().__new__(cls, name, bases, dct)


        if "__str__" not in dct:
            def __str__(self):
                return f"{name} {self.__dict__}"
            new_cls.__str__ = __str__

        return new_cls


class Person(metaclass=AutoStr):
    def __init__(self, name, age):
        self.name = name
        self.age = age



print(Person("Alex", 20))
