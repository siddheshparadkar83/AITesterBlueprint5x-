class dog:
    #attributes
    breed=None
    name=None
    height = None
    
    def __init__(self,nameGiven,breedGiven):
        print("Parameterised constructor calling")
        self.name=nameGiven
        self.breed=breedGiven
    def bark(self):
        print("barking -->", self.name)
    
    def dname(self):
        print("name -->", self.breed)
    
chow = dog("Mike","Poodle")
chow.bark()
chow.dname()

desi = dog("Sheru","Indian")
desi.bark()
desi.dname()