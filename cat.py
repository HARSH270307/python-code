class animal:
    def name(self,name):
        return ("this is "+name)
class cat(animal):
    def sounds(self,name="cat"):
        a=self.name(name)
        return a+ ("cat is speak miow") 

b =cat()
print(b.sounds())       