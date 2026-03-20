#traffic light
light = input("Enter trafffic light color (red, yellow, green):"). lower()
if light == "red":
    print("stop")
elif light == "yellow":
    print("Get Ready")
elif light == "green":
    print("go")
else:
    print("Invalid light color!")