class animal:
    def speak(self):
        return "some sound"


class dog(animal):
    def speak(self):
        s = super().speak()
        return s + "woof!"


class cat(animal):
    def speak(self):
        s = super().speak()
        return s + "meow!"


def animal_sound():
    animals = [dog(), cat()  ]
    for animal in animals:
        print(animal.speak())


if __name__ == "__main__":
    animal_sound()
