print("Hiya! Welcome to the food and drinks idea generator!")
while True:
  user_input = input("Would you like to generate a food or drink idea?")

  if user_input.lower() == "food":
    cuisine = input("What cuisine would you like to try?(Chinese, Western, Japanese)")

    if cuisine.lower() == "chinese":
      print("Some chinese foods are: Xiaolongbao, Wonton Noodles, Peking Duck, Egg Fried Rice")
    elif cuisine.lower() == "western":
      print("Some western foods are: spaghetti, hambugers, pizzas, chicken chop")
    elif cuisine.lower() == "japanese":
      print("Some japanese foods are: Ramen, Udon, Sushi, Chawanmushi")
    else:
      print("Sorry i donont have data on that")

  elif user_input.lower() == "drink":
    drink_input = input("What sort of drinks would u like?(Coffee, Tea, Juice, Soda)")

    if drink_input.lower() == "coffee":
      print("perhaps try: Americano, cappuccino, Iced Coffee")
    elif drink_input.lower() == "tea":
      print("perhaps try: Green Tea, Milk Tea, Iced Tea")
    elif drink_input.lower() == "juice":
      print("perhaps try: Apple juice, orange juice, grape juice, pineapple juice")
    elif drink_input.lower() == "soda":
      print("perhaps try: Coke, Sprite, Fanta, Carbonated Water, Lime Soda")
    else:
      print("Sorry i donont have data on that")
    
  elif user_input.lower() == "no":
      break
   
