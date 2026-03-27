# creating a class
class dog_breed:
    # create init method
    def __init__(self, breed, size, coat):
        # bind the arguments
        self.breed = breed
        self.size = size
        self.coat = coat
# creating an object
ob = dog_breed("Labrador Retriever", "Large", "Short")
# access the variable inside init method
print("Dog 1 breed:", ob.breed)
print("Dog 1 size:", ob.size)
print("Dog 1 coat:", ob.coat)

def __init__(self, breed, size, coat):
    self.breed = breed
    self.size = size
    self.coat = coat
# creating an object
mode = dog_breed("shit tzu" , "small" , "furry")
print("Dog 2 breed:", mode.breed)
print("Dog 2 size:", mode.size)
print("Dog 2 coat:", mode.coat)