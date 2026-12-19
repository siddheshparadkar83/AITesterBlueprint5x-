class person:
    #attributes
    name=None
    age=None
    phone=None
    role=None
    
    def __init__(self):
        print("Please share below details")
        self.name = input("Enter name\n")
        self.age=input("Enter age\n")
        self.phone=input("Enter phone\n")
        self.role=input("Enter Role\n")
    
    def display_values(self):
        print("Name",self.name,"Age",self.age,"phone",self.phone,"role",self.role)
     
identity=person()
identity.display_values()   