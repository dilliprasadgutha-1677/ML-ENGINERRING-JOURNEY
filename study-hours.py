total_hours = 0.0
for day in range(1, 4):
    hours = float(input(f"Study hours for {day}: "))
    total_hours += hours
average_hours = total_hours / 3

print(f"Total study hours: {total_hours}")
print(f"Average study hours: {average_hours}")
if average_hours>=2:
    print("you have reached the daily goal")
else:
    print("you have not reached the daily goal yet")