import turtle

def draw_pythagoras_tree(t, branch_len, level):
    if level == 0:
        return
    
    # Малюємо основну гілку
    t.forward(branch_len)
    
    # Зберігаємо позицію та кут перед правим поворотом
    t.right(30)
    draw_pythagoras_tree(t, branch_len * 0.75, level - 1)
    
    # Повертаємося назад для лівої гілки
    t.left(60)
    draw_pythagoras_tree(t, branch_len * 0.75, level - 1)
    
    # Повертаємо черепашку у вихідний кут і позицію
    t.right(30)
    t.backward(branch_len)

def main():
    # Налаштування екрану
    window = turtle.Screen()
    window.bgcolor("white")
    window.title("Фрактал: Дерево Піфагора")

    # Налаштування черепашки
    t = turtle.Turtle()
    t.color("brown")
    t.speed(0) # Найшвидша швидкість малювання
    t.left(90) # Повертаємо вгору
    t.up()
    t.goto(0, -200) # Починаємо знизу екрану
    t.down()

    # Запит рівня рекурсії у користувача
    try:
        user_level = int(input("Вкажіть рівень рекурсії (рекомендовано 5-10): "))
        draw_pythagoras_tree(t, 100, user_level)
    except ValueError:
        print("Будь ласка, введіть ціле число.")

    print("Малювання завершено. Закрийте вікно turtle, щоб продовжити.")
    window.mainloop()

if __name__ == "__main__":
    main()