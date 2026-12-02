wait_min = 7
is_premium = True

if wait_min >10:
    priority = "Low"
elif wait_min > 5 and is_premium:
    priority = "Medium"
else:
    priority = "Low"

print(f"Wait time: {wait_min} minutes, Priority: {priority}")