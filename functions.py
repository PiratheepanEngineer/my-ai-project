
def average_handle_time(total_time, total_calls):
    """"""
    if total_calls == 0:
        return 0
    return round(total_time / total_calls/60, 1)

print(average_handle_time(1200, 30))  # Output: 0.7
print(average_handle_time(0, 0))  # Output: 0

def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Alice"))  # Output: Hello, Alice!
print(greet("Bob", greeting="Welcome"))  # Output: Welcome, Bob!
