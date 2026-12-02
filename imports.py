# Import whole module
import math
print(math.sqrt(16))

# Import specific function from module
from datetime import datetime
print(datetime.now())

# Import module with alias
import statistics as stats
data = [1, 2, 3, 4, 5]  
print(stats.mean(data))  # Output: 3.0