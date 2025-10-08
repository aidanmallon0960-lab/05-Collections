favorite_foods = []
while True:
    food = input("Enter your favorite food or press q to print them: ")
    if food.strip().lower() == 'q':
        print(favorite_foods)
        break
    elif food == '':
        continue
    else:
        favorite_foods.append(food)