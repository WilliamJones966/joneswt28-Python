class Invader:

    speed = 1
    direction = 1

    def __init__(self, xpos, ypos, colour):
        self.__x = xpos
        self.__y = ypos
        self.colour = colour
        
    def __str__(self):
        desc = "x:" + str(self.__x) + "; y:" + str(self.__y)
        return desc

    def __repr__(self):
        desc = "x:" + str(self.__x) + "; y:" + str(self.__y)
        return desc + "; speed:" + str(__class__.speed) + "; direction:" + str(__class__.direction)


my_invader = Invader(20, 20,0xFF0000)

my_invader.__y = 21

print(my_invader.__y)

my_invader.__x = 21

print(my_invader.__x)

print(my_invader.__str__())
print(my_invader.__repr__())