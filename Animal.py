from abc import ABC, abstractmethod
from enum import Enum

class Color(Enum):
    BLACK = 1
    WHITE = 2
    GREY = 3
    BROWN = 4
    DARK_BROWN = 5
    BLACK_STRIPES = 6
    WHITE_STRIPES = 7

class Size(Enum):
    SMALL = 1
    MEDIUM = 2
    LARGE = 3
    HUGE = 4

class Animal(ABC):

    def __init__(self,color : Color,size : Size):
        self._color = color
        self._size = size
    @abstractmethod
    def sound(self):
        pass
    @abstractmethod
    def eat(self):
        pass
class Mamalia(Animal):

    def __init__(self,color : Color,size : Size,number_babiest : int):
        super().__init__(color,size)
        self._number_babiest = number_babiest

    
    def sound(self):
        return "mamalia sound"
    
    def eat(self):
        return "mamalia eat"
    def run(self):
        return "mamalia run"
class Dog(Mamalia):

    def __init__(self,color : Color,size : Size,number_babiest :int,fierec: bool):
        super().__init__(color,size,number_babiest)
        self._fierec = fierec
    
    def sound(self):
        return "Woof Woof"
    
    def eat(self):
        return "Dog food"
    def bark(self):
        return "Barking"
    
    def bite(self):
        return "Biting"
class ThiaRidgeBackDog(Dog):

    def __init__(self,color : Color,size : Size,number_babiest :int,fierec: bool,origin:str):
        super().__init__(color,size,number_babiest,fierec)
        self._origin = origin
    
    def sound(self):
        return "ThiaRidgeBackDog Woof Woof"
    
    def eat(self):
        return "ThiaRidgeBackDog food"

class Aves(Animal):

    def __init__(self,color : Color,size : Size):
        super().__init__(color,size)
        

    
    def sound(self):
        return "aves sound"
    
    def eat(self):
        return "aves eat"
    def fly(self):
        return "aves fly"
class Bird(Aves):

    def __init__(self,color : Color,size : Size,egg : str):
        super().__init__(color,size)
        self._egg = egg
    
    def sound(self):
        return "Chirp Chirp"
    
    def eat(self):
        return "Bird food"
    
class HummingBird(Bird):

    def __init__(self,color : Color,size : Size,egg : str):
        super().__init__(color,size,egg)
    
    
    def sound(self):
        return "HummingBird Chirp Chirp"
    
    def eat(self):
        return "HummingBird food"

class Osteichthyes(Animal):

    def __init__(self,color : Color,size : Size):
        super().__init__(color,size)
        
    
    def sound(self):
        return "Osteichthyes sound"
    
    def eat(self):
        return "Osteichthyes eat"
    def swimming(self):
        return "Osteichthyes swim"
class Fish(Osteichthyes):

    def __init__(self,color :Color,size :Size,waterGroup : str):
        super().__init__(color,size)
        self._waterGroup = waterGroup

    
    def sound(self):
        return "Blub Blub"
    
    def eat(self):
        return "Fish food"
    
class AngelFish(Fish):

    def __init__(self,color :Color,size :Size,waterGroup : str,location : str):
        super().__init__(color,size,waterGroup)
        self._location = location
    
    
    def sound(self):
        return "AngelFish Blub Blub"
    
    def eat(self):
        return "AngelFish food"
    
m = Mamalia(Color.BROWN, Size.MEDIUM, 5)
print(m.sound())
print(m.eat())
print(m.run())

d = Dog(Color.BLACK, Size.MEDIUM, 6, True)
print(d.sound())
print(d.eat())
print(d.bark())
print(d.bite())
print(d.run())

tr = ThiaRidgeBackDog(Color.DARK_BROWN, Size.LARGE, 8, True, "Thailand")
print(tr.sound())
print(tr.eat())

a = Aves(Color.GREY, Size.SMALL )
print(a.sound())
print(a.eat())
print(a.fly())

b = Bird(Color.WHITE, Size.SMALL, "Round Egg")
print(b.sound())
print(b.eat())

hb = HummingBird(Color.BROWN, Size.SMALL, "Tiny Egg")
print(hb.sound())
print(hb.eat())

f = Fish(Color.GREY, Size.MEDIUM, "Fresh Water")
print(f.sound())
print(f.eat())

af = AngelFish(Color.BLACK_STRIPES , Size.SMALL, "Salt Water", "Amazon River")
print(af.sound())
print(af.eat())
print(af.swimming())
