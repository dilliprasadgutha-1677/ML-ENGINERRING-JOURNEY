day1 = float(input("Study hours of day1: "))
day2 = float(input("Study hours of day2: "))
day3 = float(input("Study hours of day3: "))

total_hours = day1+day2+day3
average_hours=total_hours/3

print(f"Total study hours: {total_hours}")
print(f"Average study hours: {average_hours}")
if average_hours>=2:
    print("you have reached the daily goal")
else:
    print("you have not reached the daily goal yet")