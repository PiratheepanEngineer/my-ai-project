tasks = ["review", "tests", "deploy"]
tasks.append("monitor")
tasks[1] =  "run tests"
print(tasks)  # Output: ['review', 'run tests', 'deploy', 'monitor']
print(tasks[0],len(tasks))  # Output: review 5

agent = {"name": "Alice", "calls": 50}
agent["calls"] += 10
print(agent["name"], agent["calls"])  # Output: Alice 60
print(agent.get("shift", "Not assigned"))  # Output: Not assigned
