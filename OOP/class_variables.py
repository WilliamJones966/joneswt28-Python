class Invader:
    def __init__(self, xpos, ypos, colour):
        self.__x = xpos
        self.__y = ypos
        self.colour = colour
        self.speed = 1
        self.direction = 1

    def __str__(self):
        desc = "x:" + str(self.__x) + "y:" + str(self.__y)
        return desc


my_invader = Invader(20, 20,0xFF0000)

my_invader.__y = 21

print(my_invader.__y)

my_invader.__x = 21

print(my_invader.__x)

print(my_invader.__str__())