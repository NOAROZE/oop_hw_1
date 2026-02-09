class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def move_left(self, value):
        self.x -= value

    def move_right(self, value):
        self.x += value

    def move_up(self, value):
        self.y += value

    def move_down(self, value):
        self.y -= value

    def __str__(self):
        return f"point(x={self.x}, y={self.y})"


if __name__ == "__main__":
    p1 = Point(x=5.4, y=8.1)
    print(p1)

    p1.move_right(2.5)
    p1.move_up(3)

    print(p1)