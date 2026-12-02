name = input("Agent Name: ")
calls = int(input("Calls Handled: "))
target = 40

if calls >= target:
    print(f" Great Job, {name} ! Target Achieved.")
else:
    print(f"{name},{target - calls} calls needed to reach the target.")