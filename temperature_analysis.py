import numpy as np
import time

temps_celsius = np.array([22, 25, 28, 24, 26])

temps_fahrenheit = temps_celsius * 1.8 + 32

avg_fahrenheit = round(np.mean(temps_fahrenheit), 1)

print(f"Celsius:", temps_celsius)
print(f"Fahrenheit:", temps_fahrenheit)
print(f"Average Temperature in Fahrenheit: {avg_fahrenheit}") 

# --- Task 2: Array Statistics ---

scores = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])

print("\nTask 2 Output:")
print("Shape:", scores.shape)
print("Total elements:", scores.size)
print("Heighest score:", np.max(scores))
print("Lowest score:", np.min(scores))
print("Range:", np.max(scores) - np.min(scores))


# --- Task 3: Performance Comparison ---

numpy_array = np.arange(1, 50001)

python_list = list(range(1, 50001))

start_numpy = time.time()
numpy_sum = np.sum(numpy_array)
end_numpy = time.time()
numpy_time = end_numpy - start_numpy


start_python = time.time()
python_sum = sum(python_list)
end_python = time.time()
python_time = end_python - start_python

speed_ratio = python_time / numpy_time


print("\nTask 3 Output:")
print("NumPy sum:", numpy_sum)
print("Python sum:", python_sum)
print("NumPy time: {:.4f} seconds".format(numpy_time))
print("Python time: {:.4f} seconds".format(python_time))
print("NumPy is {:.1f}x faster".format(speed_ratio))
