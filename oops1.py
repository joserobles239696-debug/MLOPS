# iniciar la clase
class employee:
    #special method/dunder method - constructor
    def __init__(self):
        self.id = 123
        self.salary = 5000
        self.designation = "DevOps"


    def travel(self, destination):
        print(f"Employee is travelling to {destination}")

# crear un objeto o instancia de la clase
sam = employee()
#print(sam.designation)
sam.travel("Tailandia")