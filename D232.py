import turtle
import random

# ---------- Клас Пелюстка ----------
class Petal:
    def __init__(self, color="red", radius=50):
        self.color = color
        self.radius = radius

    def draw(self, t):
        t.color(self.color)
        for _ in range(2):
            t.begin_fill()
            t.circle(self.radius, 60)
            t.left(120)

# ---------- Клас Листок ----------
class Leaf:
    def __init__(self, color="green", size=40):
        self.color = color
        self.size = size

    def draw(self, t):
        t.color(self.color)
        t.begin_fill()
        for _ in range(2):
            t.circle(self.size, 60)
            t.left(120)
        t.end_fill()

# ---------- Клас Стебло ----------
class Stem:
    def __init__(self, length=100, color="green"):
        self.length = length
        self.color = color

    def draw(self, t):
        t.color(self.color)
        t.width(3)
        t.right(90)
        t.forward(self.length)
        t.left(90)

# ---------- Клас Квітка ----------
class Flower:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.stem = Stem(length=random.randint(80, 150))
        self.leaf = Leaf()
        self.petal = Petal(color=random.choice(["red", "yellow", "pink", "purple"]))

    def draw(self, t):
        t.penup()
        t.goto(self.x, self.y)
        t.pendown()

        # малюємо стебло
        self.stem.draw(t)

        # малюємо листок
        t.left(45)
        self.leaf.draw(t)
        t.right(45)

        # піднімаємось назад до квітки
        t.left(90)
        t.penup()
        t.forward(self.stem.length)
        t.pendown()
        t.right(90)

        # малюємо пелюстки
        for _ in range(6):
            self.petal.draw(t)
            t.left(60)

# ---------- Основна частина ----------
screen = turtle.Screen()
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(0)

# створюємо букет (кілька квітів)
flowers = []
positions = [(-150, 0), (-50, 0), (50, 0), (150, 0)]

for pos in positions:
    flower = Flower(pos[0], pos[1])
    flowers.append(flower)

# малюємо всі квіти
for flower in flowers:
    flower.draw(t)

turtle.done()
