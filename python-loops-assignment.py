import numpy as np
import time

temps_celsius = np.array([22, 25, 28, 24, 26])
temps_fahrenheit = temps_celsius * 1.8 + 32

print("Celsius:", temps_celsius)
print("Fahrenheit:", temps_fahrenheit)
print("Average Fahrenheit:", round(np.mean(temps_fahrenheit), 1))

scores = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])

print("Shape:", scores.shape)
print("Total elements:", scores.size)
print("Highest score:", np.max(scores))
print("Lowest score:", np.min(scores))
print("Range:", np.max(scores) - np.min(scores))

np_array = np.arange(1, 50001)
py_list = list(range(1, 50001))

start = time.time()
np_sum = np.sum(np_array)
np_time = time.time() - start

start = time.time()
py_sum = sum(py_list)
py_time = time.time() - start

print("NumPy sum:", np_sum)
print("Python sum:", py_sum)
print("NumPy time:", format(np_time, ".4f"), "seconds")
print("Python time:", format(py_time, ".4f"), "seconds")
print("NumPy is", round(py_time / np_time, 1), "x faster")