weather = input("enter the weather (sunny, rainy, cold): ").lower()
if weather == "sunny":
    print("wear sunglasses")
elif weather == "rainy":
    print("take an umbrella")
elif weather == "cold":
    print("wear a jacket")
else:
    print("i don't know that weather type.")