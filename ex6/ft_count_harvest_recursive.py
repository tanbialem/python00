def ft_count_harvest_recursive(harvest = -1, day = 1):
    if harvest == -1:
        harvest = int(input("Days until harvest: "))
    print(f"Day {day}")
    if day == harvest:
        print("Harvest time!")
    else:
        ft_count_harvest_recursive(harvest, day + 1)
    