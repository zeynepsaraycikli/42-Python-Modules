def ft_water_reminder():
    day = int(input("Days since last watering: "))
    if(day > 2):
        print("Water plants!")
    else:
        print("Plants are fine.")
