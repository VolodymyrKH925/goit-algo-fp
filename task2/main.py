import turtle

def draw_tree(t, branch_length, level):
    if level == 0:
        return
    t.forward(branch_length)

    t.left(45)
    draw_tree(t, branch_length * 0.8, level - 1)

    t.right(90)
    draw_tree(t, branch_length * 0.8, level - 1)

    t.left(45)
    t.backward(branch_length)


def main():
    level = int(input("Введіть рівень рекурсії (наприклад 5): "))

    screen = turtle.Screen()
    screen.bgcolor("white")
    screen.title("Фрактал: Дерево Піфагора")
    
    t = turtle.Turtle()
    t.color('green')
    t.left(90)
    t.penup()
    t.goto(0, -250)
    t.pendown()

    draw_tree(t, 100, level)
    screen.mainloop()


if __name__ == "__main__":
    main()