from Conversion import conversion

class Platform:
    def __init__(self, move, x, y, width, height, speed):
        self.move = move
        self.x = conversion(x, 800)
        self.y = conversion(x, 800)
        self.width = conversion(width, 800)
        self.height = conversion(height, 800)
        self.speed = speed
    def isTouching(self, mouseX, mouseY):
        return self.x <= mouseX <= self.x + self.width and self.y <= mouseY <= self.y + self.height 
    def movePlatform(self):
        self.x += self.speed
    