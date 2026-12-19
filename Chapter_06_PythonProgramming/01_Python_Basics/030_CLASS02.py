class Dog:
    #attributes
    name= None
    breed=None
    height=None
    weight=None
    
    #behavior
    def Bark(self): #here, 'self' is a 'default parameter'
        print("barking")
        print(self.name) # have to use 'self' to access the attributes
    
    def walk(self):
        print("walking")
        print(self.walk)
    
reference = Dog()
    