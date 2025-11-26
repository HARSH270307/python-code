class A:
    def sub (self,a,b):
        print(self.subO((a,b)))
    def sub (self,a,b):
        return a-b
        

obj = A ()

print(obj.add(8,5))
print(obj.sub(8,5))
