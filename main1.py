#create a class parrot which should have class variable is species ,and instance variables as name  and age after that create a method display information th display the information
# now create a method sing which will take song as a input 
class parrot:
    species="bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age      
    def displayinformation(self):
        print(f"NAME ={self.name} and age = {self.age} and the species is {parrot.species} and i can sing {self.sing}")

    def sing(self,song):
        print(f"{self.name} loves the song {song}")
object=parrot("parrot",10)
object.displayinformation()
object1=parrot("parrot",10)
object1.sing("test")