class car:
    def name(self,name):
        return ("this is "+name)
class defender (vehical):
    def sounds(self,name="defender"):
        a=self.name(name)
        return a+ ("defender is wow") 
b =defender()
print(b.sounds())       